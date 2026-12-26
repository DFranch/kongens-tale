"""Experiments made after the ladder was frozen: new features and settings, tested on development years.

An experiment is a small JSON file in experiments/ that names a base model and a candidate (the base
plus or minus features, another penalty, a longer corpus, a calibration step). `run` fits both
walk-forward and scores the candidate against the base. Nothing here changes the frozen models in
backtest.py; extra features are added to the rows afterwards.

Test years from 2020 are refused: after the locked run those years have been seen once, and choosing
between candidates on them would be tuning to them. See docs/experiments.md.
"""
from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import numpy as np

from . import backtest as bt

ROOT = Path(__file__).resolve().parents[2]
CONFIGS = ROOT / "experiments"
RESULTS = ROOT / "results/experiments"
MONARCH_FROM = {1947: "Frederik IX", 1972: "Margrethe II", 2024: "Frederik X"}
EARLY_YEARS = 10   # a monarch counts as new for this many speeches
PROXIMITY_YEARS = 10.0   # scale of "close to the year the list was made"
CALIBRATION_MIN_YEARS = 8   # the calibration step needs this many earlier years of out-of-sample predictions

REGISTER_FEATURES = ("reg_gov_log", "reg_gov_any", "reg_news_log", "reg_news_any")
REGISTER_NEVER_FEATURES = ("never_x_gov_log", "never_x_news_log")
REGIME_FEATURES = ("early", "regime_shift", "regime_dropped", "early_x_rate")
PROPERTY_FEATURES = ("prop_register", "prop_specificity", "prop_polarity", "prop_everyday",
                     "never_x_register", "never_x_everyday")
NEIGHBOUR_FEATURES = ("nb_rate_10", "nb_last", "nb_gov", "nb_news", "never_x_nb_rate_10", "never_x_nb_gov")
NEIGHBOUR_STEM_FEATURES = tuple(f"{name}_stem" for name in NEIGHBOUR_FEATURES)
CURVE_FEATURES = ("sq_rate_all", "sq_rate_10", "sq_rate_recency", "last1_x_rate_10", "sq_gap")
# the same six features from the second round of ratings alone, and from the mean of both rounds (X15)
PROPERTY_R2_FEATURES = tuple(f"{name}_r2" for name in PROPERTY_FEATURES)
PROPERTY_POOLED_FEATURES = tuple(f"{name}_pooled" for name in PROPERTY_FEATURES)
EXTRA_GROUPS = {
    "curves": CURVE_FEATURES,
    "proximity": ("never_x_proximity",),
    "neighbours": NEIGHBOUR_FEATURES, "neighbours_stem": NEIGHBOUR_STEM_FEATURES,
    "register": REGISTER_FEATURES, "register_never": REGISTER_NEVER_FEATURES, "regime": REGIME_FEATURES,
    "properties": PROPERTY_FEATURES,
    "properties_r2": PROPERTY_R2_FEATURES, "properties_pooled": PROPERTY_POOLED_FEATURES,
    "properties_pooled_without_register": tuple(n for n in PROPERTY_POOLED_FEATURES if "register" not in n),
    "properties_register_only": ("prop_register", "never_x_register"),
    "properties_without_register": ("prop_specificity", "prop_polarity", "prop_everyday", "never_x_everyday"),
}


def word_properties() -> dict[frozenset, dict[str, float]]:
    """Accepted forms -> word properties rated by two taggers, averaged and scaled to 0..1 (polarity -1..1)."""
    out: dict[frozenset, dict[str, float]] = {}
    base = bt.PROCESSED / "word_properties.csv"
    paths = ([base] if base.exists() else []) + sorted(bt.PROCESSED.glob("word_properties_*.csv"))
    for n, path in enumerate(paths):
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                key = frozenset(bt.accepted_forms(row["selection"]))
                if n and key in out:   # selections rated later never override an earlier rating
                    continue
                out[key] = {
                    "prop_register": (float(row["register"]) - 1) / 4,
                    "prop_specificity": (float(row["specificity"]) - 1) / 4,
                    "prop_polarity": float(row["polarity"]),
                    "prop_everyday": (float(row["everyday"]) - 1) / 4,
                }
    return out


