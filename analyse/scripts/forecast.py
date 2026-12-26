"""Forecast for a speech that has not been given yet.

Usage: PYTHONPATH=src python scripts/forecast.py [YEAR [OUTPUT_DIR]]   (default 2026, data/forecasts/YEAR)

Trains every model on all earlier speeches and writes to data/forecasts/<YEAR>/:
  word_probabilities.csv   one row per distinct selection: probability of being said, per model, the
                           language-model panel's answer if data/forecasts/<YEAR>/panel/ has one, and
                           p_forecast = final model and panel combined
  count_markets.csv        one row per over/under line on offer: expected count and probabilities
  combinations.csv         one row per "all of these are said" market: bounds on the joint probability

Prices are not used here. The comparison with prices is a separate step (PLAN.md, Phase 5).
"""
from __future__ import annotations

import csv
import json
import math
import re
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import counts as ct
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
MODELS = ("B3", "E1T", "E4")
FINAL = "E4"
PANEL_WEIGHT = 1 / 3   # weight of the language-model panel against the final model, in log-odds; capped until it has a track record
COUNT_PATTERN = re.compile(r"^(?P<word>.+?) nævnes (?P<side>over|under) (?P<line>\d+,\d) gange$")
COUNT_MODEL_UNFIT = {"MARY": "no estimate: the model averages over years before Mary was queen"}
COMBINATION_PATTERN = re.compile(r"^(?P<words>.+?) nævnes alle i Nytårstalen$")


