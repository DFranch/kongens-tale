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
| E1N | E1U plus dated Danish news signals: whether the selection occurs on Danish Wikipedia's page for the year as it stood on 20 December (from 2004), and in the titles of what the royal house published that year up to 20 December (from 2011) |
| E1T | E1N plus the kind of word (value, event, name, personal, ritual, everyday, joke), with a separate first-time rate for each kind |
| E4 | E1T plus the present King's own voice: whether the selection occurs in his other Danish speeches of the same year (up to 20 December), in his earlier speeches, and in his own earlier New Year's speeches. Active from 2024 only |
| E1 | B3 plus: the rate in the last ten speeches, a recency-weighted rate, years since last said, how many times it is said when it is said, the share of its uses that fall in ritual parts of the speech, and a never-said flag |

B3, E1, E1U, E1N and E1T are regularised logistic models pooled over all selections and refitted for every test year.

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

## Run 3 (7 December 2026): dated Danish news signals (a first version of B2)

Same vocabulary. The news signals only exist from 2004 (Wikipedia) and 2011 (royal house), so the fair comparison is on test years 2008–2019 (7,128 observations, 9.8% said).

| Segment (test years 2008–2019) | Model | Brier | Skill over B3 | 95% interval | Skill over E1 | 95% interval |
|---|---|---|---|---|---|---|
| All | E1 | 0.0595 | 0.023 | 0.011 to 0.036 | | |
| All | E1U | 0.0591 | 0.031 | 0.017 to 0.045 | 0.008 | 0.001 to 0.016 |
| All | E1N | 0.0588 | 0.036 | 0.013 to 0.055 | 0.012 | −0.003 to 0.026 |
| Base rate under 20% (6,348 obs., 4.9% said) | E1 | 0.0391 | 0.038 | 0.031 to 0.046 | | |
| Base rate under 20% | E1U | 0.0387 | 0.048 | 0.035 to 0.062 | 0.010 | 0.000 to 0.021 |
| Base rate under 20% | E1N | 0.0381 | 0.062 | 0.042 to 0.080 | 0.025 | 0.007 to 0.038 |
| Never said before (4,580 obs., 0.9% said) | E1N | 0.0084 | 0.003 | −0.002 to 0.005 | 0.003 | −0.002 to 0.005 |

Over all test years 1990–2019 E1N is no better than E1 (skill over E1 −0.007, interval −0.027 to 0.007): before 2008 there is too little news data to learn from, and the extra features only add noise.

What this shows:

- In the years where they exist, the government texts and the dated news signals together improve the rarely said words by about 2.5% over word history alone, and the interval excludes zero. That is the segment that matters for betting.
- For words never said before, the gain is still too small to tell from zero.
- Each step so far is worth one to three percent. Nothing yet suggests a large edge from word-level signals.

## Run 4 (7 December 2026): against real prices, 2016–2019

The only real past prices we have for development years are the fragments in `data/markets/history/`: 88 priced "will it be said" selections for the 2016–2019 speeches that could be matched, taken from press releases and news articles. This sample is small and not random: journalists print favourites and funny long shots. Read it as a sanity check, not as evidence of profit.

| | Brier score on the 88 selections |
|---|---|
| Bookmaker price (1 / odds, margin left in) | 0.098 |
| B3 | 0.088 |
| E1N | 0.085 |

| Odds | Selections | Price implies | Actually said | E1N says |
|---|---|---|---|---|
| under 1.5 | 17 | 82% | 71% | 60% |
| 1.5 to 3 | 13 | 49% | 62% | 50% |
| 3 to 10 | 20 | 21% | 15% | 20% |
| 10 to 50 | 13 | 6% | 0% | 5% |
| 50 and up | 25 | 1% | 0% | 1.5% |

A flat bet on every one of the 88 would have lost 53%.

Split by whether the word had been said in an earlier speech:

| Group | Selections | Said | Flat-bet return |
|---|---|---|---|
| Said before, all | 43 | 23 | −4% |
| Said before, E1N sees value (probability × odds above 1) | 22 | 11 | +11% |
| Said before, E1N sees clearly negative value | 14 | 6 | −31% |
| Never said before (median odds 100) | 45 | 0 | −100% |

What this shows:

- The direction is right: where the model saw value the bets did better than where it did not. With 22 bets this proves nothing yet.
- **Novelty long shots are a trap.** None of the 45 never-said words came in, at odds of typically 100 to 500. The word model gives every never-said word the same floor of about 1%, which makes odds of 500 look like value when the true chance is close to zero. Two rules follow, fixed now before any locked year is run:
  1. The floor for never-said words must depend on the kind of word (joke, celebrity and brand names near zero).
  2. No bet is placed on a word whose probability comes only from that floor.
- Favourites were overpriced in this sample (82% implied, 71% said), in line with the published finding that "yes" is usually overpriced in mention markets.

## Run 5 (7 December 2026): kind of word

Each selection was tagged by kind by two independent taggers (`data/processed/word_tags.csv`). How often a never-said word of each kind was said for the first time, test years 1990–2019:

| Kind | Observations | Said for the first time | Rate | E1T's average probability |
|---|---|---|---|---|
| Ritual | 273 | 7 | 2.6% | 1.7% |
| Value | 859 | 16 | 1.9% | 2.3% |
| Everyday | 860 | 16 | 1.9% | 1.9% |
| Personal | 509 | 5 | 1.0% | 1.0% |
| Event | 3,980 | 30 | 0.8% | 0.5% |
| Name | 4,205 | 18 | 0.4% | 0.4% |
| Joke and novelty | 1,380 | 0 | 0.0% | 0.1% |

| Segment | Skill of E1T over B3 | 95% interval | Skill of E1T over E1N | 95% interval |
|---|---|---|---|---|
| Test years 2008–2019, all | 0.040 | 0.014 to 0.062 | 0.004 | −0.004 to 0.012 |
| Test years 2008–2019, base rate under 20% | 0.070 | 0.049 to 0.086 | 0.008 | −0.001 to 0.015 |
| Test years 2008–2019, never said before | 0.004 | −0.007 to 0.011 | 0.002 | −0.008 to 0.008 |

What this shows:

- The kind of word sets the floor: a never-said value word or everyday word is about five times more likely to turn up than a never-said name, and joke entries never did. E1T reproduces these rates, which fixes the trap found in run 4.
- The score gain over E1N is small and not yet distinguishable from zero. E1T is kept because it removes a known error, not because of its score.
- The rates for events and names are understated here: the stand-in vocabulary puts 2026 names and events into years when they could not have been said.

## Run 6 (7 December 2026): the theme route, first version (H5, H7)

Each selection was tagged with the themes and topics it belongs to. E3 adds, for the word's themes and topics: how much of the last five speeches carried them, how much of last year's speech did, and whether the government's opening speech of the same year leans unusually hard on the theme's characteristic words. Those words (40 per theme) are learned from the labelled paragraphs of earlier speeches (`src/kongens_tale/themes.py`).

| Segment | Skill of E3 over E1T | 95% interval |
|---|---|---|
| All, 1990–2019 | −0.003 | −0.008 to 0.001 |
| Base rate under 20%, 2008–2019 | −0.003 | −0.009 to 0.002 |
| Never said before, 2008–2019 | −0.001 | −0.002 to −0.001 |

At the level of themes themselves (15 themes × 30 years = 450 observations of "share of the speech carrying the theme"):

| Predictor | Correlation with the theme's share |
|---|---|
| Average share in the last five speeches | 0.43 |
| Share last year | 0.31 |
| Opening speech leaning on the theme's words (vs. the theme's five-year average) | 0.06 |
| Last year above its average (does a deviation carry over?) | 0.08 |

What this shows:

- E3 in this form does not help and is **dropped from the ladder**.
- A theme's weight in the speech is partly habit (0.43), but year-to-year swings are not explained by the government's opening speech, at least not as measured by word clusters. There is also no sign that a theme prominent last year is avoided the next year.
- This does not show that the "vibe" cannot be read, only that word-cluster counts in the opening speech do not read it. The remaining tests of the idea are the kind of year (from the year dossiers, 2011 onward) and the language-model panel, which can only be judged on the 2026 speech itself.

## Note (7 December 2026): E4 is fixed before it can be tested

The King's-own-voice features are zero for every year before 2024, so E4 gives exactly the same predictions as E1T on the development years (checked: largest difference 3e-15). Its extra weights can only be learned from 2024 and 2025. It is written down now so that the locked run tests a model fixed in advance, not one adjusted after seeing those years.

## Run 7 (7 December 2026): "how many times" markets

Danske Spil also offers over/under bets on how many times a word is said (Danmark, Grønland, Færøerne, tak, familie, nytårshilsen). Unlike the word markets these have two sides, and the bookmaker's margin is about 8% instead of the 50–80% built into the yes-only lists. That makes them worth a model even though counts are noisy.

Test: 15 frequently said selections, test years 1990–2019 (450 observations). Each model gives a distribution for the count from earlier speeches only; it is scored on whether the count lands over the median of the last ten years.

| Model | Log likelihood of the actual count | Brier score, over/under the median line |
|---|---|---|
| Always the base rate (41% over) | | 0.242 |
| Counts of the last ten speeches, as they are | −2.00 | 0.229 |
| Poisson, mean of the last ten | −1.57 | 0.231 |
| Poisson, recency-weighted rate per word × expected speech length | −1.57 | 0.229 |
| Negative binomial, same mean, more spread | −1.57 to −1.61 | 0.229 |

What this shows:

- Counts are close to a coin flip around their own recent median: the best models improve on the base rate by about 5%. No model is clearly better than another.
- The models are overconfident at the extremes: when they say 80% or more "over", it happens about half the time.
- An 8% margin is larger than this skill. A count bet is only worth it where the bookmaker's line sits visibly away from the King's own recent counts, and even then probabilities should be pulled toward 50%.
- The count model kept for the forecast is the recency-weighted Poisson rate with the spread of a negative binomial (size 6), with the present King's own speeches weighted three times as heavily as Margrethe II's. That weighting is a judgement made in advance, not a tested result.

## Run 8 (7 December 2026): log loss, word families, the topic route, and the final ladder

Four things changed before this run:

1. **Log loss is reported next to the Brier score.** For words that are almost never said, the Brier score barely moves whether a model says 0.5% or 3%; log loss does. Both are now reported, and skill is given for both.
2. **Year numbers are read relative to the speech.** The 2026 lists offer "2026" and "2027". Applied to an earlier speech these now mean "this year" and "next year" (speeches up to 2019 name the current year in 35 of 47 cases). Before, they counted as never-said words. Observations said rise from 1,370 to 1,413; scores of earlier runs shift in the third decimal.
3. **Word families (E1F).** Two features: whether a word with the same stem was in the last ten speeches, and whether one is in this year's government texts. Never-said words whose family has been heard are said about 4–6% of the time, against 0.6% otherwise.
4. **The topic route (E2)** with all year records 2011–2019: whether one of the year's event terms matches the selection, and how much of the year's events fall under the selection's topics.

Skill of each rung over the one before it, in log loss (positive is better; 95% interval from resampling whole years):