def word_properties_round_2() -> dict[frozenset, dict[str, float]]:
    """The second round of ratings (two new taggers, the same brief), on the same scales as word_properties().

    Selections the taggers were not blind to are left out, so their first ratings are used."""
    path = bt.PROCESSED / "word_ratings_round_2.csv"
    if not path.exists():
        return {}
    skip = {frozenset(bt.accepted_forms(s)) for s in json.loads(
        (bt.PROCESSED / "word_lists/not_blind_2026-12-21.json").read_text(encoding="utf-8"))["selections"]}
    with path.open(encoding="utf-8") as fh:
        return {frozenset(bt.accepted_forms(row["selection"])): {
            "prop_register": (float(row["register"]) - 1) / 4,
            "prop_specificity": (float(row["specificity"]) - 1) / 4,
            "prop_polarity": float(row["polarity"]),
            "prop_everyday": (float(row["everyday"]) - 1) / 4}
            for row in csv.DictReader(fh) if frozenset(bt.accepted_forms(row["selection"])) not in skip}


def related_words() -> dict[frozenset, list[str]]:
    """Accepted forms -> words from the same field of meaning, listed by two taggers (both lists joined)."""
    path = bt.PROCESSED / "related_words.csv"
    out: dict[frozenset, list[str]] = {}
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                words = sorted(set(row["related_a"].split("|") + row["related_b"].split("|")) - {""})
                out[frozenset(bt.accepted_forms(row["selection"]))] = words
    return out


