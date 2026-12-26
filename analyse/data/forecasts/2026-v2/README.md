# 2026 forecast, version 2

Written by `PYTHONPATH=src python scripts/forecast_version.py v2 2026` from `models/v2.json`: the frozen first version plus word properties plus a calibration step, chosen on development years only ([docs/experiments.md](../../../docs/experiments.md)).

The first version's forecast in `../2026/` is unchanged and remains the tested model. This folder is a second opinion, not a replacement.

- `word_probabilities.csv`: one row per distinct selection. `p_v1` is the first version, `p_v2_before_calibration` and `p_v2` this version, `p_panel` the language-model panel's latest round (`../2026/panel/`), `p_forecast` = v2 and panel combined (two thirds and one third in log-odds, as in v1). `register`, `specificity`, `polarity`, `everyday` are the taggers' mean ratings of the word.
- `combinations.csv`: one row per "all of these are said" market. `p_estimate` = product^0.8 × smallest^0.2, between independent and fully tied; a cautious estimate (see the combination analysis in docs/experiments.md).
- `run.json`: the run record.

Count markets do not depend on the word model; they are in `../2026/count_markets.csv`.

Known bias, shared with v1: never-said words on a fresh list are probably said two to three times as often as either version expects.
