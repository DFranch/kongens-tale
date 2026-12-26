"""Recompute every result from the inputs and report whether it matches what is committed.

Usage: PYTHONPATH=src python scripts/reproduce.py

Steps: check the inputs against their checksums, run the unit tests, rebuild the tables, rerun the
development backtest, the dry run, the forecast, the experiments made after the locked run and
(once it has been made) the locked run.
Afterwards every result file is compared byte for byte with the committed version.
Exit code 0 only if every step passed and every result file is identical.

Needs the package versions in requirements.lock (see docs/reproducibility.md).
Takes about 25 minutes.
"""
from __future__ import annotations

import os
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STEPS = [
    ("inputs match their checksums", ["scripts/verify_inputs.py"]),
    ("unit tests", ["-m", "unittest", "discover", "-s", "tests"]),
    ("dossiers are valid", ["scripts/validate_dossiers.py"]),
    ("tables: word counts and selections", ["scripts/build_tables.py"]),
    ("tables: merged speech labels", ["scripts/merge_annotations.py"]),
    ("development backtest 1990-2019", ["scripts/run_backtest.py"]),
    ("dry run of the locked test, 2014-2019", ["scripts/run_locked.py", "--dry-run"]),
    ("forecast 2026", ["scripts/forecast.py", "2026"]),
    ("tables: word properties and related words", ["scripts/build_word_features.py"]),
    ("experiments after the locked run (development years)", ["scripts/run_experiment.py"]),
    ("combination bets on development years", ["scripts/combination_backtest.py"]),
    ("change of monarch, 1973-1981", ["scripts/monarch_change.py"]),
    ("X13: v2 blended with the change-of-monarch relation, 1974-1981", ["scripts/x13_monarch_blend.py"]),
    ("X14: a larger weight on the King's own speeches, 1974-1981", ["scripts/x14_own_speeches_weight.py"]),
    ("forecast 2026 from the later version", ["scripts/forecast_version.py", "v2", "2026"]),
    ("look at the later version on 2020-2025, recomputed and compared", ["scripts/look_locked.py", "v2"]),
    ("forecast 2026 for selections priced after the lists", ["scripts/forecast_added.py", "2026"]),
    ("edge table at the collected prices", ["scripts/edge_table.py", "2026"]),
    ("simulation of the betting rule on the 2025 speech", ["scripts/simulate_year.py", "2025"]),
    ("figures of the Danish pages", ["scripts/make_figures.py"]),
]
RESULTS = ["data/processed/word_counts_by_year.csv", "data/processed/selections_2026.csv",
           "data/processed/paragraph_labels.csv", "data/processed/speech_labels.csv",
           "results/backtest_development.csv",
           "data/forecasts/dry-run/predictions.csv", "data/forecasts/dry-run/report.txt",
           "data/forecasts/2026/word_probabilities.csv", "data/forecasts/2026/count_markets.csv",
           "data/forecasts/2026/combinations.csv", "data/forecasts/2026/added_selections.csv",
           "data/processed/word_properties_2026-12-14.csv", "data/processed/word_tags_2026-12-14.csv",
           "data/processed/word_properties_2026-12-20.csv", "data/processed/word_tags_2026-12-20.csv",
           "data/forecasts/locked/predictions.csv", "data/forecasts/locked/report.txt",
           "data/processed/word_ratings_round_2.csv", "data/processed/word_properties.csv", "data/processed/related_words.csv",
           "results/combinations.csv", "results/monarch_change.csv", "results/monarch_change_words.csv",
           "data/forecasts/2026-v2/word_probabilities.csv", "data/forecasts/2026-v2/combinations.csv",
           "data/forecasts/locked/look_v2.csv", "data/forecasts/locked/look_v2.txt",
           "data/forecasts/simulations/2025/report.txt", "data/forecasts/simulations/2025/summary.csv",
           "data/forecasts/simulations/2025/bets.csv"]


def main() -> int:
    env = {**os.environ, "PYTHONPATH": str(ROOT / "src")}
    steps = list(STEPS)
    if (ROOT / "data/forecasts/locked/run.json").exists():
        steps.append(("locked run 2020-2025 recomputed and compared", ["scripts/run_locked.py", "--locked"]))
    failed = []
    for label, args in steps:
        start = time.time()
        done = subprocess.run([sys.executable, *args], cwd=ROOT, env=env, capture_output=True, text=True)
        ok = done.returncode == 0
        print(f"{'ok    ' if ok else 'FAILED'} {label} ({time.time() - start:.0f} s)", flush=True)
        if not ok:
            failed.append(label)
            print((done.stdout + done.stderr)[-1500:])
    print("\nResult files against the committed version:")
    different = []
    experiments = sorted(str(p.relative_to(ROOT)) for folder in ("results/experiments", "data/forecasts/2026/edge")
                         for p in (ROOT / folder).glob("*.csv"))
    experiments += sorted(f"../historien/figurer/{p.name}" for p in (ROOT.parent / "historien/figurer").glob("*.svg"))
    for name in RESULTS + experiments:
        tracked = subprocess.run(["git", "ls-files", "--error-unmatch", name], cwd=ROOT, capture_output=True)
        if tracked.returncode != 0:
            status = "not committed yet"
            different.append(name)
        elif subprocess.run(["git", "diff", "--quiet", "HEAD", "--", name], cwd=ROOT).returncode == 0:
            status = "identical"
        else:
            status = "DIFFERENT"
            different.append(name)
        print(f"  {status:18s} {name}")
    if failed or different:
        print(f"\nNot reproduced: {len(failed)} step(s) failed, {len(different)} file(s) differ.")
        return 1
    print(f"\nReproduced: all {len(steps)} steps passed and all {len(RESULTS) + len(experiments)} result files are identical.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
