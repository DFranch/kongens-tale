"""Forecast for a speech not yet given, from a model version frozen after the locked run.

Usage: PYTHONPATH=src python scripts/forecast_version.py VERSION [YEAR]     (e.g. v2 2026)

Reads models/<VERSION>.json and writes data/forecasts/<YEAR>-<VERSION>/:
  word_probabilities.csv   one row per distinct selection: the frozen first version (p_v1), this version
                           before and after its calibration step, the language-model panel's latest
                           answer, and p_forecast = this version and the panel combined as in v1
  combinations.csv         one row per "all of these are said" market, with the joint estimate from
                           results/combinations.csv (docs/experiments.md)
The v1 forecast in data/forecasts/<YEAR>/ is not touched. Count markets do not depend on the word model
and stay in the v1 folder. Prices are not used here.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

import forecast as v1   # scripts/forecast.py: the same selections, panel file and panel weight

from kongens_tale import backtest as bt
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
JOINT_WEIGHT = 0.2   # between independent (0) and fully tied (1); results/combinations.csv, same-subject triples


def main() -> int:
    version = sys.argv[1]
    year = int(sys.argv[2]) if len(sys.argv) > 2 else 2026
    started_from = provenance.git_state()
    model = json.loads((ROOT / f"models/{version}.json").read_text(encoding="utf-8"))
    first = json.loads((ROOT / "models/v1.json").read_text(encoding="utf-8"))
    out = ROOT / f"data/forecasts/{year}-{version}"
    out.mkdir(parents=True, exist_ok=True)

    count_markets, combos = v1.other_markets(year)
    listed = bt.selections_from_2026_lists()
    extra = sorted({c["word"] for c in count_markets} | {w for c in combos for w in c["words"]})
    known = {frozenset(bt.accepted_forms(s)) for s in listed}
    selections = listed + [w for w in extra if frozenset(bt.accepted_forms(w)) not in known]

    rows = ex.forecast(model["spec"], year, selections)
    before = {r.selection: r.preds["p"] for r in ex.forecast(first["spec"], year, selections)}
    panel = v1.load_panel(ROOT / f"data/forecasts/{year}")
    properties = ex.word_properties()
    by_forms = {}
    for r in rows:
        forms = frozenset(bt.accepted_forms(r.selection))
        r.preds["panel"] = panel.get(forms)
        r.preds["forecast"] = v1.combine(r.preds["p"], panel.get(forms))
        by_forms[forms] = r
    with (out / "word_probabilities.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["selection", "accepted_forms", "never_said", "said_last_year", "said_in_last_10",
                    "register", "specificity", "polarity", "everyday",
                    "p_v1", f"p_{version}_before_calibration", f"p_{version}", "p_panel", "p_forecast"])
        for r in sorted(rows[:len(listed)], key=lambda r: -r.preds["forecast"]):
            f = r.feats
            forms = frozenset(bt.accepted_forms(r.selection))
            rated = forms in properties
            w.writerow([r.selection, " | ".join(" ".join(form) for form in sorted(bt.accepted_forms(r.selection))),
                        int(f["never_said"]), int(f["last1"]), int(f["said_last10"]),
                        *([f"{1 + 4 * f['prop_register']:.1f}", f"{1 + 4 * f['prop_specificity']:.1f}",
                           f"{f['prop_polarity']:.1f}", f"{1 + 4 * f['prop_everyday']:.1f}"] if rated else [""] * 4),
                        f"{before[r.selection]:.4f}", f"{r.preds['raw']:.4f}", f"{r.preds['p']:.4f}",
                        "" if r.preds["panel"] is None else f"{r.preds['panel']:.4f}", f"{r.preds['forecast']:.4f}"])
    with (out / "combinations.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["bookmaker", "selection", "p_each", "p_if_independent", "p_estimate", "p_upper_bound"])
        for c in combos:
            ps = [by_forms[frozenset(bt.accepted_forms(word))].preds["forecast"] for word in c["words"]]
            product = math.prod(ps)
            w.writerow([c["bookmaker"], c["selection"], " ".join(f"{p:.3f}" for p in ps), f"{product:.4f}",
                        f"{product ** (1 - JOINT_WEIGHT) * min(ps) ** JOINT_WEIGHT:.4f}", f"{min(ps):.4f}"])
    provenance.write_run_record(out / "run.json", f"scripts/forecast_version.py {version} {year}",
                                [out / "word_probabilities.csv", out / "combinations.csv"], git=started_from)
    print(f"Wrote {out}: {len(listed)} selections, {len(combos)} combinations")
    return 0


if __name__ == "__main__":
    sys.exit(main())
