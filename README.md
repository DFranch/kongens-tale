# kongens-tale

Predicting which words the King of Denmark will say in the New Year's speech, and checking honestly whether those predictions are any good.

- [PLAN.md](PLAN.md): the full plan (data collection, speech breakdown, verification, betting rules).
- [docs/backtest.md](docs/backtest.md): backtest results so far.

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
```