class Extra:
    """Extra features for a row, computed from the same history the frozen features use."""

    def __init__(self, history: bt.History, vocabulary_year: int = bt.VOCABULARY_YEAR):
        self.h = history
        self.vocabulary_year = vocabulary_year
        self.properties = word_properties()
        self.properties_r2 = word_properties_round_2()
        self.first = history.corpus.years[0]
        # related words: which texts hold each of them, as the exact word and as the beginning of a word
        self.related = related_words()
        corpus = history.corpus
        self.speech_words = {y: set(corpus.tokens(y)) for y in corpus.years}
        self.speech_starts = {y: bt.prefixes(corpus.tokens(y)) for y in corpus.years}
        self.gov_words: dict[int, set[str]] = {}
        self.news_words: dict[int, set[str]] = {}
        for (kind, y), tokens in corpus.upstream.items():
            target = self.gov_words if kind in ("opening", "pm") else self.news_words if kind in ("wiki", "royal") else None
            if target is not None:
                target.setdefault(y, set()).update(tokens)
        self.gov_starts = {y: bt.prefixes(list(w)) for y, w in self.gov_words.items()}
        self.news_starts = {y: bt.prefixes(list(w)) for y, w in self.news_words.items()}
        # cumulative counts in government texts and news signals, by selection and year
        self.gov: dict[str, dict[int, int]] = {}
        self.news: dict[str, dict[int, int]] = {}
        for (sel, (kind, year)), count in history.up.items():
            target = self.gov if kind in ("opening", "pm") else self.news if kind in ("wiki", "royal") else None
            if target is not None and count:
                target.setdefault(sel, {})[year] = target.get(sel, {}).get(year, 0) + count

    def features(self, sel: str, year: int, feats: dict[str, float]) -> dict[str, float]:
        h = self.h
        out: dict[str, float] = {}
        # register prior: has the word been used in earlier years' government speeches or news signals at all?
        gov = sum(c for y, c in self.gov.get(sel, {}).items() if y < year)
        news = sum(c for y, c in self.news.get(sel, {}).items() if y < year)
        out.update(reg_gov_log=math.log1p(gov), reg_gov_any=float(gov > 0),
                   reg_news_log=math.log1p(news), reg_news_any=float(news > 0),
                   never_x_gov_log=feats["never_said"] * math.log1p(gov),
                   never_x_news_log=feats["never_said"] * math.log1p(news))
        # closeness to the year the list was made: a list holds that year's subjects, so a word on it that has
        # never been said is likelier to be said for the first time near that year than long before it
        out["never_x_proximity"] = feats["never_said"] * math.exp(-(self.vocabulary_year - year) / PROXIMITY_YEARS)
        # curved terms: lets the effect of the history rates bend instead of being a straight line in log-odds
        out.update(sq_rate_all=feats["logit_rate_all"] ** 2, sq_rate_10=feats["logit_rate_10"] ** 2,
                   sq_rate_recency=feats["logit_rate_recency"] ** 2,
                   last1_x_rate_10=feats["last1"] * feats["logit_rate_10"], sq_gap=feats["gap"] ** 2)
        # new monarch: how far the present monarch's own speeches depart from the recent record
        start = max(s for s in MONARCH_FROM if s <= year)
        past = [y for y in h.corpus.years if y < year]
        own = [y for y in past if y >= start]
        before = [y for y in past if y < start]
        early = max(0.0, 1 - len(own) / EARLY_YEARS) if before else 0.0
        p10 = 1 / (1 + math.exp(-feats["logit_rate_10"]))
        said_own = sum(h.count[sel, y] > 0 for y in own)
        own_rate = (said_own + p10) / (len(own) + 1)
        dropped = bool(own) and said_own == 0 and any(h.count[sel, y] > 0 for y in before[-5:])
        out.update(early=early, regime_shift=early * (bt.logit(own_rate) - feats["logit_rate_10"]),
                   regime_dropped=early * float(dropped), early_x_rate=early * feats["logit_rate_10"])
        # word properties rated by taggers
        unrated = {"prop_register": 0.5, "prop_specificity": 0.5, "prop_polarity": 0.0, "prop_everyday": 0.5}
        forms = frozenset(bt.accepted_forms(sel))
        props = self.properties.get(forms, unrated)
        second = self.properties_r2.get(forms, props)
        for suffix, values in (("", props), ("_r2", second),
                               ("_pooled", {k: (props[k] + second[k]) / 2 for k in unrated})):
            out.update({f"{k}{suffix}": v for k, v in values.items()})
            out[f"never_x_register{suffix}"] = feats["never_said"] * values["prop_register"]
            out[f"never_x_everyday{suffix}"] = feats["never_said"] * values["prop_everyday"]
        # related words: how much of the word's field of meaning is in earlier speeches and in this year's other texts
        words = self.related.get(frozenset(bt.accepted_forms(sel)), [])
        last10 = past[-10:]
        for suffix, key, speech, gov_texts, news_texts in (
                ("", lambda w: w, self.speech_words, self.gov_words, self.news_words),
                ("_stem", bt.stem, self.speech_starts, self.gov_starts, self.news_starts)):
            keys = [k for k in map(key, words) if k]
            share = lambda texts: sum(k in texts for k in keys) / len(keys) if keys else 0.0
            rate = sum(share(speech[y]) for y in last10) / len(last10) if last10 else 0.0
            gov = share(gov_texts.get(year, ()))
            out.update({f"nb_rate_10{suffix}": rate, f"nb_last{suffix}": share(speech[past[-1]]) if past else 0.0,
                        f"nb_gov{suffix}": gov, f"nb_news{suffix}": share(news_texts.get(year, ())),
                        f"never_x_nb_rate_10{suffix}": feats["never_said"] * rate,
                        f"never_x_nb_gov{suffix}": feats["never_said"] * gov})
        return out


_ROWS: dict[tuple, list[bt.Row]] = {}


def rows_for(first_year: int, last_year: int) -> list[bt.Row]:
    """Rows (frozen plus extra features) for every year the corpus allows, on the stand-in vocabulary."""
    key = (first_year, last_year)
    if key not in _ROWS:
        corpus = bt.load_corpus(last_year, first_year)
        history = bt.History(corpus, bt.selections_from_2026_lists())
        rows = bt.build_rows(history, corpus.years)
        extra = Extra(history)
        for r in rows:
            r.feats.update(extra.features(r.selection, r.year, r.feats))
        _ROWS[key] = rows
    return _ROWS[key]


def columns(spec: dict) -> list[str]:
    cols = [c for c in bt.MODEL_FEATURES[spec.get("model", "E4")] if c not in spec.get("drop", [])]
    for name in spec.get("add", []):
        cols.extend(EXTRA_GROUPS.get(name, (name,)))
    return cols


