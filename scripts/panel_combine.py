"""Combine the panel members' answers into one dated panel file.

Usage: PYTHONPATH=src python scripts/panel_combine.py STAGING DATE [--added] [NAMES...]   (default names P1 P2 P3)
Reads STAGING/selections_<NAME>.json and STAGING/answers_<NAME>.json; writes
data/forecasts/2026/panel/panel_<DATE>.csv: one row per selection, the members' probabilities and reasons,
and p_panel = their average in log-odds (as in the first round). Rows are sorted by p_panel, highest first.
With --added (a round on the selections priced after the lists) the file is panel_added_<DATE>.csv, which
scripts/forecast.py reads next to the latest main round instead of in its place.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def logit(p: float) -> float:
    return math.log(p / (1 - p))


def main() -> int:
    staging, date = Path(sys.argv[1]), sys.argv[2]
    added = "--added" in sys.argv[3:]
    names = [a for a in sys.argv[3:] if a != "--added"] or ["P1", "P2", "P3"]
    selection_of: dict[int, str] = {}
    answers: dict[str, dict[int, dict]] = {}
    for name in names:
        for item in json.loads((staging / f"selections_{name}.json").read_text(encoding="utf-8")):
            assert selection_of.setdefault(item["id"], item["selection"]) == item["selection"]
        rows = json.loads((staging / f"answers_{name}.json").read_text(encoding="utf-8"))
        answers[name] = {int(a["id"]): a for a in rows}
        assert set(answers[name]) == set(selection_of), f"{name}: ids do not match the list"
        assert all(0.002 <= float(a["p"]) <= 0.995 for a in rows), f"{name}: p out of range"
    table = []
    for i, sel in selection_of.items():
        ps = [float(answers[n][i]["p"]) for n in names]
        z = sum(logit(p) for p in ps) / len(ps)
        table.append([sel, f"{1 / (1 + math.exp(-z)):.4f}", *ps, *[answers[n][i].get("reason", "") for n in names]])
    table.sort(key=lambda r: (-float(r[1]), r[0]))
    out = ROOT / f"data/forecasts/2026/panel/panel_{'added_' if added else ''}{date}.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["selection", "p_panel", *[f"p_{n}" for n in names], *[f"reason_{n}" for n in names]])
        w.writerows(table)
    print(f"{len(table)} selections; sum of p_panel {sum(float(r[1]) for r in table):.1f}; wrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
