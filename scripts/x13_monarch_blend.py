"""X13: does blending v2 with the change-of-monarch reference predict a new monarch's speeches better?

Usage: PYTHONPATH=src python scripts/x13_monarch_blend.py

Design and decision rule: experiments/X13-change-of-monarch-blend.json (written before the run).
Test years are Margrethe II's speeches 1974-1981 (her third to ninth; 1979 has no text).
  v2         models/v2.json, trained on the speeches from 1947 up to the year before
  reference  logistic relation on every word of Frederik IX's last ten speeches before 1972: share of those
             ten with the word, share of Margrethe II's own speeches before the year with it. Fitted on the
             speeches of 1973-1981 other than the test year (leave one speech out)
  blend      log-odds average of the two, weight 0.5, for selections Frederik IX said at least once in his
             last ten speeches; v2 elsewhere
Writes results/experiments/X13-change-of-monarch-blend.csv with a run record.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "experiments/X13-change-of-monarch-blend.json").read_text(encoding="utf-8"))
CHANGE = 1972


def main() -> int:
    started_from = provenance.git_state()
    first, last = CONFIG["test_years"]
    spec = dict(json.loads((ROOT / "models/v2.json").read_text(encoding="utf-8"))["spec"], first_year=1947)
    corpus = bt.load_corpus(last, 1947)
    before = [y for y in corpus.years if y < CHANGE][-10:]
    tests = [y for y in corpus.years if first <= y <= last]
    fit_years = [y for y in corpus.years if CHANGE < y <= last]          # 1973 is training-only
    selections = bt.selections_from_2026_lists()

    rows: list[bt.Row] = []
    for year in tests:
        relation = ex.share_relation(corpus, CHANGE, [y for y in fit_years if y != year])
        history = bt.History(corpus, selections, year)
        own = [y for y in corpus.years if CHANGE <= y < year]
        for r in ex.predict_list(spec, year, selections):
            c = sum(history.said(r.selection, y) for y in before) / len(before)
            o = sum(history.said(r.selection, y) for y in own) / len(own)
            r.preds["v2"] = r.preds["p"]
            r.feats["x13_applies"] = float(c > 0)
            if c > 0:
                ref = relation(c, o)
                r.preds["reference"], r.preds["blend"] = ref, ex.x13_blend(r.preds["v2"], ref)
            else:
                r.preds["reference"], r.preds["blend"] = float("nan"), r.preds["v2"]
            rows.append(r)

    table = []
    for segment, subset in (("blend applies", [r for r in rows if r.feats["x13_applies"]]), ("all selections", rows)):
        lo, hi = bt.bootstrap_skill(subset, "blend", "v2", metric="log")
        better = sum(bt.log_loss([r for r in subset if r.year == y], "blend") < bt.log_loss([r for r in subset if r.year == y], "v2")
                     for y in tests)
        table.append([segment, "pooled", len(subset), sum(r.label for r in subset), f"{bt.log_loss(subset, 'v2'):.4f}",
                      f"{bt.log_loss(subset, 'blend'):.4f}", f"{100 * bt.skill(subset, 'blend', 'v2', 'log'):.1f}",
                      f"{100 * lo:.1f}", f"{100 * hi:.1f}", f"{better} of {len(tests)}"])
        for y in tests:
            ys = [r for r in subset if r.year == y]
            table.append([segment, y, len(ys), sum(r.label for r in ys), f"{bt.log_loss(ys, 'v2'):.4f}",
                          f"{bt.log_loss(ys, 'blend'):.4f}", f"{100 * bt.skill(ys, 'blend', 'v2', 'log'):.1f}", "", "", ""])
    applies = [r for r in rows if r.feats["x13_applies"]]
    pooled, years_better = table[0][5] < table[0][4], int(table[0][9].split()[0])
    keep = pooled and years_better >= 5
    out = ROOT / f"results/experiments/{CONFIG['id']}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["segment", "year", "selections", "said", "log_loss_v2", "log_loss_blend", "log_loss_skill",
                    "skill_low", "skill_high", "years_blend_better"])
        w.writerows(table)
        w.writerow(["decision", "keep" if keep else "drop", len(applies), "", "", "", "", "", "", ""])
    provenance.write_run_record(out.with_suffix(".run.json"), "scripts/x13_monarch_blend.py", [out], git=started_from)
    for line in table:
        print(line)
    print("decision:", "keep" if keep else "drop")
    return 0


if __name__ == "__main__":
    sys.exit(main())
