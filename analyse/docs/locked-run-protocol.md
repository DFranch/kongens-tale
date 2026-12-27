# Protocol for the locked run (2020–2025)

**Status: final (7 December 2026).** The last development-year test is logged as run 8 in `docs/backtest.md` and the ladder is frozen. The locked run happens once, with `scripts/run_locked.py`, and its results are reported whatever they show.

Written before any model has been scored on a locked year. The speeches of 2020–2025 have been collected, labelled and counted like every other speech, and their themes were glanced at when the label tables were first built; no prediction has been compared with them.

## What is run

Walk-forward, exactly as on the development years: for each test year 2020–2025 the models are fitted on all earlier years and predict that year.

| Item | Fixed choice |
|---|---|
| Models scored | B0, B1, B3, E1, E1T, E4 |
| **Final model** | E4: history, government texts, news signals, kind of word, word families, the King's own speeches. The topic route (E2) and the theme route (E3) were dropped on development years and are not run |
| Regularisation | L2 = 10, the value used in every development run (never tuned) |
| Vocabulary | The 594 distinct selections on the 2026 lists (the stand-in), for all six years. "2026" and "2027" are read as "this year" and "next year" |
| Real lists | Also scored separately where real pre-speech prices exist: 2025 (seven bookmakers, 511 selections), 2024 (198), 2023 (60), and the 2020–2022 fragments. For each of these years the models are refitted on that year's real list added to the stand-in vocabulary, and scored on the real list only. Selections not on the 2026 lists were given a kind of word by one tagger instead of two (`data/processed/word_tags/past.json`) |
| Code | The commit that makes this protocol final |

## What is reported

1. Brier score, log loss and calibration slope for every model: all selections, base rate under 20%, and never said before.
2. Skill of the final model over B3 in Brier score and in log loss, with a bootstrap interval over the six years.
3. The same per year, with the two Frederik years (2024, 2025) shown separately.
4. The market tests below.

## Market tests

**Realistic stand-in market (all six years; this is the one the gate uses).** A synthetic bookmaker prices every selection the way the 2026 lists are priced. The curve is fitted on the 821 prices collected for 2026 (`scripts/fit_price_curve.py`): in log-odds, implied probability = 0.54 + 0.61 × B3's log-odds − 0.43 if the word has never been said. That gives almost no margin on favourites and a very large one on long shots: a never-said word that B3 puts at 0.8% is priced at about 18, not 120. Real prices also scatter widely around this curve; the stand-in has no scatter, so it knows nothing B3 does not know. A real bookmaker does, which makes this test easier than reality.

**Generous stand-in market (reported, not used by the gate).** Odds = 1 / (1.10 × B3's probability), capped at 500: the 10% margin first written into this protocol. The dry run showed it is far too kind: betting on every selection at these prices already returns a profit on development years, because B3 underrates never-said words.

**Real prices (where they exist).** The latest price published before the speech, per bookmaker and selection.

**Betting rule, the same for both:**

- Blend: the probability used for betting is halfway between the model and the market in log-odds, where the market's probability is 1 / odds with the margin left in.
- Bet "yes" at a flat stake of one unit when blended probability × odds is above 1.15.
- Never bet on a selection that has not been said before unless it has a direct signal that year (it occurs in a government text, on the Wikipedia year page, in royal news titles, in the King's other speeches, or among the year's event terms).
- Never bet at odds above 50.
- One bet per selection per year; where several bookmakers price it, the best price is taken.

Reported: number of bets, hits, and return per unit staked, per year and in total.

## Gates (PLAN.md section 9.6)

1. Development: skill over B3 on the base-rate-under-20% segment is positive with an interval excluding zero. **Met** on test years 1990–2019 and 2008–2019, in Brier score and in log loss (run 8).
2. Locked: log-loss skill of the final model over B3 is positive on the base-rate-under-20% segment, and the realistic stand-in market test returns a profit over the six years taken together. (The rule places only a handful of bets a year at realistic prices, so a per-year count would mostly measure luck.)
3. Calibration slope of the final model between 0.8 and 1.2 on the locked years.
4. The dossier checks find no cutoff violations (the validator reports none).

If the gates fail, the output is "no demonstrated edge": the 2026 forecast is still published for the record, and the recommendation is to bet nothing or token amounts.

## Dry run

The script was run once in dry-run mode on development years 2014–2019 (`scripts/run_locked.py --dry-run`, output in `data/forecasts/dry-run/`) before this protocol was made final. Three things were changed because of it, all before any locked year was scored:

- the realistic stand-in market was added and the gate moved to it, because the 10% market pays out even for blind betting;
- the gate's "profit in at least 4 of 6 years" became "profit over the six years together", because the rule places 0 to 7 bets a year at realistic prices;
- for real lists the models are fitted on the real list plus the stand-in vocabulary; fitted on 15 to 30 real selections alone they were worse than the baseline.

Dry-run result for reference: at realistic stand-in prices 22 bets, 15 won, return +33% per unit staked, against −60% for betting on everything. At the real 2016–2019 fragment prices: 6 bets, 2 won, +33%, against −53% for betting on everything. Both rest on very few bets.

*Note of 26 December 2026:* the 2019 prices in that second figure are opening odds, not the latest price before the speech. At the right prices it is 4 bets, 1 won, −38% (`docs/review-2026-12-21.md`). The locked run used no 2019 prices. The stored dry run is left as it was so that it can be recomputed.

## What the locked run cannot show

- Six years, two of them with the present King, are few. A pass is weak evidence and a fail is weak evidence.
- The stand-in vocabulary places 2026 words in earlier years, which makes names and events look rarer than a real list would.
- The year dossiers for 2020–2023 were built in 2026 by a language model that knows what happened next. Dates and sources are checked, but which events were picked and how they were rated may lean on hindsight; the 2023 dossier says so explicitly.
- The language-model panel (E5) is not part of this run. It can only be judged on the 2026 speech.