def _fit(x: np.ndarray, y: np.ndarray, l2: float, weights: np.ndarray | None):
    """backtest.fit_logistic, with an optional weight per observation."""
    if weights is None:
        return bt.fit_logistic(x, y, l2)
    mean, scale = x.mean(0), x.std(0)
    scale[scale == 0] = 1.0
    z = np.hstack([np.ones((len(x), 1)), (x - mean) / scale])
    w = np.zeros(z.shape[1])
    penalty = np.eye(z.shape[1]) * l2
    penalty[0, 0] = 0.0
    for _ in range(50):
        p = 1 / (1 + np.exp(-z @ w))
        grad = z.T @ (weights * (p - y)) + penalty @ w
        hess = (z * (weights * p * (1 - p))[:, None]).T @ z + penalty
        step = np.linalg.solve(hess, grad)
        w -= step
        if np.abs(step).max() < 1e-8:
            break
    return mean, scale, w


def _fit_predict(train: list[bt.Row], test: list[bt.Row], cols: list[str], l2: float,
                 half_life: float | None = None) -> list[float]:
    """Fit on `train`, predict `test`. With a half-life, a training year that many years before the test year counts half."""
    weights = None
    if half_life:
        weights = np.array([0.5 ** ((test[0].year - r.year) / half_life) for r in train])
        weights *= len(train) / weights.sum()   # same total weight, so the penalty means the same
    model = _fit(np.array([[r.feats[c] for c in cols] for r in train]),
                 np.array([r.label for r in train], dtype=float), l2, weights)
    return [float(p) for p in bt.predict_logistic(model, np.array([[r.feats[c] for c in cols] for r in test]))]


def _walk_forward(rows: list[bt.Row], cols: list[str], l2: float, wanted: list[int],
                  half_life: float | None = None) -> dict[tuple[int, str], float]:
    """Out-of-sample prediction for every row of the wanted years, each year from earlier years only."""
    by_year: dict[int, list[bt.Row]] = {}
    for r in rows:
        by_year.setdefault(r.year, []).append(r)
    raw: dict[tuple[int, str], float] = {}
    for year in wanted:
        train = [r for y in by_year if y < year for r in by_year[y]]
        if year not in by_year or len({r.year for r in train}) < 5:
            continue
        for r, p in zip(by_year[year], _fit_predict(train, by_year[year], cols, l2, half_life)):
            raw[r.year, r.selection] = p
    return raw


def _calibration(earlier: list[tuple[float, bt.Row]]):
    """a + b * logit(p) + c * never_said, fitted on earlier out-of-sample predictions; None if there are too few years."""
    if len({r.year for _, r in earlier}) < CALIBRATION_MIN_YEARS:
        return None
    return bt.fit_logistic(_calibration_design(earlier), np.array([r.label for _, r in earlier], dtype=float), 1.0)


def _calibration_design(pairs: list[tuple[float, bt.Row]]) -> np.ndarray:
    return np.array([[bt.logit(p), r.feats["never_said"]] for p, r in pairs])


def _calibrated(earlier: list[tuple[float, bt.Row]], now: list[tuple[float, bt.Row]]) -> list[float]:
    """Refit the calibration on earlier out-of-sample predictions and apply it to `now`."""
    model = _calibration(earlier)
    if model is None:
        return [p for p, _ in now]
    return [float(p) for p in bt.predict_logistic(model, _calibration_design(now))]


def predict(spec: dict, test_years: list[int]) -> dict[tuple[int, str], float]:
    """Walk-forward predictions of one model specification, keyed by (year, selection)."""
    rows = rows_for(spec.get("first_year", bt.FIRST_YEAR), max(test_years))
    cols, l2 = columns(spec), float(spec.get("l2", 10.0))
    years = sorted({r.year for r in rows})
    raw = _walk_forward(rows, cols, l2, years if spec.get("calibrate") else [y for y in years if y in test_years],
                        spec.get("half_life"))
    if not spec.get("calibrate"):
        return raw
    lookup = {(r.year, r.selection): r for r in rows}
    out = {}
    for year in test_years:
        earlier = [(p, lookup[k]) for k, p in raw.items() if k[0] < year]
        now = [k for k in raw if k[0] == year]
        out.update(zip(now, _calibrated(earlier, [(raw[k], lookup[k]) for k in now])))
    return out


