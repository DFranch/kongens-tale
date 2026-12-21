"""Walk-forward backtest: for each test year, predict from earlier speeches only.

One observation is a (year, selection) pair; the label is the settlement matcher's answer.
The locked years (2020-2025) are refused unless the caller passes locked=True, which
is done once, after the experiment ladder is frozen (PLAN.md section 9.2).
"""
from __future__ import annotations

import csv
import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np

from .settlement import accepted_forms, count_occurrences, tokenize
from .events import EventContext
from .themes import ThemeContext

ROOT = Path(__file__).resolve().parents[2]
TEXT = ROOT / "data/raw/speeches/text"
PROCESSED = ROOT / "data/processed"
FIRST_YEAR = 1972
LOCKED_FROM = 2020
VOCABULARY_YEAR = 2026   # the year whose bookmaker lists supply the selections
RITUAL_SLOTS = {"opening", "greenland", "faroe_islands", "danes_abroad", "services",
                "royal_family", "thanks", "closing"}
FEATURES = ("logit_rate_all", "logit_rate_10", "logit_rate_recency", "last1", "last3",
            "gap", "log_mean_count", "ritual_share", "never_said")
BASELINE_FEATURES = ("logit_rate_all", "last1", "last3")
UPSTREAM_FEATURES = ("opening_said", "opening_log_count", "opening_prev_rate", "pm_said", "pm_prev_rate")
NEWS_FEATURES = ("wiki_said", "wiki_log_count", "has_wiki", "royal_said", "royal_log_count", "royal_prev_rate", "has_royal")
TYPES = ("value", "event", "name", "personal", "ritual", "function", "other")   # "forward" is the reference
NEVER_TYPES = ("value", "event", "name", "function", "other")
TYPE_FEATURES = tuple(f"type_{t}" for t in TYPES) + tuple(f"never_{t}" for t in NEVER_TYPES)
THEME_FEATURES = ("theme_hist", "theme_last", "theme_up", "has_theme", "topic_hist", "topic_last", "has_topic")
FAMILY_FEATURES = ("fam_rate_10", "fam_gov")
STEM_SUFFIXES = ("erne", "ene", "ede", "hed", "en", "et", "er", "te", "ne", "e", "r", "s", "t")
EVENT_FEATURES = ("has_dossier", "term_hit", "term_count", "topic_share", "topic_max", "evoked_share")
OWN_FEATURES = ("own_said", "own_log_count", "own_before", "own_ny_rate", "has_own")
FIRST_FREDERIK_YEAR = 2024   # Frederik X gave the speech from 2024; Margrethe II before that
KING = ROOT / "data/raw/kings-voice"
GOV = ROOT / "data/raw/government-voice"
WIKI = ROOT / "data/raw/wikipedia_asof"
ROYAL = ROOT / "data/raw/royal_news"


# ---------------------------------------------------------------- data

@dataclass
class Corpus:
    years: list[int]                              # years with a speech, ascending
    paragraphs: dict[int, list[list[str]]]        # year -> paragraphs -> tokens
    slots: dict[int, list[set[str]]] = field(default_factory=dict)  # year -> paragraph -> slots (both annotators)

    upstream: dict[tuple[str, int], list[str]] = field(default_factory=dict)  # (kind, year) -> tokens

    def tokens(self, year: int) -> list[str]:
        return [t for p in self.paragraphs[year] for t in p]


def load_corpus(last_year: int, first_year: int = FIRST_YEAR) -> Corpus:
    """Speeches from first_year (default 1972) up to and including last_year. Later files are never opened."""
    paragraphs = {}
    for year in range(first_year, last_year + 1):
        path = TEXT / f"{year}.txt"
        if path.exists():
            blocks = [b for b in path.read_text(encoding="utf-8").split("\n\n") if b.strip()]
            paragraphs[year] = [tokenize(b) for b in blocks]
    slots: dict[int, list[set[str]]] = {y: [set() for _ in p] for y, p in paragraphs.items()}
    labels = PROCESSED / "paragraph_labels.csv"
    if labels.exists():
        with labels.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                y = int(row["year"])
                if y in slots:
                    slots[y][int(row["i"])].update((row["slot_a"], row["slot_b"]))
    return Corpus(sorted(paragraphs), paragraphs, slots, load_upstream(last_year))


