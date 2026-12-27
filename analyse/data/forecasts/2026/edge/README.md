# Edge tables

One file per price collection or panel round (named after the later of the two dates), written by `PYTHONPATH=src python scripts/edge_table.py 2026`.

**Not a bet list.** Each file shows where the betting rule fixed in [docs/locked-run-protocol.md](../../../../docs/locked-run-protocol.md) would bet at that day's best prices, for each frozen model version. Prices and lists change until the speech. No stakes are stored anywhere in this repository.

Columns: `selection`, `bookmaker` and `odds` (best collected price), `bookmakers_with_price`, `never_said`, `direct_signal` (the word is in this year's government texts, news signals, the King's other speeches or the year record's terms), `p_market` (1/odds), `p_panel`, then per version `p_<v>`, `value_<v>` (blended probability × odds; the rule bets above 1.15), `passes_<v>`, and the same with the panel mixed in (`value_<v>_panel`, `passes_<v>_panel`; untested). `p_low_<v>`, `p_high_<v>` and `value_low_<v>` come from refitting the version 200 times on past years drawn with replacement (10th and 90th percentile, and the value at the low end). `said_in_kings_new_year_speeches` and `said_in_predecessors_last_ten` count own and predecessor use; `p_change_of_monarch` (with its `value_` and `passes_`) is what those two counts alone gave at the change of monarch in 1972, a reference that knows nothing about topics (docs/experiments.md). `p_v2_change` (with `value_` and `passes_`) is v2 blended with the change-of-monarch relation, for selections the predecessor said in her last ten speeches. It comes from experiment X13, which met its rule on 1974–1981 with an interval that includes zero. `group` numbers selections that share an accepted wording, `best_in_group` marks the one to look at.

**`value` is not an expected return.** On past years at odds 2.5 to 12 the rule promised about +40% and gave −13% on 22 bets (`docs/review-2026-12-21.md`, corrected on 26 December).

How to read it, from the locked run and the look at v2: the rule found few bets in 2020–2025 and their result was mostly luck. A selection where v1, v2 and the panel all see value is the strongest case; one that passes on a single view is weak.

## 14 December 2026

`edge_2026-12-14.csv` uses the prices in `data/markets/snapshots/prices_2026-12-14.json` and the panel's second round. For the selections priced after the lists it uses the panel's round on them (`panel/panel_added_2026-12-14.csv`).

- **Bet25** is new (336 rows), and **bet365** has a first, partial list (53 words from affiliate pages; bet365.dk itself redirects to its US site).
- **149 selections priced after the 7 December lists** are in the table, with `added_after_lists` = 1. 130 of them are Bet25's. Two taggers gave the 133 that had no tags from an earlier year a word type and topics (they agreed on the type for 121 of 133). Two raters gave them word properties (correlation 0.92–0.96). The files are `data/processed/word_tags_2026-12-14.csv` and `word_properties_2026-12-14.csv`. The models forecast these selections without training on them, so no other probability moved; this was checked, and the largest difference is 1e-18. The panel has not rated them, so the "with panel" columns equal the model.
- **Added selections that pass the rule:** Vietnam (4.5) on every view, Arktis/-ke (1.85) on v1 and v2, Styrke / Styrken (1.72) on v1, Kangerlussuaq (15.0) on v2 and the X13 view, and Hverdag/Hverdagen (2.25) on the X13 view and the reference. **Vietnam and Arktis/-ke owe their level to one occasion each**: the state banquet for Vietnam in October and the Arctic symposium on 14 December. That is the same caution as for "Arktis".
- **With the panel's round on the added selections**, only Vietnam still passes on v1 (value 1.16). Arktis/-ke (1.15) and Styrke / Styrken (1.13) fall just short, and so do Kangerlussuaq and Vietnam on v2. The panel puts Vietnam at 0.02 against v1's 0.67, so it passes only because the model carries two thirds of the weight; read it as a disagreement, not a bet. For Værnepligtige / Værnepligt (1.5) and Beredskab / Beredskabet (1.25) the panel is far above the models (0.69 and 0.92) and close to the market; neither passes on any view.
- Many selections changed only their printed name (Arbejde/-t became Arbejde / Arbejdet, and so on).
- **Where the views agree:** v1, v2 and the change-of-monarch reference all pass on Økonomiske (10.0), Nytårsønsker (3.5) and Jord / Jorden (2.5), with and without the panel. The X13 view passes for 18 selections, 3 of them added after the lists. It lowers several of the predecessor's words that the King has not used.

## 20 December 2026

`edge_2026-12-20.csv` uses the prices in `data/markets/snapshots/prices_2026-12-20.json`, the panel's third round and its round of 20 December on the 161 selections priced after the lists.

- **Prices:** 1,830 rows from 8 bookmakers. LeoVegas and Expekt are new; they share one sportsbook with 244 words at identical prices. bet365 is unchanged: 53 words from affiliate pages, the newest dated 18 December. Danske Spil has 404 words, 24 count lines and 13 combinations, and its word prices were checked against its live feed. The report is `prices_2026-12-20_report.md`.
- **Where the rule passes:** 28 selections on v1 and 30 on v2. 11 (v1) and 14 (v2) still pass at the low end of the range, and 18 pass on the X13 view.
- **Where every version and the change-of-monarch reference agree:** Økonomiske (10.0), Nytårsønsker (3.5), Jord / Jorden (2.5) and Sommer / Sommeren (2.0). With the panel mixed in, Sommer / Sommeren no longer passes.
- **Added selections:** Vietnam (4.5) still passes on v1 and v2 although the panel gives it 0.03, so read it as a disagreement. Arktis/-ke (1.85) passes on v1, v2 and v1 with the panel. Both owe their level to one occasion each.

## 21 December 2026

`edge_2026-12-21.csv` uses the same prices as the table of 20 December, with the panel's fourth round and its round of 21 December on the added selections.

- **The model columns are unchanged.** The rule still passes for 28 selections on v1, 30 on v2 and 18 on the X13 view. With the panel mixed in it passes for 21 (v1, 21 before) and 22 (v2, 20 before): Atter, Tillid / Tilliden, Kangerlussuaq, Opgaver and Sommer / Sommeren come in on one or both, and Herning, Arktis/-ke and Mærkedag drop out.
- **`direct_signal` is corrected on 93 rows.** The year record's terms had not reached this column. No bet depends on it.
- For the seven entries the panel was not blind to, `p_panel` is round 3's answer (see the README one folder up).

## 27 December 2026

`edge_2026-12-27.csv` uses the prices of 27 December (`prices_2026-12-27.json`) and, for Bet25, whose feed was empty that day, those of 26 December. The probabilities are the ones of 21 December: none has moved.

- **Prices since 20 December:** Danske Spil raised 55 of 404 words and lowered 10 by 26 December, most by one step of its price ladder. By the next day it had changed nine prices, among them NATO (1.75 to 2.75) and EU (3.0 to 4.5). The other bookmakers moved little.
- **Where the rule passes:** 30 selections on v1, 33 on v2 and 22 on the X13 view. With the panel mixed in it passes for 24 (v1) and 25 (v2). A higher price makes the rule like a word more, so part of the increase is only that.
- **No forecast:** four words that came on Danske Spil's list after 20 December are priced but not in the table.
- The registered picks at these prices are in `predictions/2026/README.md`.
