# Post-mortem plan for the 2026 speech

Written on 7 December 2026, before the speech. The script (`scripts/postmortem.py`) is committed with it and refuses to run until the published text is in `data/raw/speeches/text/2026.txt`.

## What is scored

Every probability that was committed before the speech, on the 594 distinct selections of the 2026 lists, against the text published on kongehuset.dk:

| Source | File |
|---|---|
| Baseline (B3) and version 1 | `data/forecasts/2026/word_probabilities.csv` |
| Version 2 | `data/forecasts/2026-v2/word_probabilities.csv` |
| The language-model panel, and each version combined with it | the latest panel round before the speech |
| The market (1 / best price) | the latest edge table before the speech |
| The change-of-monarch reference | the same edge table (`p_change_of_monarch`) |

Scores: Brier score and log loss, and how many selections were said against how many each source expected. Segments: all; said in at most one of the last ten speeches; never said before.

If the forecasts are refreshed before the speech (new prices, a second panel round, an updated year record), the refreshed files are the ones scored, and the earlier ones stay in the git history.

## Questions fixed in advance

1. **Is version 2 better than version 1 without hindsight?** Log loss on all selections and on the rarely said ones. This is the first test of the word properties where the taggers cannot have known the speech. One speech is a small sample: a difference under about 2% says nothing either way.
2. **How far off is the level of never-said words?** Said against expected, for each source. Both versions expect about 2 of 319; the real lists of 2020–2025 suggest 6 to 9.
3. **Does the panel earn its weight?** Its log loss against both versions, and whether mixing it in helped. Its weight (one third) stays until this is known.
4. **What did the fixed betting rule do?** Bets, wins and return per unit for each version, with and without the panel, against betting on everything priced. A handful of bets is luck in either direction; the number is recorded, not celebrated or mourned.
5. **Do the King's own habits take over as fast as in 1972?** For selections the predecessor said, grouped by how many of his own two speeches the King said them in: said against expected by each version, the panel and the change-of-monarch reference (`results/monarch_change_words.csv`). On 7 December, of the 127 such selections the King had said in neither speech, v1 expected 19, v2 21 and the reference 17, and the panel 10; this shows who was right.
6. **Count markets and combinations:** which lines won, against the model's probability and the joint estimate.
7. **Did the newer panel do better?** (Added on 21 December 2026, before round 4 was run.) Rounds 3 and 4 had the same brief, year record and lists and differ only in the members' model generation. Log loss, Brier score and expected number said for both, and for their average, on the 594 listed and the 161 added selections. One speech cannot settle it; the number is recorded.

8. **Do words from the King's other speeches of 2026 come back?** (Added on 21 December 2026, from the method review; no bet rests on it.) For the listed selections said in 1 to 3 of the last ten New Year's speeches: how many are said among those that also occur in his other Danish speeches of 2026 (`in_kings_other_speeches`) and among those that do not, against what the baseline, v1, v2 and the panel expected. In 2024 and 2025 the New Year's speeches repeated phrases from his other speeches of the same year more than from other years. The idea came from years already seen, so 2026 is its first test.

The selections priced after the lists are scored in a segment of their own. Betting results cover listed and added selections, and every pick list in `predictions/2026/` is scored at the prices written in it. (Until 21 December the script left the added selections, the X13 view and the pick lists out.)

## What it must not be used for

Nothing in the model is retuned on this one speech. Changes for 2027 start again from experiments on development years, with 2020–2026 as years that have been seen.

## Rehearsal

`scripts/postmortem.py 2026 --rehearse <text> <folder>` runs the same code on any text and writes to a folder outside the results. It was run once on the 2025 text to check that the script works; those numbers mean nothing, because the forecasts were trained on that speech.
