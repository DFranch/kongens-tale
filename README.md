# kongens-tale

Predicting which words the King of Denmark will say in the New Year's speech, and checking honestly whether those predictions are any good.

- [PLAN.md](PLAN.md): the full plan (data collection, speech breakdown, verification, betting rules).
- [docs/backtest.md](docs/backtest.md): backtest results so far.
- [docs/locked-run-protocol.md](docs/locked-run-protocol.md): how the one-off test on 2020–2025 is run, fixed before it is run.

Stakes, bankroll and account details are never stored in this repo.

## Layout

- `data/markets/`: bookmaker rules and odds. `data/raw/`: collected sources. `data/processed/`: tables built from them.
- `docs/data-dictionary.md` describes every file; `docs/decisions.md` records decisions.
- Speech texts are not stored here. Rebuild them with the fetch scripts in `data/raw/*/`.

## Checks

```
python scripts/validate_markets.py
python scripts/validate_dossiers.py
PYTHONPATH=src python -m unittest discover -s tests
python scripts/build_tables.py
python scripts/annotation_agreement.py
python scripts/merge_annotations.py
PYTHONPATH=src python scripts/run_backtest.py
PYTHONPATH=src python scripts/run_locked.py --dry-run
PYTHONPATH=src python scripts/forecast.py 2026
```

## Code

- `src/kongens_tale/settlement.py`: which wordings count for a selection, as the bookmakers settle it.
- `src/kongens_tale/backtest.py`: features, models, walk-forward test, forecast, scores.
- `src/kongens_tale/themes.py`, `events.py`: theme and event context (tested and dropped as model features; see the backtest log).
- `src/kongens_tale/counts.py`: how many times a word is said, for over/under markets.
- `src/kongens_tale/betting.py`: the betting rule and price loading used by the locked run.