def other_markets(year: int) -> tuple[list[dict], list[dict]]:
    """Count and combination markets on offer for the year (latest price per selection)."""
    count_rows, combo_rows = {}, {}
    for path in sorted((ROOT / "data/markets").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        books = data.get("bookmakers") or [data]
        for book in books:
            for o in book.get("odds", []):
                if o.get("speech_year") != year:
                    continue
                key = (book["bookmaker"], o["selection"])
                if o.get("market") == "count" and (m := COUNT_PATTERN.match(o["selection"])):
                    count_rows[key] = {"bookmaker": book["bookmaker"], "selection": o["selection"],
                                       "word": m["word"], "side": m["side"],
                                       "line": float(m["line"].replace(",", "."))}
                elif o.get("market") == "combination" and (m := COMBINATION_PATTERN.match(o["selection"])):
                    combo_rows[key] = {"bookmaker": book["bookmaker"], "selection": o["selection"],
                                       "words": [w.strip() for w in m["words"].split("&")]}
    return list(count_rows.values()), list(combo_rows.values())


def current_count_lines(year: int) -> list[dict]:
    """The over/under lines on offer at the latest price collection, for count_markets.csv.

    Kept apart from other_markets(), whose lines of 7 December also feed the vocabulary the frozen models train on:
    reading the snapshots there would change the models."""
    for path in sorted((ROOT / "data/markets/snapshots").glob("prices_*.json"), reverse=True):
        rows = [{"bookmaker": book["bookmaker"], "selection": o["selection"], "word": m["word"], "side": m["side"],
                 "line": float(m["line"].replace(",", "."))}
                for book in json.loads(path.read_text(encoding="utf-8"))["bookmakers"] for o in book.get("odds", [])
                if o.get("speech_year") == year and o.get("market") == "count" and (m := COUNT_PATTERN.match(o["selection"]))]
        if rows:
            return rows
    return other_markets(year)[0]


def load_panel(out: Path) -> dict[frozenset, float]:
    """Panel answers, if any: accepted forms -> the panel's probability.

    The latest main round (panel_<DATE>.csv) gives the answers for the selections it rated; rounds on
    selections priced after the lists (panel_added_<DATE>.csv, latest first) add the forms the main round
    lacks. No round's file is edited afterwards."""
    panel: dict[frozenset, float] = {}
    rounds = sorted((out / "panel").glob("panel_2*.csv"))[-1:]
    for path in rounds + sorted((out / "panel").glob("panel_added_*.csv"), reverse=True):
        with path.open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                panel.setdefault(frozenset(bt.accepted_forms(row["selection"])), float(row["p_panel"]))
    return panel


def combine(p_model: float, p_panel: float | None) -> float:
    if p_panel is None:
        return p_model
    z = (1 - PANEL_WEIGHT) * bt.logit(p_model) + PANEL_WEIGHT * bt.logit(p_panel)
    return 1 / (1 + math.exp(-z))


def main() -> int:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    started_from = provenance.git_state()
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / f"data/forecasts/{year}"
    out.mkdir(parents=True, exist_ok=True)
    count_markets, combos = other_markets(year)
    listed = bt.selections_from_2026_lists()
    extra = sorted({c["word"] for c in count_markets} | {w for c in combos for w in c["words"]})
    known = {frozenset(bt.accepted_forms(s)) for s in listed}
    selections = listed + [w for w in extra if frozenset(bt.accepted_forms(w)) not in known]

    rows = bt.forecast(year, selections, MODELS)
    by_forms = {frozenset(bt.accepted_forms(r.selection)): r for r in rows}
    panel = load_panel(out)
    for forms, r in by_forms.items():
        r.preds["panel"] = panel.get(forms)
        r.preds["forecast"] = combine(r.preds[FINAL], panel.get(forms))
    with (out / "word_probabilities.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["selection", "accepted_forms", "never_said", "said_last_year", "said_in_last_10",
                    "in_government_text", "in_news_signals", "in_kings_other_speeches", "in_event_terms",
                    *[f"p_{m}" for m in MODELS], "p_panel", "p_forecast"])
        for r in sorted(rows[:len(listed)], key=lambda r: -r.preds["forecast"]):
            f = r.feats
            w.writerow([r.selection, " | ".join(" ".join(form) for form in sorted(bt.accepted_forms(r.selection))),
                        int(f["never_said"]), int(f["last1"]), int(f["said_last10"]),
                        int(f["opening_said"] or f["pm_said"]), int(f["wiki_said"] or f["royal_said"]),
                        int(f["own_said"]), int(f["term_hit"] > 0),
                        *[f"{r.preds[m]:.4f}" for m in MODELS],
                        "" if r.preds["panel"] is None else f"{r.preds['panel']:.4f}", f"{r.preds['forecast']:.4f}"])

    corpus = bt.load_corpus(year)
    count_lines = current_count_lines(year)
    history = bt.History(corpus, sorted({c["word"] for c in count_lines}))
    lengths = {y: len(corpus.tokens(y)) for y in corpus.years}
    with (out / "count_markets.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["bookmaker", "selection", "expected_count", "counts_last5", "p_model", "p_model_shrunk", "note"])
        for c in count_lines:
            counts = {y: history.count[c["word"], y] for y in corpus.years}
            if c["word"] in COUNT_MODEL_UNFIT:
                w.writerow([c["bookmaker"], c["selection"], "", " ".join(str(counts[y]) for y in corpus.years[-5:]),
                            "", "", COUNT_MODEL_UNFIT[c["word"]]])
                continue
            dist = ct.distribution(counts, lengths, year)
            over = ct.prob_over(dist, c["line"])
            p = over if c["side"] == "over" else 1 - over
            w.writerow([c["bookmaker"], c["selection"], f"{ct.expected_count(counts, lengths, year):.2f}",
                        " ".join(str(counts[y]) for y in corpus.years[-5:]), f"{p:.3f}", f"{ct.shrink(p):.3f}", ""])

    with (out / "combinations.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["bookmaker", "selection", "p_each", "p_if_independent", "p_upper_bound"])
        for c in combos:
            ps = [by_forms[frozenset(bt.accepted_forms(word))].preds["forecast"] for word in c["words"]]
            product = 1.0
            for p in ps:
                product *= p
            w.writerow([c["bookmaker"], c["selection"], " ".join(f"{p:.3f}" for p in ps),
                        f"{product:.4f}", f"{min(ps):.4f}"])
    if out.is_relative_to(ROOT):
        provenance.write_run_record(out / "run.json", f"scripts/forecast.py {year}",
                                    [out / name for name in ("word_probabilities.csv", "count_markets.csv",
                                                             "combinations.csv")], git=started_from)
    print(f"Wrote {out}: {len(listed)} selections, {len(count_lines)} count lines, {len(combos)} combinations")
    return 0


if __name__ == "__main__":
    sys.exit(main())