def load_upstream(last_year: int) -> dict[tuple[str, int], list[str]]:
    """Government texts that exist before the royal speech of each year:
    the opening speech to the Folketing in October of that year, and the Prime
    Minister's New Year speech given on 1 January of that year."""
    out = {}
    manifest = GOV / "manifest.json"
    if not manifest.exists():
        return out
    for item in json.loads(manifest.read_text(encoding="utf-8")):
        year = int(item["delivered_date"][:4])
        kind = {"opening_speech": "opening", "pm_new_year": "pm"}.get(item["kind"])
        path = GOV / (item.get("text_file") or "")
        if kind and year <= last_year and item.get("text_file") and path.exists():
            out[kind, year] = tokenize(path.read_text(encoding="utf-8"))
    # the present King's other speeches in Danish (as King or Crown Prince), up to 20 December of each year
    manifest = KING / "manifest.json"
    if manifest.exists():
        for item in json.loads(manifest.read_text(encoding="utf-8")):
            year = int(item["date"][:4])
            path = KING / (item.get("text_file") or "")
            if (item["speaker"] in ("Frederik X", "Kronprins Frederik") and item["language"] == "da"
                    and year <= last_year and item["date"] <= f"{year}-12-20" and path.is_file()):
                out.setdefault(("own", year), []).extend(tokenize(path.read_text(encoding="utf-8")) + ["."])
    for year in range(FIRST_YEAR, last_year + 1):
        # Danish Wikipedia's page for the year as it stood on 20 December of that year
        page = WIKI / str(year) / "da.wikitext"
        if page.exists():
            out["wiki", year] = tokenize(page.read_text(encoding="utf-8"))
        # titles of everything the royal house published that year up to 20 December
        news = ROYAL / f"{year}.json"
        if news.exists():
            titles = [n["title"] for n in json.loads(news.read_text(encoding="utf-8"))
                      if n.get("date") and n["date"] <= f"{year}-12-20"]
            out["royal", year] = tokenize(" . ".join(titles))
    return out


def word_types() -> dict[frozenset, dict[str, float]]:
    """Accepted forms of a selection -> weight per word type.

    Selections on the 2026 lists were tagged twice (each tagger counts half); selections that
    only appear on earlier years' lists were tagged once (data/processed/word_tags/past.json)."""
    out: dict[frozenset, dict[str, float]] = {}
    past = PROCESSED / "word_tags/past.json"
    if past.exists():
        for row in json.loads(past.read_text(encoding="utf-8")):
            out[frozenset(accepted_forms(row["selection"]))] = {row["type"]: 1.0}
    path = PROCESSED / "word_tags.csv"
    if path.exists():
        seen = set()
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                key = frozenset(accepted_forms(row["selection"]))
                if key not in seen:
                    seen.add(key)
                    out[key] = {}
                for t in (row["type_a"], row["type_b"]):
                    out[key][t] = out[key].get(t, 0.0) + 0.5
    for added in sorted(PROCESSED.glob("word_tags_*.csv")):   # selections tagged later; never override the above
        fresh: dict[frozenset, dict[str, float]] = {}
        with added.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                key = frozenset(accepted_forms(row["selection"]))
                if key in out:
                    continue
                for t in (row["type_a"], row["type_b"]):
                    fresh.setdefault(key, {})[t] = fresh.get(key, {}).get(t, 0.0) + 0.5
        out.update(fresh)
    for key, weights in out.items():   # same forms listed under two spellings: keep weights summing to one
        total = sum(weights.values())
        for t in weights:
            weights[t] /= total
    return out


def word_subjects() -> dict[str, dict[str, dict[str, float]]]:
    """Selection -> {"themes": {theme: weight}, "topics": {topic: weight}}, each tagger counting half."""
    out: dict[str, dict[str, dict[str, float]]] = {}
    paths = [p for p in [PROCESSED / "word_tags.csv"] if p.exists()] + sorted(PROCESSED.glob("word_tags_*.csv"))
    for n, path in enumerate(paths):
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                if n and row["selection"] in out:   # a later file never overrides an earlier tagging
                    continue
                tags = out.setdefault(row["selection"], {"themes": {}, "topics": {}})
                for kind in ("themes", "topics"):
                    for col in (f"{kind}_a", f"{kind}_b"):
                        for v in filter(None, row[col].split("|")):
                            tags[kind][v] = tags[kind].get(v, 0.0) + 0.5
    return out


