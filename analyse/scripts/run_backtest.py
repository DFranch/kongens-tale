"""Run the walk-forward backtest on the development years and print the scores.

Usage: PYTHONPATH=src python scripts/run_backtest.py [FIRST_YEAR LAST_YEAR]
Default test years: 1990-2019. Locked years (2020-2025) are refused here.
Skill is the improvement over the model named in the column; the interval is a
bootstrap over whole years (2,000 resamples, fixed seed).

With the default years the scores are also written to results/backtest_development.csv,
with a run record next to it (commit, input fingerprint, versions).
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
TABLE: list[list] = []   # every printed score, for the results file

MODELS = ("B0", "B1", "B3", "E1", "E1U", "E1N", "E1T", "E1F", "E3", "E2", "E4")
PREVIOUS = {"E1": "B3", "E1U": "E1", "E1N": "E1U", "E1T": "E1N", "E1F": "E1T", "E3": "E1T", "E2": "E1T", "E4": "E1F"}


def report(title: str, rows: list[bt.Row]) -> None:
    said = sum(r.label for r in rows)
    print(f"\n{title}: {len(rows)} observations, {said} said ({said / len(rows):.1%})")
    print(f"{'model':5s} {'Brier':>7s} {'logloss':>8s} {'slope':>6s}  {'Brier skill vs B3':>24s}  "
          f"{'log-loss skill vs B3':>24s}  {'log-loss skill vs previous rung':>34s}")
    for m in MODELS:
        scores = [bt.brier(rows, m), bt.log_loss(rows, m), bt.calibration_slope(rows, m)]
        line = f"{m:5s} {scores[0]:7.4f} {scores[1]:8.4f} {scores[2]:6.2f}"
        record = [title, m, len(rows), said, *[f"{v:.5f}" for v in scores]]
        for metric in ("brier", "log_loss"):
            if m != "B3":
                lo, hi = bt.bootstrap_skill(rows, m, "B3", metric=metric)
                value = bt.skill(rows, m, "B3", metric)
                line += f"  {value:7.3f} [{lo:6.3f}, {hi:6.3f}]"
                record += [f"{value:.4f}", f"{lo:.4f}", f"{hi:.4f}"]
            else:
                record += ["", "", ""]
        if m in PREVIOUS and PREVIOUS[m] != "B3":
            prev = PREVIOUS[m]
            lo, hi = bt.bootstrap_skill(rows, m, prev, metric="log_loss")
            value = bt.skill(rows, m, prev, "log_loss")
            line += f"  vs {prev:3s} {value:7.3f} [{lo:6.3f}, {hi:6.3f}]"
            record += [prev, f"{value:.4f}", f"{lo:.4f}", f"{hi:.4f}"]
        else:
            record += ["", "", "", ""]
        TABLE.append(record)
        print(line)


def main() -> int:
    first, last = (int(a) for a in sys.argv[1:3]) if len(sys.argv) >= 3 else (1990, 2019)
    started_from = provenance.git_state()
    rows = bt.walk_forward(list(range(first, last + 1)))
    print(f"Test years {first}-{last}; vocabulary: the distinct 2026 selections (a stand-in, see docs/backtest.md)")
    segments = {"": rows, " from 2008": [r for r in rows if r.year >= 2008],
                " from 2011 (years with event records)": [r for r in rows if r.year >= 2011]}
    for label, seg in segments.items():
        if not seg:
            continue
        report(f"All selections{label}", seg)
        report(f"Low base rate (B0 under 20%){label}", [r for r in seg if r.preds["B0"] < 0.2])
        report(f"Never said before{label}", [r for r in seg if r.feats["never_said"]])
    if (first, last) == (1990, 2019):
        out = ROOT / "results/backtest_development.csv"
        out.parent.mkdir(exist_ok=True)
        with out.open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["segment", "model", "observations", "said", "brier", "log_loss", "calibration_slope",
                        "brier_skill_vs_B3", "brier_skill_low", "brier_skill_high",
                        "log_loss_skill_vs_B3", "log_loss_skill_low", "log_loss_skill_high",
                        "previous_rung", "log_loss_skill_vs_previous", "vs_previous_low", "vs_previous_high"])
            w.writerows(TABLE)
        provenance.write_run_record(out.with_suffix(".run.json"), "scripts/run_backtest.py", [out], git=started_from)
        print(f"\nWrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