def _forecast_rows(spec: dict, year: int, selections: list[str],
                   added: list[str] | None = None) -> tuple[list[bt.Row], list[bt.Row]]:
    """Training rows (every earlier speech) and the rows to predict, with all features, as backtest.forecast builds them.
    `added` selections are predicted but not trained on (see backtest.forecast)."""
    corpus = bt.load_corpus(year, spec.get("first_year", bt.FIRST_YEAR))
    if year in corpus.years:
        raise ValueError(f"The {year} speech already exists.")
    history = bt.History(corpus, selections, year)
    history.events = bt.EventContext(year)   # the record of the year being forecast, as in the backtests
    train = bt.build_rows(history, corpus.years)
    prior = float(np.mean([history.said(s, y) for s in selections for y in corpus.years]))
    rows = [bt.Row(year, sel, -1, history.features(sel, year, prior)) for sel in selections]
    extra = Extra(history, year)
    for r in train + rows:
        r.feats.update(extra.features(r.selection, r.year, r.feats))
    if added:
        other = bt.History(corpus, added, year)
        other.events = history.events
        more = [bt.Row(year, sel, -1, other.features(sel, year, prior)) for sel in added]
        other_extra = Extra(other, year)
        for r in more:
            r.feats.update(other_extra.features(r.selection, r.year, r.feats))
        rows += more
    return train, rows


def forecast(spec: dict, year: int, selections: list[str], resamples: int = 0, seed: int = 0,
             added: list[str] | None = None) -> list[bt.Row]:
    """Probabilities for a speech that has not been given yet, from one model specification.

    Mirrors backtest.forecast: trained on every earlier speech, the selections read as that year's list.
    Returns one Row per selection with label -1 and preds["raw"] and preds["p"] (after calibration, if asked).
    With `resamples`, the model is also refitted that many times on training years drawn with replacement
    (the calibration step is kept as fitted on all years); each row then has preds["resampled"], a list."""
    train, rows = _forecast_rows(spec, year, selections, added)
    cols, l2, half_life = columns(spec), float(spec.get("l2", 10.0)), spec.get("half_life")
    calibration = None
    if spec.get("calibrate"):
        raw = _walk_forward(train, cols, l2, sorted({r.year for r in train}), half_life)
        lookup = {(r.year, r.selection): r for r in train}
        calibration = _calibration([(p, lookup[k]) for k, p in raw.items()])

    def final(raw_ps: list[float]) -> list[float]:
        if calibration is None:
            return raw_ps
        return [float(p) for p in bt.predict_logistic(calibration, _calibration_design(list(zip(raw_ps, rows))))]

    raw_ps = _fit_predict(train, rows, cols, l2, half_life)
    for r, raw_p, p in zip(rows, raw_ps, final(raw_ps)):
        r.preds["raw"], r.preds["p"] = raw_p, p
    if resamples:
        by_year: dict[int, list[bt.Row]] = {}
        for r in train:
            by_year.setdefault(r.year, []).append(r)
        years = sorted(by_year)
        rng = np.random.default_rng(seed)
        draws = [[] for _ in rows]
        for _ in range(resamples):
            sample = [r for y in rng.choice(years, size=len(years), replace=True) for r in by_year[int(y)]]
            for d, p in zip(draws, final(_fit_predict(sample, rows, cols, l2, half_life))):
                d.append(p)
        for r, d in zip(rows, draws):
            r.preds["resampled"] = d
    return rows


SEGMENTS = (("all", lambda r: True), ("base rate under 20%", lambda r: r.preds["B0"] < 0.2),
            ("never said before", lambda r: bool(r.feats["never_said"])))


