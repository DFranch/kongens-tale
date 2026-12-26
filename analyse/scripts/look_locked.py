"""One labelled look at a later model version on the locked years 2020-2025. A look, not a test.

Usage: PYTHONPATH=src python scripts/look_locked.py VERSION      (e.g. v2)

The locked years were used once to test the frozen first version (docs/locked-run.md). A later version
was chosen on development years only; this shows how it would have done on 2020-2025 next to v1, on the
stand-in vocabulary and at the realistic stand-in prices stored by the locked run. The version is not
changed by what the look shows (docs/experiments.md says in advance what follows from it).

Writes data/forecasts/locked/look_<VERSION>.csv and look_<VERSION>.txt with a run record. Once they
exist the script only recomputes and compares.
"""
from __future__ import annotations

import contextlib
import csv
import io
import json
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
LOCKED = ROOT / "data/forecasts/locked"
YEARS = [2020, 2025]


def report(version: str) -> tuple[list[list], str]:
    spec = json.loads((ROOT / f"models/{version}.json").read_text(encoding="utf-8"))["spec"]
    first = json.loads((ROOT / "models/v1.json").read_text(encoding="utf-8"))["spec"]
    config = {"id": f"look-{version}", "test_years": YEARS, "base": first, "candidate": spec}
    table = ex.run(config, look=True)
    rows = ex.scored_rows(config, look=True)
    text = io.StringIO()
    with contextlib.redirect_stdout(text):
        print(f"A look at {version} on the locked years {YEARS[0]}-{YEARS[1]}, next to v1. Stand-in vocabulary.")
        print("Skill is the improvement of the later version over v1; the interval is a bootstrap over the six years.\n")
        for line in table:
            print(f"{line[2]:20s} n {line[3]:5d} said {line[4]:4d}  log loss v1 {line[5]} {version} {line[6]}  "
                  f"skill {float(line[7]):+.3f} [{float(line[8]):+.3f}, {float(line[9]):+.3f}]  "
                  f"Brier skill {float(line[12]):+.3f}  slope v1 {line[15]} {version} {line[16]}")
        print("\nBy year, all selections (log-loss skill over v1) and never-said words (said, expected by v1, by "
              f"{version}):")
        for year in range(YEARS[0], YEARS[1] + 1):
            seg = [r for r in rows if r.year == year]
            never = [r for r in seg if r.feats["never_said"]]
            print(f"  {year}  {bt.skill(seg, 'candidate', 'base', 'log_loss'):+.3f}   never said: "
                  f"{sum(r.label for r in never)} said, {sum(r.preds['base'] for r in never):.1f} expected by v1, "
                  f"{sum(r.preds['candidate'] for r in never):.1f} by {version}")
        # the betting rule at the realistic stand-in prices the locked run stored
        with (LOCKED / "predictions.csv").open(encoding="utf-8") as fh:
            odds = {(int(r["year"]), r["selection"]): float(r["odds"]) for r in csv.DictReader(fh)
                    if r["vocabulary"] == "stand-in"}
        print("\nBetting rule at the realistic stand-in prices of the locked run (unchanged rule):")
        for name, label in (("base", "v1"), ("candidate", version)):
            placed = [(r, odds[r.year, r.selection]) for r in rows
                      if betting.should_bet(r.preds[name], odds[r.year, r.selection], r.feats)]
            profit = sum(o * r.label - 1 for r, o in placed)
            print(f"  {label}: {len(placed)} bets, {sum(r.label for r, _ in placed)} won, "
                  f"return per unit staked {profit / len(placed) if placed else 0:+.3f}")
            for r, o in sorted(placed, key=lambda t: (t[0].year, t[0].selection)):
                print(f"      {r.year} {r.selection:28s} odds {o:6.2f}  p {r.preds[name]:.3f}  {'said' if r.label else 'not said'}")
    return table, text.getvalue()


def main() -> int:
    version = sys.argv[1]
    started_from = provenance.git_state()
    scores, text = LOCKED / f"look_{version}.csv", LOCKED / f"look_{version}.txt"
    table, printed = report(version)
    rendered = io.StringIO()
    w = csv.writer(rendered, lineterminator="\n")
    w.writerow(ex.HEADER)
    w.writerows(table)
    if scores.exists() and text.exists():
        same = scores.read_text(encoding="utf-8") == rendered.getvalue() and text.read_text(encoding="utf-8") == printed
        print(f"The look at {version} has been made; recomputed: {'identical' if same else 'DIFFERENT'}.")
        return 0 if same else 1
    scores.write_text(rendered.getvalue(), encoding="utf-8")
    text.write_text(printed, encoding="utf-8")
    provenance.write_run_record(LOCKED / f"look_{version}.run.json", f"scripts/look_locked.py {version}",
                                [scores, text], git=started_from)
    print(printed)
    return 0


if __name__ == "__main__":
    sys.exit(main())
