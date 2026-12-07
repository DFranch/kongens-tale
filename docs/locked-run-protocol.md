# Protocol for the locked run (2020–2025)

**Status: draft.** This becomes final when the last development-year test (the topic route, E2) is logged in `docs/backtest.md`. The locked run happens once, after that, and its results are reported whatever they show.

Written before any model has been scored on a locked year. The speeches of 2020–2025 have been collected, labelled and counted like every other speech, and their themes were glanced at when the label tables were first built; no prediction has been compared with them.

## What is run

Walk-forward, exactly as on the development years: for each test year 2020–2025 the models are fitted on all earlier years and predict that year.

| Item | Fixed choice |
|---|---|
| Models scored | B0, B1, B3, E1, E1T, E4, and E2 if it survives its development test |
| **Final model** | E4, with the event features of E2 added if E2 survives |
| Regularisation | L2 = 10, the value used in every development run (never tuned) |
| Vocabulary | The 594 distinct selections on the 2026 lists (the stand-in), for all six years |
| Real lists | Also scored separately where real pre-speech prices exist: 2025 (five bookmakers), 2023 and 2024 (partial), and the 2020–2022 fragments |
| Code | The commit that makes this protocol final |

## What is reported

1. Brier score, log loss and calibration slope for every model: all selections, base rate under 20%, and never said before.
2. Skill of the final model over B3, with a bootstrap interval over the six years.
3. The same per year, with the two Frederik years (2024, 2025) shown separately.
4. The market tests below.

## Market tests

**Stand-in market (all six years).** A synthetic bookmaker prices every selection at odds = 1 / (1.10 × B3's probability), capped at 500. This is a proxy for a sensible odds compiler with a 10% margin.

**Real prices (where they exist).** The latest price published before the speech, per bookmaker and selection.

**Betting rule, the same for both:**

- Blend: the probability used for betting is halfway between the model and the market in log-odds, where the market's probability is 1 / odds with the margin left in.
- Bet "yes" at a flat stake of one unit when blended probability × odds is above 1.15.
- Never bet on a selection that has not been said before unless it has a direct signal that year (it occurs in a government text, on the Wikipedia year page, in royal news titles, in the King's other speeches, or among the year's event terms).
- Never bet at odds above 50.
- One bet per selection per year; where several bookmakers price it, the best price is taken.

Reported: number of bets, hits, and return per unit staked, per year and in total.

## Gates (PLAN.md section 9.6)

1. Development: skill over B3 on the base-rate-under-20% segment is positive with an interval excluding zero. **Already met** on test years 2008–2019 (runs 3 and 5).
2. Locked: skill of the final model over B3 is positive on the base-rate-under-20% segment, and the stand-in market test is positive in at least 4 of the 6 years.
3. Calibration slope of the final model between 0.8 and 1.2 on the locked years.
4. The dossier checks find no cutoff violations (the validator reports none).

If the gates fail, the output is "no demonstrated edge": the 2026 forecast is still published for the record, and the recommendation is to bet nothing or token amounts.

## What the locked run cannot show

- Six years, two of them with the present King, are few. A pass is weak evidence and a fail is weak evidence.
- The stand-in vocabulary places 2026 words in earlier years, which makes names and events look rarer than a real list would.
- The year dossiers for 2020–2023 were built in 2026 by a language model that knows what happened next. Dates and sources are checked, but which events were picked and how they were rated may lean on hindsight; the 2023 dossier says so explicitly.
- The language-model panel (E5) is not part of this run. It can only be judged on the 2026 speech.