def scored_rows(config: dict, look: bool = False) -> list[bt.Row]:
    """Test rows with preds "base", "candidate" and "B0". Test years from 2020 are refused unless `look`
    is set, which only scripts/look_locked.py does (one labelled look per frozen version)."""
    first, last = config["test_years"]
    if last >= bt.LOCKED_FROM and not look:
        raise ValueError("Experiments are scored on development years only (see docs/experiments.md).")
    test_years = list(range(first, last + 1))
    base = predict(config["base"], test_years)
    cand = predict(config["candidate"], test_years)
    reference = rows_for(config["candidate"].get("first_year", bt.FIRST_YEAR), last)
    rows = []
    for r in reference:
        key = (r.year, r.selection)
        if key in base and key in cand:
            row = bt.Row(r.year, r.selection, r.label, r.feats)
            row.preds = {"base": base[key], "candidate": cand[key],
                         "B0": 1 / (1 + math.exp(-r.feats["logit_rate_all"]))}
            rows.append(row)
    return rows


def run(config: dict, look: bool = False) -> list[list]:
    """Fit base and candidate, return the score table (one row per period and segment)."""
    first, last = config["test_years"]
    rows = scored_rows(config, look)
    table = []
    periods = [(f"{first}-{last}", first, last)] + [(f"{a}-{b}", a, b) for a, b in config.get("periods", [])]
    for label, a, b in periods:
        for segment, keep in SEGMENTS:
            seg = [r for r in rows if a <= r.year <= b and keep(r)]
            if not seg or len({r.year for r in seg}) < 2:
                continue
            line = [config["id"], label, segment, len(seg), sum(r.label for r in seg)]
            for metric, score in (("log_loss", bt.log_loss), ("brier", bt.brier)):
                lo, hi = bt.bootstrap_skill(seg, "candidate", "base", metric=metric)
                line += [f"{score(seg, 'base'):.5f}", f"{score(seg, 'candidate'):.5f}",
                         f"{bt.skill(seg, 'candidate', 'base', metric):.4f}", f"{lo:.4f}", f"{hi:.4f}"]
            line += [f"{bt.calibration_slope(seg, 'base'):.3f}", f"{bt.calibration_slope(seg, 'candidate'):.3f}"]
            table.append(line)
    return table


HEADER = ["experiment", "test_years", "segment", "observations", "said",
          "log_loss_base", "log_loss_candidate", "log_loss_skill", "log_loss_skill_low", "log_loss_skill_high",
          "brier_base", "brier_candidate", "brier_skill", "brier_skill_low", "brier_skill_high",
          "slope_base", "slope_candidate"]


def load_configs(ids: list[str] | None = None) -> list[dict]:
    """Experiments the generic runner scores; one with its own "runner" script is left to that script."""
    configs = [json.loads(p.read_text(encoding="utf-8")) for p in sorted(CONFIGS.glob("*.json"))]
    return [c for c in configs if "runner" not in c and (not ids or c["id"] in ids)]


def write(config: dict, table: list[list]) -> Path:
    RESULTS.mkdir(parents=True, exist_ok=True)
    out = RESULTS / f"{config['id']}.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(HEADER)
        w.writerows(table)
    return out


# ---------------------------------------------------------------- change of monarch, all words

def change_words(change: int, own_speeches: int, last_year: int | None = None) -> list[tuple[str, int, int, int]]:
    """Every word of the predecessor's last ten speeches before `change`: (word, in how many of those ten,
    in how many of the new monarch's first `own_speeches` speeches, said in the speech after those: 1/0, or -1
    if that speech is not in the collection)."""
    corpus = bt.load_corpus(last_year or change + own_speeches + 2, 1947)
    said = {y: set(corpus.tokens(y)) for y in corpus.years}
    before = [y for y in corpus.years if y < change][-10:]
    own = [y for y in corpus.years if y >= change]
    first, target = own[:own_speeches], (own[own_speeches] if len(own) > own_speeches else None)
    vocabulary = sorted(set().union(*[said[y] for y in before]))
    return [(w, sum(w in said[y] for y in before), sum(w in said[y] for y in first),
             int(w in said[target]) if target else -1) for w in vocabulary]


