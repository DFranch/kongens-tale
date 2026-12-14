# Edge tables

One file per date on which prices were collected, written by `PYTHONPATH=src python scripts/edge_table.py 2026`.

**Not a bet list.** Each file shows where the betting rule fixed in [docs/locked-run-protocol.md](../../../../docs/locked-run-protocol.md) would bet at that day's best prices, for each frozen model version. Prices and lists change until the speech. No stakes are stored anywhere in this repository.

Columns: `selection`, `bookmaker` and `odds` (best collected price), `bookmakers_with_price`, `never_said`, `direct_signal` (the word is in this year's government texts, news signals, the King's other speeches or the year record's terms), `p_market` (1/odds), `p_panel`, then per version `p_<v>`, `value_<v>` (blended probability × odds; the rule bets above 1.15), `passes_<v>`, and the same with the panel mixed in (`value_<v>_panel`, `passes_<v>_panel`; untested). `p_low_<v>`, `p_high_<v>` and `value_low_<v>` come from refitting the version 200 times on past years drawn with replacement (10th and 90th percentile, and the value at the low end). `said_in_kings_new_year_speeches` and `said_in_predecessors_last_ten` count own and predecessor use; `p_change_of_monarch` (with its `value_` and `passes_`) is what those two counts alone gave at the change of monarch in 1972, a reference that knows nothing about topics (docs/experiments.md). `p_v2_change` (with `value_` and `passes_`) is v2 blended with the change-of-monarch relation, for selections the predecessor said in her last ten speeches. It comes from experiment X13, which met its rule on 1974–1981 with an interval that includes zero. `group` numbers selections that share an accepted wording, `best_in_group` marks the one to look at.

How to read it, from the locked run and the look at v2: the rule found few bets in 2020–2025 and their result was mostly luck. A selection where v1, v2 and the panel all see value is the strongest case; one that passes on a single view is weak.

## 14 December 2026

`edge_2026-12-14.csv` uses the prices in `data/markets/snapshots/prices_2026-12-14.json` and the panel's second round.

- **Bet25** is new (336 rows), and **bet365** has a first, partial list (53 words from affiliate pages; bet365.dk itself redirects to its US site).
- **149 priced selections are not in the table**, because they are not on the 7 December lists that the models were trained on. 130 of them are Bet25's. Examples: Arktis/-ke, Finland, Belgien, Ambassade, Beredskab, Forældre, Forståelse. Forecasting them needs word-type tags and word properties for the new words first.
- Many selections changed only their printed name (Arbejde/-t became Arbejde / Arbejdet, and so on).
- **Where the views agree:** v1, v2 and the change-of-monarch reference all pass on Økonomiske (10.0), Nytårsønsker (3.5) and Jord / Jorden (2.5), with and without the panel. The X13 view passes for 16 selections. It lowers several of the predecessor's words that the King has not used.
