# Edge tables

One file per date on which prices were collected, written by `PYTHONPATH=src python scripts/edge_table.py 2026`.

**Not a bet list.** Each file shows where the betting rule fixed in [docs/locked-run-protocol.md](../../../../docs/locked-run-protocol.md) would bet at that day's best prices, for each frozen model version. Prices and lists change until the speech. No stakes are stored anywhere in this repository.

Columns: `selection`, `bookmaker` and `odds` (best collected price), `bookmakers_with_price`, `never_said`, `direct_signal` (the word is in this year's government texts, news signals, the King's other speeches or the year record's terms), `p_market` (1/odds), `p_panel`, then per version `p_<v>`, `value_<v>` (blended probability × odds; the rule bets above 1.15), `passes_<v>`, and the same with the panel mixed in (`value_<v>_panel`, `passes_<v>_panel`; untested). `p_low_<v>`, `p_high_<v>` and `value_low_<v>` come from refitting the version 200 times on past years drawn with replacement (10th and 90th percentile, and the value at the low end). `said_in_kings_new_year_speeches` and `said_in_predecessors_last_ten` count own and predecessor use; `p_change_of_monarch` (with its `value_` and `passes_`) is what those two counts alone gave at the change of monarch in 1972, a reference that knows nothing about topics (docs/experiments.md). `group` numbers selections that share an accepted wording, `best_in_group` marks the one to look at.

How to read it, from the locked run and the look at v2: the rule found few bets in 2020–2025 and their result was mostly luck. A selection where v1, v2 and the panel all see value is the strongest case; one that passes on a single view is weak.