def change_of_monarch_relation(change: int = 1972, own_speeches: int = 2):
    """How likely a word is in the speech after a new monarch's first `own_speeches` speeches, from how often the
    predecessor said it (of ten) and how often the new monarch has. Fitted on every word of the one earlier change
    in the collection (1972). Returns a function (predecessor count, own count) -> probability."""
    data = change_words(change, own_speeches)
    design = lambda c, o: [c / 10] + [float(o == k) for k in range(1, own_speeches + 1)]
    model = bt.fit_logistic(np.array([design(c, o) for _, c, o, _ in data]),
                            np.array([y for *_, y in data], dtype=float), 1.0)
    return lambda c, o: float(bt.predict_logistic(model, np.array([design(c, o)]))[0])


def change_share_table(corpus: bt.Corpus, change: int, target: int) -> list[tuple[float, float, int]]:
    """Every word of the predecessor's last ten speeches before `change`: (share of those ten with it, share of the
    new monarch's own speeches before `target` with it, said in `target`: 1/0). Used by X13."""
    said = {y: set(corpus.tokens(y)) for y in corpus.years}
    before = [y for y in corpus.years if y < change][-10:]
    own = [y for y in corpus.years if change <= y < target]
    vocabulary = set().union(*[said[y] for y in before])
    return [(sum(w in said[y] for y in before) / len(before), sum(w in said[y] for y in own) / len(own),
             int(w in said[target])) for w in sorted(vocabulary)]


def share_relation(corpus: bt.Corpus, change: int, targets: list[int]):
    """X13's reference: logistic relation (predecessor share, own share) -> said, fitted on the given target years
    after `change`. Returns a function (predecessor share, own share) -> probability."""
    data = [t for y in targets for t in change_share_table(corpus, change, y)]
    model = bt.fit_logistic(np.array([[c, o] for c, o, _ in data]), np.array([s for *_, s in data], dtype=float), 1.0)
    return lambda c, o: float(bt.predict_logistic(model, np.array([[c, o]]))[0])


X13_WEIGHT = 0.5   # weight of the reference against v2 in log-odds, fixed in experiments/X13-change-of-monarch-blend.json


def monarch_blend(p_model: float, p_reference: float, weight: float) -> float:
    """Log-odds blend of a word model with the change-of-monarch relation; `weight` is the relation's share."""
    z = (1 - weight) * bt.logit(p_model) + weight * bt.logit(p_reference)
    return 1 / (1 + math.exp(-z))


def x13_blend(p_model: float, p_reference: float) -> float:
    return monarch_blend(p_model, p_reference, X13_WEIGHT)


# ---------------------------------------------------------------- a past year's own list

def predict_list(spec: dict, year: int, selections: list[str], look: bool = False) -> list[bt.Row]:
    """One model specification on the list that was really on offer in a past year, trained on earlier speeches only.

    `selections` is that year's list (usually joined with the stand-in vocabulary, as the locked run does, so the
    model has enough words to learn from). Returns the year's rows with preds["raw"] and preds["p"].
    Years from 2020 are refused unless `look` is set: they are years already seen, and a result on them is a
    look, not a test (docs/experiments.md)."""
    if year >= bt.LOCKED_FROM and not look:
        raise ValueError("Years from 2020 have been seen; pass look=True and label the result as a look.")
    corpus = bt.load_corpus(year, spec.get("first_year", bt.FIRST_YEAR))
    history = bt.History(corpus, selections, year)
    rows = bt.build_rows(history, corpus.years)
    extra = Extra(history, year)
    for r in rows:
        r.feats.update(extra.features(r.selection, r.year, r.feats))
    train, test = [r for r in rows if r.year < year], [r for r in rows if r.year == year]
    cols, l2, half_life = columns(spec), float(spec.get("l2", 10.0)), spec.get("half_life")
    raw_ps = _fit_predict(train, test, cols, l2, half_life)
    final = raw_ps
    if spec.get("calibrate"):
        raw = _walk_forward(train, cols, l2, sorted({r.year for r in train}), half_life)
        lookup = {(r.year, r.selection): r for r in train}
        final = _calibrated([(p, lookup[k]) for k, p in raw.items()], list(zip(raw_ps, test)))
    for r, raw_p, p in zip(test, raw_ps, final):
        r.preds["raw"], r.preds["p"] = raw_p, p
    return test
