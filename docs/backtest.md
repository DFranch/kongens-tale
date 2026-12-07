# Backtest log

Results of the walk-forward backtest (PLAN.md sections 8 and 9), newest last. Only development years (test years 1990–2019) appear here until the ladder is frozen. The locked years 2020–2025 have not been run.

Run it with `PYTHONPATH=src python scripts/run_backtest.py`.

## How a test year is predicted

For test year Y, the model sees the speeches before Y and nothing later. One observation is a (year, selection) pair, and the label comes from the settlement matcher.

| Model | What it uses |
|---|---|
| B0 | How often the selection was said in earlier speeches (smoothed) |
| B1 | Whether it was said last year, or in the last three years |
| B3 | A blend of B0 and B1, standing in for a sensible odds compiler. News volume (B2) is not in it yet |
| E1U | E1 plus the government's own texts from the same year: whether the selection is in the Prime Minister's opening speech to the Folketing (October) and in the Prime Minister's New Year speech of 1 January, and how habitual it is in those texts |
| E1 | B3 plus: the rate in the last ten speeches, a recency-weighted rate, years since last said, how many times it is said when it is said, the share of its uses that fall in ritual parts of the speech, and a never-said flag |

B3, E1 and E1U are regularised logistic models pooled over all selections and refitted for every test year.

## Vocabulary: a stand-in

The test vocabulary is the 594 distinct selections on the 2026 bookmaker lists, applied to every test year. Real lists for past years are not in yet. This is a stand-in with a known bias: bookmakers list words partly because they were said in recent speeches, so a 2026 list applied to 2005 contains more first-time words than a real 2005 list would. Scores on real lists will replace these.

## Run 1 (7 December 2026): baselines and E1, test years 1990–2019

17,820 observations, 7.7% said. Skill is the improvement in Brier score over B3; the interval is a bootstrap over whole years.

| Segment | Model | Brier | Log loss | Calibration slope | Skill over B3 | 95% interval |
|---|---|---|---|---|---|---|
| All | B0 | 0.0493 | 0.1703 | 1.04 | −0.023 | −0.035 to −0.012 |
| All | B1 | 0.0562 | 0.2046 | 0.99 | −0.168 | −0.199 to −0.139 |
| All | B3 | 0.0482 | 0.1669 | 0.98 | | |
| All | E1 | 0.0474 | 0.1644 | 0.99 | 0.016 | 0.008 to 0.024 |
| Base rate under 20% (16,065 obs., 3.5% said) | B3 | 0.0303 | 0.1185 | 1.12 | | |
| Base rate under 20% | E1 | 0.0296 | 0.1162 | 1.08 | 0.021 | 0.012 to 0.029 |
| Never said before (12,126 obs., 0.8% said) | B3 | 0.0075 | 0.0446 | 1.30 | | |
| Never said before | E1 | 0.0075 | 0.0447 | 0.75 | 0.000 | 0.000 to 0.000 |

What this shows:

- E1 beats the baseline blend by about 2%, and the interval excludes zero. The gain is small.
- Word history alone says nothing about a word that has never been said: every such word gets the same low probability. About three such words are said per year on this vocabulary. Any edge on them has to come from the topic and theme routes (E2, E3).
- Both models are well calibrated overall (slope close to 1).

## Run 2 (7 December 2026): do the government's texts preview the speech? (H5)

Same test years and vocabulary. E1U adds the exact-word features from the government's texts.

| Segment | Skill of E1U over B3 | 95% interval | Skill of E1U over E1 | 95% interval |
|---|---|---|---|---|
| All | 0.016 | 0.004 to 0.026 | 0.000 | −0.007 to 0.006 |
| Base rate under 20% | 0.026 | 0.013 to 0.037 | 0.005 | −0.002 to 0.011 |
| Never said before | 0.001 | 0.000 to 0.003 | 0.001 | 0.000 to 0.003 |

Raw hit rates behind this:

| Words | Not in the opening speech | In the opening speech | Not in the PM's New Year speech | In the PM's New Year speech |
|---|---|---|---|---|
| Never said before | 0.6% (74 of 11,577) | 3.3% (18 of 549) | 0.7% (79 of 11,938) | 6.9% (13 of 188) |
| Said before, base rate under 20% | 10.1% | 17.1% | 10.7% | 19.4% |

What this shows:

- A word the government used that year is 5 to 10 times more likely to appear for the first time in the royal speech, and about 1.7 times more likely if it is a rarely said word. The effect is real.
- It changes few predictions, so the overall score barely moves, and the gain over E1 is not yet distinguishable from zero. E1U stays on the ladder as a candidate, not as a confirmed rung.
- Even with the lift, a first-time word reaches only 3–7%. A bet on such a word needs odds above roughly 15 to 30 to be worth it.
- Most first-time words (74 of 92) were in neither government text. Exact-word matching misses them; the topic and theme routes are the next test.

