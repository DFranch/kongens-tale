# kongens-tale

Predicting which words the King of Denmark will say in the New Year's speech, and checking honestly whether those predictions are any good.

- [PLAN.md](PLAN.md): the full plan (data collection, speech breakdown, verification, betting rules).
- [docs/backtest.md](docs/backtest.md): backtest results so far.
- [docs/locked-run-protocol.md](docs/locked-run-protocol.md): how the one-off test on 2020–2025 is run, fixed before it is run.
- [docs/locked-run.md](docs/locked-run.md): what that test showed.
- [docs/experiments.md](docs/experiments.md): what has been tried since, on development years only, and the versions that came out of it.
- [docs/postmortem-plan.md](docs/postmortem-plan.md): what will be scored after the speech, fixed before it.
- [docs/review-2026-12-21.md](docs/review-2026-12-21.md): an independent review of the code and the method, and what was corrected.
- [docs/reproducibility.md](docs/reproducibility.md): how to recompute every result from a fresh copy and what cannot be recomputed.

Stakes, bankroll and account details are never stored in this repo.

## Layout

- `data/markets/`: bookmaker rules and odds. `data/raw/`: collected sources. `data/processed/`: tables built from them.
- `results/`: scores of the development backtest and of the experiments. `data/forecasts/`: predictions (dry run, locked run, 2026).
- `experiments/`: one file per experiment made after the locked run (hypothesis, source of the idea, decision rule). `models/`: the frozen model versions.
- `docs/data-dictionary.md` describes every file; `docs/decisions.md` records decisions; `docs/agent-briefs/` holds the brief given to every agent.
- The speech texts (New Year's speeches, government speeches, the King's other speeches) are in `data/raw/*/text/`, each with its source link and checksum in the folder's `manifest.json`. The texts belong to their speakers and publishers; they are kept here so that the results can be recomputed. Press articles are never stored, only links.

## Checks

One command recomputes everything and compares it with the committed results:

```
PYTHONPATH=src python scripts/reproduce.py
```

The single steps:

```
PYTHONPATH=src python scripts/verify_inputs.py
python scripts/validate_markets.py
python scripts/validate_dossiers.py
PYTHONPATH=src python -m unittest discover -s tests
python scripts/build_tables.py
python scripts/annotation_agreement.py
python scripts/merge_annotations.py
PYTHONPATH=src python scripts/run_backtest.py
PYTHONPATH=src python scripts/run_locked.py --dry-run
PYTHONPATH=src python scripts/forecast.py 2026
PYTHONPATH=src python scripts/build_word_features.py
PYTHONPATH=src python scripts/run_experiment.py
PYTHONPATH=src python scripts/combination_backtest.py
PYTHONPATH=src python scripts/monarch_change.py
PYTHONPATH=src python scripts/forecast_version.py v2 2026
PYTHONPATH=src python scripts/look_locked.py v2
PYTHONPATH=src python scripts/edge_table.py 2026
PYTHONPATH=src python scripts/simulate_year.py 2025
```

## Code

- `src/kongens_tale/settlement.py`: which wordings count for a selection, as the bookmakers settle it.
- `src/kongens_tale/backtest.py`: features, models, walk-forward test, forecast, scores.
- `src/kongens_tale/themes.py`, `events.py`: theme and event context (tested and dropped as model features; see the backtest log).
- `src/kongens_tale/counts.py`: how many times a word is said, for over/under markets.
- `src/kongens_tale/betting.py`: the betting rule and price loading used by the locked run.
- `src/kongens_tale/experiments.py`: experiments after the locked run: extra features, candidate models scored against the frozen one, forecasts of later versions.
- `src/kongens_tale/provenance.py`: input checksums and the run record written next to every result.
