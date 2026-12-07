"""Run the walk-forward backtest on the development years and print the scores.

Usage: PYTHONPATH=src python scripts/run_backtest.py [FIRST_YEAR LAST_YEAR]
Default test years: 1990-2019. Locked years (2020-2025) are refused here.
"""
from __future__ import annotations

import sys

from kongens_tale import backtest as bt

MODELS = ("B0", "B1", "B3", "E1", "E1U", "E1N", "E1T", "E3")


def report(title: str, rows: list[bt.Row]) -> None:
    said = sum(r.label for r in rows)
    print(f"\n{title}: {len(rows)} observations, {said} said ({said / len(rows):.1%})")
    print(f"{'model':6s} {'Brier':>7s} {'logloss':>8s} {'slope':>6s} {'skill vs B3':>12s} {'95% interval':>18s}")
    for m in MODELS:
        line = f"{m:6s} {bt.brier(rows, m):7.4f} {bt.log_loss(rows, m):8.4f} {bt.calibration_slope(rows, m):6.2f}"
        if m != "B3":
            lo, hi = bt.bootstrap_skill(rows, m, "B3")
            line += f" {bt.skill(rows, m, 'B3'):12.3f}   [{lo:6.3f}, {hi:6.3f}]"
        if m in ("E1U", "E1N", "E1T", "E3"):
            prev = {"E1U": "E1", "E1N": "E1", "E1T": "E1N", "E3": "E1T"}[m]
            lo, hi = bt.bootstrap_skill(rows, m, prev)
            line += f"   vs {prev} {bt.skill(rows, m, prev):.3f} [{lo:.3f}, {hi:.3f}]"
        print(line)


def main() -> int:
    first, last = (int(a) for a in sys.argv[1:3]) if len(sys.argv) >= 3 else (1990, 2019)
    rows = bt.walk_forward(list(range(first, last + 1)))
    print(f"Test years {first}-{last}; vocabulary: the distinct 2026 selections (a stand-in, see docs/backtest.md)")
    report("All selections", rows)
    report("Low base rate (B0 under 20%)", [r for r in rows if r.preds["B0"] < 0.2])
    report("Never said before", [r for r in rows if r.feats["never_said"]])
    recent = [r for r in rows if r.year >= 2008]
    if recent:
        report("Test years from 2008 (dated news signals available)", recent)
        report("Test years from 2008, low base rate", [r for r in recent if r.preds["B0"] < 0.2])
        report("Test years from 2008, never said before", [r for r in recent if r.feats["never_said"]])
    return 0


if __name__ == "__main__":
    sys.exit(main())
