"""How bookmakers price a selection given its history: the curve behind the realistic stand-in market.

Usage: PYTHONPATH=src python scripts/fit_price_curve.py

Fits, on every 2026 price collected so far,
    logit(1 / odds) = a + b * logit(baseline probability B3 for 2026) + c * never_said
and prints a, b, c. No speech outcome of a test year is involved: it relates prices to history.
The rounded values are fixed in src/kongens_tale/betting.py (PRICE_CURVE).
"""
from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

from kongens_tale import backtest as bt

ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    rows = bt.forecast(2026, bt.selections_from_2026_lists(), ("B3",))
    by_forms = {frozenset(bt.accepted_forms(r.selection)): r for r in rows}
    x, y = [], []
    with (ROOT / "data/processed/selections_2026.csv").open(encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            r = by_forms[frozenset(bt.accepted_forms(row["selection"]))]
            x.append([1.0, bt.logit(r.preds["B3"]), r.feats["never_said"]])
            y.append(bt.logit(min(0.999, 1 / float(row["odds"]))))
    x, y = np.array(x), np.array(y)
    coef = np.linalg.lstsq(x, y, rcond=None)[0]
    spread = float(np.std(y - x @ coef))
    print(f"{len(y)} prices: a = {coef[0]:.3f}, b = {coef[1]:.3f}, c = {coef[2]:.3f}; "
          f"prices scatter around the curve with standard deviation {spread:.2f} in log-odds")


if __name__ == "__main__":
    main()
