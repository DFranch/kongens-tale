"""Run experiments (experiments/*.json) on development years and write their scores.

Usage: PYTHONPATH=src python scripts/run_experiment.py            every experiment
       PYTHONPATH=src python scripts/run_experiment.py X01 X03    only these (by id prefix)

Writes results/experiments/<id>.csv with a run record next to it, and results/experiments/summary.csv
(the headline line of every experiment). Skill is the candidate's improvement over the base; the
interval is a bootstrap over whole years with a fixed seed.
"""
from __future__ import annotations

import csv
import sys

from kongens_tale import experiments as ex
from kongens_tale import provenance


def main() -> int:
    started_from = provenance.git_state()
    wanted = sys.argv[1:]
    configs = [c for c in ex.load_configs() if not wanted or any(c["id"].startswith(w) for w in wanted)]
    for config in configs:
        table = ex.run(config)
        out = ex.write(config, table)
        provenance.write_run_record(out.with_suffix(".run.json"), f"scripts/run_experiment.py {config['id']}",
                                    [out], git=started_from)
        print(f"\n{config['id']}: {config['hypothesis']}")
        for line in table:
            print(f"  {line[1]:9s} {line[2]:20s} n {line[3]:6d}  log-loss skill {float(line[7]):+.3f} "
                  f"[{float(line[8]):+.3f}, {float(line[9]):+.3f}]  Brier skill {float(line[12]):+.3f}  "
                  f"slope {line[15]} -> {line[16]}")
    # headline of every experiment that has results: first period, base rate under 20%
    lines = []
    generic = {c["id"] for c in ex.load_configs()}   # experiments with their own runner keep their own table
    for path in sorted(p for p in ex.RESULTS.glob("X*.csv") if p.stem in generic):
        with path.open(encoding="utf-8") as fh:
            rows = list(csv.reader(fh))[1:]
        lines += [r for r in rows if r[1] == rows[0][1]]
    with (ex.RESULTS / "summary.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(ex.HEADER)
        w.writerows(lines)
    return 0


if __name__ == "__main__":
    sys.exit(main())
