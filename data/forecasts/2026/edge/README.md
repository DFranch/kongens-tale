# Edge tables

One file per date on which prices were collected, written by `PYTHONPATH=src python scripts/edge_table.py 2026`.

**Not a bet list.** Each file shows where the betting rule fixed in [docs/locked-run-protocol.md](../../../../docs/locked-run-protocol.md) would bet at that day's best prices, for each frozen model version. Prices and lists change until the speech. No stakes are stored anywhere in this repository.

Columns: `selection`, `bookmaker` and `odds` (best collected price), `bookmakers_with_price`, `never_said`, `direct_signal` (the word is in this year's government texts, news signals, the King's other speeches or the year record's terms), `p_market` (1/odds), `p_panel`, then per version `p_<v>`, `value_<v>` (blended probability × odds; the rule bets above 1.15), `passes_<v>`, and the same with the panel mixed in (`value_<v>_panel`, `passes_<v>_panel`; untested). `p_low_<v>`, `p_high_<v>` and `value_low_<v>` come from refitting the version 200 times on past years drawn with replacement (10th and 90th percentile, and the value at the low end). `said_in_kings_new_year_speeches` and `said_in_predecessors_last_ten` count own and predecessor use; `p_change_of_monarch` (with its `value_` and `passes_`) is what those two counts alone gave at the change of monarch in 1972, a reference that knows nothing about topics (docs/experiments.md). `p_v2_change` (with `value_` and `passes_`) is v2 blended with the change-of-monarch relation, for selections the predecessor said in her last ten speeches. It comes from experiment X13, which met its rule on 1974–1981 with an interval that includes zero. `group` numbers selections that share an accepted wording, `best_in_group` marks the one to look at.

How to read it, from the locked run and the look at v2: the rule found few bets in 2020–2025 and their result was mostly luck. A selection where v1, v2 and the panel all see value is the strongest case; one that passes on a single view is weak.

## 14 December 2026

`edge_2026-12-14.csv` uses the prices in `data/markets/snapshots/prices_2026-12-14.json` and the panel's second round.

- **Bet25** is new (336 rows), and **bet365** has a first, partial list (53 words from affiliate pages; bet365.dk itself redirects to its US site).
- **149 selections priced after the 7 December lists** are in the table, with `added_after_lists` = 1. 130 of them are Bet25's. Two taggers gave the 133 that had no tags from an earlier year a word type and topics (they agreed on the type for 121 of 133). Two raters gave them word properties (correlation 0.92–0.96). The files are `data/processed/word_tags_2026-12-14.csv` and `word_properties_2026-12-14.csv`. The models forecast these selections without training on them, so no other probability moved; this was checked, and the largest difference is 1e-18. The panel has not rated them, so the "with panel" columns equal the model.
- **Added selections that pass the rule:** Vietnam (4.5) on every view, Arktis/-ke (1.85) on v1 and v2, Styrke / Styrken (1.72) on v1, Kangerlussuaq (15.0) on v2 and the X13 view, and Hverdag/Hverdagen (2.25) on the X13 view and the reference. **Vietnam and Arktis/-ke owe their level to one occasion each**: the state banquet for Vietnam in October and the Arctic symposium on 14 December. That is the same caution as for "Arktis".
- Many selections changed only their printed name (Arbejde/-t became Arbejde / Arbejdet, and so on).
- **Where the views agree:** v1, v2 and the change-of-monarch reference all pass on Økonomiske (10.0), Nytårsønsker (3.5) and Jord / Jorden (2.5), with and without the panel. The X13 view passes for 16 selections. It lowers several of the predecessor's words that the King has not used.