def selections_from_2026_lists() -> list[str]:
    """Stand-in vocabulary: every distinct 2026 selection, one per set of accepted forms."""
    seen, out = set(), []
    with (PROCESSED / "selections_2026.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            if row["accepted_forms"] not in seen:
                seen.add(row["accepted_forms"])
                out.append(row["selection"])
    return out


def added_selections() -> list[str]:
    """Selections priced after the stand-in vocabulary was fixed (data/processed/word_lists/added_2026.json).
    They are forecast but never trained on, so they change no other probability."""
    path = PROCESSED / "word_lists/added_2026.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else []


# ---------------------------------------------------------------- features

def logit(p: float) -> float:
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def stem(word: str) -> str | None:
    """Crude Danish stem: drop one common ending, keep at least four letters."""
    for suffix in STEM_SUFFIXES:
        if word.endswith(suffix) and len(word) - len(suffix) >= 4:
            return word[:-len(suffix)]
    return word if len(word) >= 4 else None


def prefixes(tokens: list[str]) -> set[str]:
    """Every beginning (four letters or more) of every word in a text."""
    return {t[:k] for t in set(tokens) for k in range(4, len(t) + 1)}


def index_tokens(tokens: list[str]) -> dict[str, list[int]]:
    index: dict[str, list[int]] = {}
    for i, t in enumerate(tokens):
        index.setdefault(t, []).append(i)
    return index


def fast_count(forms: list[tuple[str, ...]], tokens: list[str], index: dict[str, list[int]]) -> int:
    """Same answer as settlement.count_occurrences, using a word index (forms longest first)."""
    starts = sorted({i for form in forms for i in index.get(form[0], ())})
    count, free_from = 0, 0
    for i in starts:
        if i < free_from:
            continue
        for form in forms:
            if tuple(tokens[i:i + len(form)]) == form:
                count += 1
                free_from = i + len(form)
                break
    return count


def forms_in_year(sel: str, year: int, vocabulary_year: int = VOCABULARY_YEAR) -> list[tuple[str, ...]]:
    """Accepted forms of a selection when it is applied to the speech of `year`, longest first.

    The selections come from the bookmaker lists of `vocabulary_year`. That year's number and
    the next one mean "this year" and "next year" there, so for another speech year they are
    shifted to that year's numbers."""
    if re.fullmatch(r"\d{4}", sel) and 0 <= int(sel) - vocabulary_year <= 1:
        return [(str(year + int(sel) - vocabulary_year),)]
    return sorted(accepted_forms(sel), key=len, reverse=True)


class History:
    """Per-selection counts in every speech, so features are cheap to compute."""

    def __init__(self, corpus: Corpus, selections: list[str], vocabulary_year: int = VOCABULARY_YEAR):
        self.corpus, self.selections = corpus, selections
        types = word_types()
        self.types = {sel: types.get(frozenset(accepted_forms(sel)), {}) for sel in selections}
        self.subjects = word_subjects()
        self.themes = ThemeContext(corpus) if (PROCESSED / "paragraph_labels.csv").exists() else None
        self.events = EventContext(corpus.years[-1])
        self.forms = {sel: accepted_forms(sel) for sel in selections}
        # word family: any word in a text that starts with the stem of a one-word accepted form
        stems = {sel: {st for f in self.forms[sel] if len(f) == 1 for st in [stem(f[0])] if st} for sel in selections}
        speech_prefixes = {y: prefixes(corpus.tokens(y)) for y in corpus.years}
        gov_prefixes: dict[int, set[str]] = {}
        for (kind, y), tokens in corpus.upstream.items():
            if kind in ("opening", "pm"):
                gov_prefixes.setdefault(y, set()).update(prefixes(tokens))
        self.family = {(sel, y): any(st in speech_prefixes[y] for st in stems[sel])
                       for sel in selections for y in corpus.years}
        self.family_gov = {(sel, y): any(st in pre for st in stems[sel])
                           for sel in selections for y, pre in gov_prefixes.items()}
        self.count = {}    # (selection, year) -> occurrences
        self.ritual = {}   # (selection, year) -> occurrences inside ritual slots
        self.up = {}       # (selection, (kind, year)) -> occurrences in a government text
        para_index = {y: [index_tokens(p) for p in corpus.paragraphs[y]] for y in corpus.years}
        up_index = {key: index_tokens(tokens) for key, tokens in corpus.upstream.items()}
        for sel in selections:
            for y in corpus.years:
                forms = forms_in_year(sel, y, vocabulary_year)
                total = ritual = 0
                for tokens, index, slots in zip(corpus.paragraphs[y], para_index[y], corpus.slots[y]):
                    c = fast_count(forms, tokens, index)
                    total += c
                    if c and slots and slots <= RITUAL_SLOTS:
                        ritual += c
                self.count[sel, y], self.ritual[sel, y] = total, ritual
            for key, tokens in corpus.upstream.items():
                self.up[sel, key] = fast_count(forms_in_year(sel, key[1], vocabulary_year), tokens, up_index[key])

    def said(self, sel: str, year: int) -> int:
        return int(self.count[sel, year] > 0)

    def features(self, sel: str, year: int, prior: float) -> dict[str, float] | None:
        past = [y for y in self.corpus.years if y < year]
        if len(past) < 10:
            return None
        said = [self.count[sel, y] > 0 for y in past]
        k = 4.0  # prior strength, in speeches

        def rate(flags, weights=None):
            weights = weights or [1.0] * len(flags)
            return (sum(w for f, w in zip(flags, weights) if f) + k * prior) / (sum(weights) + k)

        decay = [0.5 ** ((year - y) / 5.0) for y in past]
        last = max((y for y, s in zip(past, said) if s), default=None)
        counts = [self.count[sel, y] for y in past[-10:] if self.count[sel, y]]
        ritual = sum(self.ritual[sel, y] for y in past[-10:])
        def upstream(kind):
            now = self.up.get((sel, (kind, year)), 0)
            prev = [self.up[sel, (kind, y)] > 0 for y in range(year - 5, year) if (sel, (kind, y)) in self.up]
            return now, (sum(prev) / len(prev) if prev else 0.0)

        opening, opening_prev = upstream("opening")
        pm, pm_prev = upstream("pm")
        wiki, _ = upstream("wiki")
        royal, royal_prev = upstream("royal")
        fam = [self.family[sel, y] for y in past[-10:]]
        family = {"fam_rate_10": sum(fam) / len(fam), "fam_gov": float(self.family_gov.get((sel, year), False))}
        own = {name: 0.0 for name in OWN_FEATURES}
        if year >= FIRST_FREDERIK_YEAR:
            now = self.up.get((sel, ("own", year)), 0)
            before = sum(self.up.get((sel, ("own", y)), 0) for y in range(2000, year))
            own_ny = [self.count[sel, y] > 0 for y in past if y >= FIRST_FREDERIK_YEAR]
            own = {"own_said": float(now > 0), "own_log_count": math.log1p(now), "own_before": float(before > 0),
                   "own_ny_rate": sum(own_ny) / len(own_ny) if own_ny else 0.0, "has_own": 1.0}
        types = self.types.get(sel, {})
        typed = {f"type_{t}": types.get(t, 0.0) for t in TYPES}
        typed.update({f"never_{t}": types.get(t, 0.0) * float(last is None) for t in NEVER_TYPES})
        subject = {name: 0.0 for name in THEME_FEATURES}
        tags = self.subjects.get(sel)
        if tags and self.themes:
            for kind, short in (("themes", "theme"), ("topics", "topic")):
                weights = tags[kind]
                if weights:
                    total = sum(weights.values())
                    ctx = {v: self.themes.context(kind, v, year) for v in weights}
                    subject[f"has_{short}"] = 1.0
                    subject[f"{short}_hist"] = sum(w * ctx[v]["hist"] for v, w in weights.items()) / total
                    subject[f"{short}_last"] = sum(w * ctx[v]["last"] for v, w in weights.items()) / total
                    if kind == "themes":
                        subject["theme_up"] = sum(w * ctx[v]["up_z"] for v, w in weights.items()) / total
        event = self.events.features(year, self.forms[sel], (tags or {}).get("topics", {}),
                                     (tags or {}).get("themes", {}))
        return {
            **typed, **subject, **own, **event, **family,
            "opening_said": float(opening > 0), "opening_log_count": math.log1p(opening),
            "opening_prev_rate": opening_prev, "pm_said": float(pm > 0), "pm_prev_rate": pm_prev,
            "wiki_said": float(wiki > 0), "wiki_log_count": math.log1p(wiki),
            "has_wiki": float(("wiki", year) in self.corpus.upstream),
            "royal_said": float(royal > 0), "royal_log_count": math.log1p(royal), "royal_prev_rate": royal_prev,
            "has_royal": float(("royal", year) in self.corpus.upstream),
            "logit_rate_all": logit(rate(said)),
            "logit_rate_10": logit(rate(said[-10:])),
            "logit_rate_recency": logit(rate(said, decay)),
            "last1": float(said[-1]),
            "last3": float(any(said[-3:])),
            "gap": min(year - last, 30) / 30 if last else 1.0,
            "log_mean_count": math.log(sum(counts) / len(counts)) if counts else 0.0,
            "ritual_share": ritual / sum(counts) if counts else 0.0,
            "never_said": float(last is None),
            "said_last10": float(sum(said[-10:])),   # for reports; not a model feature
        }


# ---------------------------------------------------------------- models

def fit_logistic(x: np.ndarray, y: np.ndarray, l2: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """L2-penalised logistic regression by Newton's method. Returns (mean, scale, weights)."""
    mean, scale = x.mean(0), x.std(0)
    scale[scale == 0] = 1.0
    z = np.hstack([np.ones((len(x), 1)), (x - mean) / scale])
    w = np.zeros(z.shape[1])
    penalty = np.eye(z.shape[1]) * l2
    penalty[0, 0] = 0.0
    for _ in range(50):
        p = 1 / (1 + np.exp(-z @ w))
        grad = z.T @ (p - y) + penalty @ w
        hess = (z * (p * (1 - p))[:, None]).T @ z + penalty
        step = np.linalg.solve(hess, grad)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return mean, scale, w


def predict_logistic(model, x: np.ndarray) -> np.ndarray:
    mean, scale, w = model
    z = np.hstack([np.ones((len(x), 1)), (x - mean) / scale])
    return 1 / (1 + np.exp(-z @ w))


_E1T = FEATURES + UPSTREAM_FEATURES + NEWS_FEATURES + TYPE_FEATURES
MODEL_FEATURES = {
    "B3": BASELINE_FEATURES,
    "E1": FEATURES,
    "E1U": FEATURES + UPSTREAM_FEATURES,
    "E1N": FEATURES + UPSTREAM_FEATURES + NEWS_FEATURES,
    "E1T": _E1T,
    "E1F": _E1T + FAMILY_FEATURES,
    "E3": _E1T + THEME_FEATURES,                      # dropped (run 6)
    "E2": _E1T + EVENT_FEATURES,                      # topic route
    "E4": _E1T + FAMILY_FEATURES + OWN_FEATURES,      # final candidate
}

# ---------------------------------------------------------------- backtest

@dataclass
class Row:
    year: int
    selection: str
    label: int
    feats: dict[str, float]
    preds: dict[str, float] = field(default_factory=dict)


def build_rows(history: History, years: list[int]) -> list[Row]:
    rows = []
    for year in years:
        past = [y for y in history.corpus.years if y < year]
        # prior for smoothing: average rate over the vocabulary in earlier speeches only
        prior = float(np.mean([history.said(s, y) for s in history.selections for y in past])) if past else 0.1
        for sel in history.selections:
            feats = history.features(sel, year, prior)
            if feats is not None:
                rows.append(Row(year, sel, history.said(sel, year), feats))
    return rows


def walk_forward(test_years: list[int], selections: list[str] | None = None,
                 l2: float = 10.0, locked: bool = False, vocabulary_year: int = VOCABULARY_YEAR) -> list[Row]:
    """Predict each test year from earlier years only. Returns the test rows with predictions.

    `selections` defaults to the 2026 lists; pass another year's list together with its
    `vocabulary_year` to test on the words that were really on offer that year."""
    if max(test_years) >= LOCKED_FROM and not locked:
        raise ValueError("Locked years (2020-2025) are run once, after the ladder is frozen.")
    corpus = load_corpus(max(test_years))
    selections = selections or selections_from_2026_lists()
    history = History(corpus, selections, vocabulary_year)
    rows = build_rows(history, [y for y in corpus.years if y <= max(test_years)])
    out = []
    for year in test_years:
        train = [r for r in rows if r.year < year]
        test = [r for r in rows if r.year == year]
        if not test:
            continue
        y = np.array([r.label for r in train], dtype=float)
        for name, cols in MODEL_FEATURES.items():
            model = fit_logistic(np.array([[r.feats[c] for c in cols] for r in train]), y, l2)
            p = predict_logistic(model, np.array([[r.feats[c] for c in cols] for r in test]))
            for r, v in zip(test, p):
                r.preds[name] = float(v)
        # B1: how often a word was said, given whether it was said last year / in the last three
        cell = {}
        for r in train:
            cell.setdefault((r.feats["last1"], r.feats["last3"]), []).append(r.label)
        base = float(y.mean())
        for r in test:
            got = cell.get((r.feats["last1"], r.feats["last3"]), [])
            r.preds["B1"] = (sum(got) + base) / (len(got) + 1)
            r.preds["B0"] = 1 / (1 + math.exp(-r.feats["logit_rate_all"]))
        out.extend(test)
    return out




def forecast(year: int, selections: list[str], models: tuple[str, ...], l2: float = 10.0,
             extra: list[str] | None = None) -> list[Row]:
    """Probabilities for a speech that has not been given yet, trained on every earlier speech.

    Returns one Row per selection with label -1 (unknown) and a prediction per model. `extra` selections
    are predicted too but not trained on, and their features use the training vocabulary's smoothing
    prior, so adding them leaves every other probability unchanged."""
    corpus = load_corpus(year)
    if year in corpus.years:
        raise ValueError(f"The {year} speech already exists; use walk_forward to test on it.")
    history = History(corpus, selections, year)
    history.events = EventContext(year)   # the record of the year being forecast, as in the backtests
    train = build_rows(history, corpus.years)
    past = corpus.years
    prior = float(np.mean([history.said(s, y) for s in selections for y in past]))
    rows = [Row(year, sel, -1, history.features(sel, year, prior)) for sel in selections]
    if extra:
        added = History(corpus, extra, year)
        added.events = history.events
        rows += [Row(year, sel, -1, added.features(sel, year, prior)) for sel in extra]
    y = np.array([r.label for r in train], dtype=float)
    for name in models:
        cols = MODEL_FEATURES[name]
        model = fit_logistic(np.array([[r.feats[c] for c in cols] for r in train]), y, l2)
        p = predict_logistic(model, np.array([[r.feats[c] for c in cols] for r in rows]))
        for r, v in zip(rows, p):
            r.preds[name] = float(v)
    return rows


# ---------------------------------------------------------------- scoring

def brier(rows: list[Row], name: str) -> float:
    return float(np.mean([(r.preds[name] - r.label) ** 2 for r in rows]))


def log_loss(rows: list[Row], name: str) -> float:
    return float(np.mean([-math.log(max(1e-6, r.preds[name] if r.label else 1 - r.preds[name])) for r in rows]))


def calibration_slope(rows: list[Row], name: str) -> float:
    x = np.array([[logit(r.preds[name])] for r in rows])
    y = np.array([r.label for r in rows], dtype=float)
    mean, scale, w = fit_logistic(x, y, 0.0)
    return float(w[1] / scale[0])


def _loss(row: Row, name: str, metric: str) -> float:
    p = row.preds[name]
    if metric == "brier":
        return (p - row.label) ** 2
    return -math.log(max(1e-6, p if row.label else 1 - p))


def skill(rows: list[Row], name: str, base: str, metric: str = "brier") -> float:
    return 1 - sum(_loss(r, name, metric) for r in rows) / sum(_loss(r, base, metric) for r in rows)


def bootstrap_skill(rows: list[Row], name: str, base: str, n: int = 2000, seed: int = 0,
                    metric: str = "brier") -> tuple[float, float]:
    """95% interval for skill (Brier or log loss), resampling whole years."""
    years = sorted({r.year for r in rows})
    pos = {y: i for i, y in enumerate(years)}
    sums = np.zeros((len(years), 2))   # per year: loss of the model, of the baseline
    for r in rows:
        sums[pos[r.year]] += (_loss(r, name, metric), _loss(r, base, metric))
    rng = np.random.default_rng(seed)
    picks = rng.integers(0, len(years), size=(n, len(years)))
    totals = sums[picks].sum(axis=1)
    lo, hi = np.percentile(1 - totals[:, 0] / totals[:, 1], [2.5, 97.5])
    return float(lo), float(hi)
