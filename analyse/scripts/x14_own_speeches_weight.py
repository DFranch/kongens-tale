"""X14: should the new monarch's own speeches weigh more than X13 gives them?

Usage: PYTHONPATH=src python scripts/x14_own_speeches_weight.py

Design and decision rule: experiments/X14-own-speeches-weight.json (written before the run).
The same test years, word model and relation as X13 (scripts/x13_monarch_blend.py): Margrethe II's speeches
1974-1981, v2 trained from 1947 up to the year before, and the relation on Frederik IX's last ten speeches and
Margrethe II's own speeches so far, fitted leaving the test year out. The weight on the relation is 0.5 in X13;
X14 chooses it from 0.5, 0.75 and 1.0 on the other six test years, for each test year in turn.
The 2025 speech (v2 trained up to 2024, own speeches = 2024) is scored for information only: it is a year
already seen, a look, and it does not enter the decision.
Writes results/experiments/X14-own-speeches-weight.csv with a run record.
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
CONFIG = json.loads((ROOT / "experiments/X14-own-speeches-weight.json").read_text(encoding="utf-8"))
CHANGE = 1972
WEIGHTS = (0.5, 0.75, 1.0)
LOOK_YEAR, LOOK_CHANGE = 2025, bt.FIRST_FREDERIK_YEAR


def blend_all(r: bt.Row) -> None:
    for w in WEIGHTS:
        r.preds[f"w{w}"] = ex.monarch_blend(r.preds["v2"], r.preds["reference"], w) if r.feats["applies"] else r.preds["v2"]


def main() -> int:
    started_from = provenance.git_state()
    first, last = CONFIG["test_years"]
    v2 = json.loads((ROOT / "models/v2.json").read_text(encoding="utf-8"))["spec"]
    spec = dict(v2, first_year=1947)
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
            r.preds["v2"], r.feats["applies"] = r.preds["p"], float(c > 0)
            r.preds["reference"] = relation(c, o) if c > 0 else float("nan")
            blend_all(r)
            rows.append(r)

    applies = [r for r in rows if r.feats["applies"]]

    def chosen_on(years: list[int]) -> float:
        subset = [r for r in applies if r.year in years]
        return min(WEIGHTS, key=lambda w: (round(bt.log_loss(subset, f"w{w}"), 10), w))

    chosen = {y: chosen_on([t for t in tests if t != y]) for y in tests}
    for r in rows:
        r.preds["x13"], r.preds["x14"] = r.preds["w0.5"], r.preds[f"w{chosen[r.year]}"]
    weight_all = chosen_on(tests)

    table = []
    for segment, subset in (("blend applies", applies), ("all selections", rows)):
        lo, hi = bt.bootstrap_skill(subset, "x14", "x13", metric="log")
        per_year = {y: [r for r in subset if r.year == y] for y in tests}
        not_worse = sum(bt.log_loss(ys, "x14") <= bt.log_loss(ys, "x13") + 1e-12 for ys in per_year.values())
        table.append([segment, "pooled", "", len(subset), sum(r.label for r in subset),
                      f"{bt.log_loss(subset, 'v2'):.4f}", f"{bt.log_loss(subset, 'x13'):.4f}",
                      f"{bt.log_loss(subset, 'x14'):.4f}", f"{100 * bt.skill(subset, 'x14', 'x13', 'log'):.1f}",
                      f"{100 * lo:.1f}", f"{100 * hi:.1f}", f"{not_worse} of {len(tests)}"])
        for y, ys in per_year.items():
            table.append([segment, y, chosen[y], len(ys), sum(r.label for r in ys), f"{bt.log_loss(ys, 'v2'):.4f}",
                          f"{bt.log_loss(ys, 'x13'):.4f}", f"{bt.log_loss(ys, 'x14'):.4f}",
                          f"{100 * bt.skill(ys, 'x14', 'x13', 'log'):.1f}", "", "", ""])
    # each fixed weight on the selections where the blend applies; skill is over X13 (weight 0.5)
    fixed = [["fixed weight", "pooled", w, len(applies), sum(r.label for r in applies),
              f"{bt.log_loss(applies, 'v2'):.4f}", f"{bt.log_loss(applies, 'w0.5'):.4f}",
              f"{bt.log_loss(applies, f'w{w}'):.4f}", f"{100 * bt.skill(applies, f'w{w}', 'w0.5', 'log'):.1f}",
              "", "", ""] for w in WEIGHTS]

    # 2025, for information only (a year already seen): v2 trained up to 2024, own speeches = 2024
    relation = ex.share_relation(corpus, CHANGE, fit_years)
    recent = bt.load_corpus(LOOK_YEAR)
    history = bt.History(recent, selections, LOOK_YEAR)
    before_look = [y for y in recent.years if y < LOOK_CHANGE][-10:]
    own_look = [y for y in recent.years if LOOK_CHANGE <= y < LOOK_YEAR]
    look = []
    for r in ex.predict_list(v2, LOOK_YEAR, selections, look=True):
        c = sum(history.said(r.selection, y) for y in before_look) / len(before_look)
        o = sum(history.said(r.selection, y) for y in own_look) / len(own_look)
        r.preds["v2"], r.feats["applies"] = r.preds["p"], float(c > 0)
        r.preds["reference"] = relation(c, o) if c > 0 else float("nan")
        blend_all(r)
        if r.feats["applies"]:
            look.append(r)
    look_rows = [["look 2025 (information only)", LOOK_YEAR, w, len(look), sum(r.label for r in look),
                  f"{bt.log_loss(look, 'v2'):.4f}", f"{bt.log_loss(look, 'w0.5'):.4f}",
                  f"{bt.log_loss(look, f'w{w}'):.4f}", f"{100 * bt.skill(look, f'w{w}', 'w0.5', 'log'):.1f}",
                  "", "", ""] for w in WEIGHTS]

    pooled_better = float(table[0][7]) < float(table[0][6])
    keep = pooled_better and int(table[0][11].split()[0]) >= 5
    out = ROOT / f"results/experiments/{CONFIG['id']}.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["segment", "year", "weight", "selections", "said", "log_loss_v2", "log_loss_x13", "log_loss_x14",
                    "skill_x14_over_x13", "skill_low", "skill_high", "years_x14_not_worse"])
        w.writerows(table + fixed + look_rows)
        w.writerow(["decision", "keep" if keep else "drop", weight_all, len(applies), "", "", "", "", "", "", "", ""])
    provenance.write_run_record(out.with_suffix(".run.json"), "scripts/x14_own_speeches_weight.py", [out],
                                git=started_from)
    for line in table + fixed + look_rows:
        print(line)
    print("weight chosen on all seven years:", weight_all, "| decision:", "keep" if keep else "drop")
    return 0


if __name__ == "__main__":
    sys.exit(main())
