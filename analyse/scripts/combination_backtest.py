"""How likely is it that several selections are ALL said? A test of joint probabilities on development years.

Usage: PYTHONPATH=src python scripts/combination_backtest.py

Bookmakers offer "A & B & C are all said" bets. The models give a probability per word. If words were
independent the joint probability would be the product; if they moved together perfectly it would be
the smallest of the three. This script measures where between the two the truth lies.

For every test year 1990-2019 it draws triples of selections (fixed seed): random ones, and ones that
share a subject tag (closer to how bookmakers build combinations). Each triple gets
    joint = product ** (1 - w) * minimum ** w
with w fitted on earlier test years only. Scores are written to results/combinations.csv.
"""
from __future__ import annotations

import csv
import math
import random
import sys
from pathlib import Path

import numpy as np

from kongens_tale import backtest as bt
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
MODEL = "E4"
PER_YEAR = 4000
MIN_EACH = 0.03          # leave out triples with a near-impossible member; bookmakers do not build those
WEIGHTS = [i / 20 for i in range(21)]


def joint(product: float, minimum: float, w: float) -> float:
    return min(0.999, max(1e-6, product ** (1 - w) * minimum ** w))


def log_loss(pairs: list[tuple[float, int]]) -> float:
    return -sum(math.log(p) if y else math.log(1 - p) for p, y in pairs) / len(pairs)


def main() -> int:
    started_from = provenance.git_state()
    rows = bt.walk_forward(list(range(1990, 2020)))
    subjects = bt.word_subjects()
    by_year: dict[int, list[bt.Row]] = {}
    for r in rows:
        if r.preds[MODEL] >= MIN_EACH:
            by_year.setdefault(r.year, []).append(r)
    rng = random.Random(0)
    triples: dict[str, dict[int, list[tuple[float, float, int]]]] = {"random": {}, "same subject": {}}
    for year, pool in sorted(by_year.items()):
        topic_of: dict[str, list[bt.Row]] = {}
        for r in pool:
            for topic in (subjects.get(r.selection) or {}).get("topics", {}):
                topic_of.setdefault(topic, []).append(r)
        groups = [g for g in topic_of.values() if len(g) >= 3]
        for kind in triples:
            out = []
            for _ in range(PER_YEAR):
                three = rng.sample(pool, 3) if kind == "random" else rng.sample(rng.choice(groups), 3)
                if len({frozenset(bt.accepted_forms(r.selection)) for r in three}) < 3:
                    continue
                ps = [r.preds[MODEL] for r in three]
                out.append((math.prod(ps), min(ps), int(all(r.label for r in three))))
            triples[kind][year] = out
    table = []
    for kind, per_year in triples.items():
        years = sorted(per_year)
        scored: dict[str, list[tuple[float, int]]] = {"independent": [], "minimum": [], "fitted": []}
        chosen = []
        for year in years[5:]:
            earlier = [t for y in years if y < year for t in per_year[y]]
            best = min(WEIGHTS, key=lambda w: log_loss([(joint(p, m, w), y) for p, m, y in earlier]))
            chosen.append(best)
            for p, m, y in per_year[year]:
                scored["independent"].append((joint(p, m, 0.0), y))
                scored["minimum"].append((joint(p, m, 1.0), y))
                scored["fitted"].append((joint(p, m, best), y))
        everything = [t for y in years for t in per_year[y]]
        final = min(WEIGHTS, key=lambda w: log_loss([(joint(p, m, w), y) for p, m, y in everything]))
        n = len(scored["fitted"])
        rate = sum(y for _, y in scored["fitted"]) / n
        for name, pairs in scored.items():
            table.append([kind, name, n, f"{rate:.4f}", f"{np.mean([p for p, _ in pairs]):.4f}",
                          f"{log_loss(pairs):.5f}", f"{np.mean(chosen):.2f}" if name == "fitted" else "",
                          f"{final:.2f}" if name == "fitted" else ""])
    out = ROOT / "results/combinations.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["triples", "method", "observations", "share_all_said", "mean_prediction", "log_loss",
                    "mean_weight_walk_forward", "weight_fitted_on_all_years"])
        w.writerows(table)
    provenance.write_run_record(out.with_suffix(".run.json"), "scripts/combination_backtest.py", [out],
                                git=started_from)
    for line in table:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