| Rung | What it adds | All, 1990–2019 | Base rate under 20% | Never said before | Base rate under 20%, 2008–2019 |
|---|---|---|---|---|---|
| E1 over B3 | recency, gaps, counts, ritual share | 0.015 (0.008 to 0.022) | 0.021 (0.011 to 0.028) | −0.001 (−0.002 to 0.001) | 0.038 (0.030 to 0.046) |
| E1U over E1 | government texts | 0.004 (−0.002 to 0.010) | 0.009 (0.002 to 0.017) | 0.014 (0.003 to 0.025) | 0.015 (0.003 to 0.028) |
| E1N over E1U | dated news signals | −0.004 (−0.022 to 0.008) | 0.002 (−0.017 to 0.013) | 0.005 (−0.004 to 0.014) | 0.017 (0.005 to 0.027) |
| E1T over E1N | kind of word | 0.008 (0.001 to 0.015) | 0.015 (0.006 to 0.024) | 0.048 (0.019 to 0.074) | 0.012 (−0.005 to 0.027) |
| E1F over E1T | word families | 0.002 (0.000 to 0.004) | 0.003 (0.000 to 0.005) | 0.002 (0.000 to 0.004) | 0.005 (0.002 to 0.009) |
| E3 over E1T | themes (run 6) | −0.002 (−0.007 to 0.002) | 0.000 (−0.005 to 0.005) | 0.000 (−0.007 to 0.007) | −0.004 (−0.010 to 0.002) |

The topic route, on the nine test years that have a year record (2011–2019):

| Segment | Skill of E2 over E1T, log loss | 95% interval |
|---|---|---|
| All | −0.006 | −0.022 to 0.008 |
| Base rate under 20% | −0.010 | −0.023 to 0.004 |
| Never said before | −0.002 | −0.025 to 0.017 |

The final model (E1T plus word families; identical to E4 on these years) against the baseline blend B3:

| Segment | Brier skill | Log-loss skill | Calibration slope |
|---|---|---|---|
| All, 1990–2019 | 0.014 (−0.006 to 0.031) | 0.024 (−0.001 to 0.044) | 0.93 |
| Base rate under 20%, 1990–2019 | 0.039 (0.018 to 0.056) | 0.048 (0.020 to 0.070) | 1.00 |
| Never said before, 1990–2019 | 0.007 (0.001 to 0.012) | 0.068 (0.032 to 0.100) | 0.99 |
| All, 2008–2019 | 0.041 (0.017 to 0.063) | 0.052 (0.028 to 0.078) | 0.89 |
| Base rate under 20%, 2008–2019 | 0.076 (0.054 to 0.092) | 0.085 (0.060 to 0.109) | 0.99 |
| Never said before, 2008–2019 | 0.005 (−0.007 to 0.012) | 0.059 (−0.012 to 0.107) | 0.89 |

What this shows:

- Seen through log loss, the gains sit where the plan hoped: words that are rarely or never said. The kind of word and the government texts carry most of it for never-said words; the news signals help rarely said words in the years that have them.
- Word families add a small, consistent gain and are **kept**.
- **The topic route (E2) is dropped.** With nine years of event records the event features do not improve on E1T in any segment. The raw lift is real (never-said words matching an event term: 3.3% against 0.5%), but the dated news signals and government texts already carry it, and nine years is little to learn the rest from.
- The theme route (E3) stays dropped.
- **The ladder is frozen here.** Final model: E4 = history + government texts + news signals + kind of word + word families + the King's own speeches. The event records are still used, as reading material for the language-model panel (E5) and as one of the "direct signals" in the betting rule, not as model features.
- What the frozen ladder says about the original idea: the year's mood, as far as these measurements go, reaches the speech through specific words that are already in the air (in government texts, royal news, the year's Wikipedia page), not through a measurable shift in themes. Which unexpected words appear is only weakly predictable: the final model lifts log loss on never-said words by about 7%, from a hit rate under 1%.

## The locked run (7 December 2026)

Made once, after the reproducibility work was merged. Results and what they mean: [locked-run.md](locked-run.md). In short: the final model beats the baseline by 3.6% in log loss overall and 4.7% on rarely said words, in five of six years by Brier score and four of six by log loss; the betting rule about breaks even at realistic prices while betting on everything loses 56–67%.

