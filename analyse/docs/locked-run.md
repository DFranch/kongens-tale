# The locked run (2020–2025): results

Run once, on 7 December 2026, from commit `ee9fa10`, exactly as fixed in [locked-run-protocol.md](locked-run-protocol.md). Full output: `data/forecasts/locked/` (`report.txt`, `predictions.csv`, `run.json`). Nothing in the model or the betting rule has been changed since.

> **Corrected on 21 December 2026** after an independent review ([review-2026-12-21.md](review-2026-12-21.md)); the results themselves are unchanged. (1) "Five of the six years" holds for the Brier score; in log loss it is four. (2) Letland is hindsight, not an edge: no collected 2025 list offered it, and it was in the test only because the 2026 lists do. Without it gate 2b passes at +1% on 19 bets. (3) The model is too sure between 0.80 and 0.88, not above.

## Verdict

**The gates pass, but the evidence for a betting profit is thin.** The final model predicts better than the baseline in five of the six years and avoids the bookmakers' worst prices. At realistic prices the betting rule roughly breaks even, where betting on everything loses more than half the money. It does not show a profit one could rely on.

| Gate | Result | Passed? |
|---|---|---|
| 1. Development years: skill over the baseline on rarely said words, interval above zero | Met before the run (run 8) | Yes |
| 2a. Locked years: log-loss skill over the baseline on rarely said words is positive | +4.7% (interval 1.1% to 7.5%) | Yes |
| 2b. Locked years: the betting rule makes a profit at realistic stand-in prices over the six years together | 20 bets, 12 won, +88% per unit staked. One long shot (Letland in 2025, at 18.3) is the whole profit; the other 19 bets return +1% | Yes, on one bet |
| 3. Calibration slope between 0.8 and 1.2 | 0.82 on all selections. On rarely said words alone it is 0.75, and 0.64 in 2025 | Yes, narrowly |
| 4. Year records contain nothing dated after their cutoff | Validator: 0 errors | Yes |

## Prediction scores

Stand-in vocabulary (the 594 selections of the 2026 lists applied to each year), six years, 3,564 observations.

| Segment | Observations (said) | Baseline B3, log loss | Final model E4, log loss | Skill, log loss (95% interval) | Skill, Brier (95% interval) |
|---|---|---|---|---|---|
| All | 3,564 (422) | 0.2498 | 0.2409 | +3.6% (0.6% to 5.9%) | +2.3% (−0.2% to 4.3%) |
| Base rate under 20% | 3,090 (170) | 0.1897 | 0.1808 | +4.7% (1.1% to 7.5%) | +2.7% (0.0% to 4.5%) |
| Never said before | 2,058 (36) | 0.0933 | 0.0879 | +5.8% (3.8% to 7.8%) | +0.9% (0.4% to 1.3%) |

By year (all selections):

| Year | Monarch | Skill of E4 over B3, log loss | Skill, Brier |
|---|---|---|---|
| 2020 | Margrethe II | −0.1% | +0.3% |
| 2021 | Margrethe II | +3.2% | +0.7% |
| 2022 | Margrethe II | +6.2% | +4.7% |
| 2023 | Margrethe II | +5.9% | +5.0% |
| 2024 | Frederik X | +6.5% | +4.3% |
| 2025 | Frederik X | −1.7% | −2.4% |

The King's-own-speeches features, which could not be tested before, did not help: E4 and the model without them (E1T) score the same (log loss 0.2409 against 0.2406).

Calibration of the final model, all six years:

| Model says | Selections | Mean prediction | Actually said |
|---|---|---|---|
| under 2% | 1,851 | 0.6% | 1.6% |
| 2–5% | 432 | 3.2% | 4.6% |
| 5–10% | 344 | 7.3% | 7.6% |
| 10–20% | 293 | 13.7% | 17.1% |
| 20–40% | 278 | 29.2% | 28.4% |
| 40–60% | 185 | 49.4% | 47.6% |
| 60–80% | 119 | 69.7% | 67.2% |
| over 80% | 62 | 89.3% | 80.6% |

The middle is well calibrated. The model is too sure of its favourites (89% predicted, 81% said), and it gives never-said words too little: they were said 1.7% of the time in these years, about twice the rate of 1990–2019.

## The betting rule

**Realistic stand-in prices** (every selection priced the way the 2026 lists price):

| Year | Bets | Won | Return per unit staked | Betting on everything |
|---|---|---|---|---|
| 2020 | 4 | 1 | −62% | −70% |
| 2021 | 1 | 1 | +102% | −67% |
| 2022 | 2 | 1 | −10% | −49% |
| 2023 | 3 | 2 | +42% | −46% |
| 2024 | 1 | 1 | +73% | −55% |
| 2025 | 9 | 6 | +191% | −50% |
| All | 20 | 12 | +88% | −56% |

Without the single long shot the return is +1% on 19 bets. Most bets are short-priced regulars ("Kronprinsen" in five of the six years).

**Real pre-speech prices** (817 priced selections; 2025 is the only year with full lists):

| Year | Priced selections | Bets | Won | Return per unit staked | Betting on everything |
|---|---|---|---|---|---|
| 2020 | 18 | 0 | | | −72% |
| 2021 | 28 | 2 | 2 | +213% | −6% |
| 2022 | 11 | 0 | | | −26% |
| 2023 | 60 | 0 | | | −59% |
| 2024 | 198 | 0 | | | −80% |
| 2025 | 502 | 16 | 5 | −2% | −67% |
| All | 817 | 18 | 7 | +22% | −67% |

A data error flatters this table. Six "how many times" bets from 2025 were filed as word bets in the collected list. One of them ("Danmark / Danmarks: over 7.5", odds 1.90) was bet and counted as won because the word Danmark was said; as a count bet it lost (the count was 5). Corrected: 17 bets, 6 won, +18% overall; 2025 alone 15 bets, 4 won, −8%. The file is left as it was so that the run can be recomputed exactly.

On the real lists the model's Brier score is 0.083 against 0.119 for the prices read as probabilities (prices include the margin, so this mostly measures the margin). Never-said words on real lists: 460 priced, 12 said (2.6%), median odds 15; betting on all of them loses 86%.

## What this means for 2026

1. **The lists are mostly unbettable.** Blind betting lost 56–67%. The margin on words that have never been said is so large that being right about which of them are likelier is not enough.
2. **The model's use is selection, not prediction of surprises.** It finds the few selections that are priced about fairly. Expect a handful of bets, mostly on words the King has used before, and a result near break-even with wide swings.
3. **Trust the model less at the top.** Favourites it puts near 90% come in near 80%. Short-priced bets need a larger cushion than the rule gives them.
4. **The 2025 result is a warning.** In the most recent year, and the only one with full real lists, the model was slightly worse than the baseline and the rule lost 8% after correction.
5. **One real advantage is information the bookmaker does not price**: "Letland" in 2025 had never been said, appeared in that year's dated sources, and was said. The model gave it 8%, ten times the usual rate for such a word. One case is an anecdote, not a result.

Under the plan's rule (section 9.6) the gates pass, so a bet list will be prepared; the size of the stakes should reflect that the measured edge is close to zero. The recommendation that follows from these numbers is small stakes on few selections.

## What may and may not change now

- The model and the betting rule stay as tested. Changing either because of these six years would make the test worthless.
- Still open by the plan: the 2026 forecast is fitted on all years including these six; the panel is combined with the model at a weight fixed in advance; the forecast is refreshed when the year record is updated.
- Known defects, left in place for this run and to be fixed in data collected from now on: count bets filed as word bets in the 2025 list; the same word offered in two spellings by two bookmakers is bet twice.
