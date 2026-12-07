"""Run the walk-forward backtest on the development years and print the scores.

Usage: PYTHONPATH=src python scripts/run_backtest.py [FIRST_YEAR LAST_YEAR]
Default test years: 1990-2019. Locked years (2020-2025) are refused here.
Skill is the improvement over the model named in the column; the interval is a
bootstrap over whole years.
"""
from __future__ import annotations

import sys

from kongens_tale import backtest as bt

MODELS = ("B0", "B1", "B3", "E1", "E1U", "E1N", "E1T", "E1F", "E3", "E2", "E4")
PREVIOUS = {"E1": "B3", "E1U": "E1", "E1N": "E1U", "E1T": "E1N", "E1F": "E1T", "E3": "E1T", "E2": "E1T", "E4": "E1F"}


def report(title: str, rows: list[bt.Row]) -> None:
    said = sum(r.label for r in rows)
    print(f"\n{title}: {len(rows)} observations, {said} said ({said / len(rows):.1%})")
    print(f"{'model':5s} {'Brier':>7s} {'logloss':>8s} {'slope':>6s}  {'Brier skill vs B3':>24s}  "
          f"{'log-loss skill vs B3':>24s}  {'log-loss skill vs previous rung':>34s}")
    for m in MODELS:
        line = f"{m:5s} {bt.brier(rows, m):7.4f} {bt.log_loss(rows, m):8.4f} {bt.calibration_slope(rows, m):6.2f}"
        if m != "B3":
            for metric in ("brier", "log_loss"):
                lo, hi = bt.bootstrap_skill(rows, m, "B3", metric=metric)
                line += f"  {bt.skill(rows, m, 'B3', metric):7.3f} [{lo:6.3f}, {hi:6.3f}]"
        if m in PREVIOUS and PREVIOUS[m] != "B3":
            prev = PREVIOUS[m]
            lo, hi = bt.bootstrap_skill(rows, m, prev, metric="log_loss")
            line += f"  vs {prev:3s} {bt.skill(rows, m, prev, 'log_loss'):7.3f} [{lo:6.3f}, {hi:6.3f}]"
        print(line)


def main() -> int:
    first, last = (int(a) for a in sys.argv[1:3]) if len(sys.argv) >= 3 else (1990, 2019)
    rows = bt.walk_forward(list(range(first, last + 1)))
    print(f"Test years {first}-{last}; vocabulary: the distinct 2026 selections (a stand-in, see docs/backtest.md)")
    segments = {"": rows, " from 2008": [r for r in rows if r.year >= 2008],
                " from 2015 (years with event records)": [r for r in rows if r.year >= 2015]}
    for label, seg in segments.items():
        if not seg:
            continue
        report(f"All selections{label}", seg)
        report(f"Low base rate (B0 under 20%){label}", [r for r in seg if r.preds["B0"] < 0.2])
        report(f"Never said before{label}", [r for r in seg if r.feats["never_said"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
