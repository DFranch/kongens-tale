# Post-mortem of the 2026 speech

King Frederik X gave his third New Year's speech on 31 December 2026 at 18:00. The text published on kongehuset.dk was read at 18:16 and scored on 1 January 2027 with `scripts/postmortem.py 2026`, which was written before the speech, by the plan in [postmortem-plan.md](postmortem-plan.md). Every number below is in `data/forecasts/2026/postmortem/` unless another file is named. No forecast, model or pick file was changed.

**This is one speech.** Words in one speech are not independent, and several selections are spellings of the same word. Nothing here is a reason to retune a model (see the last section).

## In short

- **55 of the 594 listed selections were said.** The forecast expected 66.8.
- **The forecast beat the baseline by 9.8% in log loss** (0.2006 against 0.2225). v1 alone beat it by 3.0%, about as in the locked run (3.6%). The rest came from the panel.
- **The panel passed its first honest test.** On its own it had the lowest log loss of the three single sources (0.1971; v2 0.2095, v1 0.2159).
- **The forecast was too sure in the middle.** Selections given 40–80% were said 18 times in 46, where it expected 26.
- **The registered lists made a profit in units.** It is a handful of bets, so it shows neither an edge nor the lack of one.

## Scores

Listed selections, lower is better. "Market" is 1 / best odds with the bookmaker's margin left in, so its level is too high by construction.

| Source | Expected said | Brier score | Log loss | Log loss against the baseline |
|---|---|---|---|---|
| Baseline (B3) | 58.7 | 0.0672 | 0.2225 | |
| v1 | 65.4 | 0.0640 | 0.2159 | −3.0% |
| v2 | 68.7 | 0.0634 | 0.2095 | −5.8% |
| Panel | 75.1 | 0.0618 | 0.1971 | −11.4% |
| **v1 + panel (the forecast)** | 66.8 | 0.0612 | 0.2006 | −9.8% |
| v2 + panel | 69.4 | 0.0606 | 0.1970 | −11.5% |
| Market (592 priced) | 117.6 | 0.0787 | 0.2681 | |

**Do not read the gap to the market as "the forecast knows more than the bookmakers".** Most of it is the margin. Ranked instead of scored, the two are level: of the 55 selections each put highest, 28 were said in both cases (23 for the baseline).

| The forecast said | Selections | Its average | Said |
|---|---|---|---|
| under 2% | 307 | 0.6% | 0.7% (2) |
| 2–5% | 90 | 3.4% | 2.2% (2) |
| 5–10% | 56 | 7.5% | 5.4% (3) |
| 10–20% | 37 | 14.7% | 21.6% (8) |
| 20–40% | 44 | 30.1% | 25.0% (11) |
| 40–60% | 27 | 48.9% | 33.3% (9) |
| 60–80% | 19 | 69.0% | 47.4% (9) |
| over 80% | 14 | 90.6% | 78.6% (11) |

## The questions fixed in advance

1. **Is version 2 better than version 1 without hindsight?** A little: 3.0% lower log loss on all selections and 3.6% on the rarely said ones. The plan called a difference under about 2% meaningless, so this counts in v2's favour, weakly.
2. **How far off is the level of never-said words?** Not far this time: 2 of 319 were said (Harald and Kong Harald, one event). v1 expected 1.9, v2 2.2 and the panel 5.0. The real lists of 2020–2025 had suggested 6 to 9. Two more never-said words came true among the later additions: Solformørkelse and Begravelse/Statsbegravelse.
3. **Does the panel earn its weight?** Yes, on this speech. Alone it beat v1 by 8.7% and v2 by 5.9%. Mixing it in improved v1 by 7.1% and v2 by 6.0%. The panel alone was also slightly better than the forecast with one third panel. Whether it should weigh more in 2027 is a decision to make before that speech, not a result of this one.
4. **What did the fixed betting rule do?** At the prices of 27 December, one unit per bet:

   | View | Bets | Won | Return per unit |
   |---|---|---|---|
   | Everything priced | 681 | 54 | −0.74 |
   | v1 | 30 | 11 | +0.35 |
   | v2 | 33 | 11 | +0.23 |
   | v1 + panel | 24 | 10 | +0.61 |
   | v2 + panel | 25 | 10 | +0.54 |
   | Change-of-monarch reference | 19 | 1 | −0.87 |
   | X13 view | 22 | 4 | −0.50 |

   At odds of 2.5 to 12, v1 placed 22 bets and won 9 (+0.68). It expected 10.0 wins, the blend with the market 7.5 and the odds 5.2. In the review's record of past years the same rule won 5 of 22 (−0.13), where v1 expected 10.1 and the blend 7.9. Together: 14 of 44, against 20.1 for v1 and 15.4 for the blend. So v1 alone is still too high at these odds, and the blend is about right. Most of the older prices are stand-ins, so the two records are not equally real.
5. **Do the King's own habits take over as fast as in 1972?** Of the 127 selections Margrethe II had said and he had not, 14 were said. The panel expected 13.6, the reference from 1972 17.4, v1 19.5 and v2 21.7. In this speech her words faded faster than the models expected. Of the 30 he had said in both speeches, 19 came back; the panel expected 25.3, the reference 19.8, v2 20.3 and v1 20.9. The reference got these groups nearly right and was still the worst guide to bets.
6. **Count markets and combinations.** Count lines won: under 0.5 Nytårshilsen, over 3.5 Grønland/-s, over 2.5 Familie/-r, over 1.5 Færøerne, under 5.5 and 6.5 Danmark/-s, under 4.5 Tak/-ke, under 4.5 and 5.5 Mary, under 2.5 Europa, over 2.5 Verden, under 1.5 Kronprinsen. None of the 13 combinations won; the likeliest had been given 26%.
7. **Did the newer panel do better?** Slightly: round 4 against round 3 was 0.1971 against 0.2006 on the listed selections and 0.1590 against 0.1729 on the added ones. Their average was no better than round 4 alone. Round 1 of 7 December was the best of all on the listed selections (0.1939), so the differences between rounds are mostly noise.
8. **Do words from the King's other speeches of 2026 come back?** Yes, and more than any source expected. Of the selections said in one to three of the last ten speeches, 12 of 38 were said when the word was in his other speeches of the year, against 9 of 112 when it was not. The baseline had expected 6.1 and 11.0. This was the idea's first test on a year not seen before.

## The registered lists

Return per unit at the prices written in each file (`predictions/2026/`):

| List | Bets | Won | Return per unit |
|---|---|---|---|
| 15 December | 6 | 4 | +0.83 |
| 27 December, as the rule picked | 6 | 3 | +0.58 |
| 27 December, without the selection taken out by hand | 5 | 3 | +0.90 |

The selection taken out by hand was not said, so the judgement saved one unit. That is one case, not evidence that judgement beats the rule.

## What it got wrong

- **Three of the fourteen surest were not said:** Børn (94%), Unge (92%) and Stolt/-e (88%). Every source had them high. The speech was about time, people and machines, the Earth and care work, not about the young.
- **Said, though given little:** Solformørkelse (0.7%), Kong Harald (1.8%), Kreativitet (2.5%), Kunstig intelligens (5.9%), USA (8.0%) and Australien (8.6%). All but Kreativitet were events or subjects of 2026 that the year record held. The panel had read it and gave Kong Harald 18%, Kunstig intelligens 25% and Australien 27%. v1's news signals barely moved them.
- **The panel against v1 on Vietnam:** 3% against 67%. It was not said, so the panel was right that a state visit to Denmark is not a New Year's subject.

## Limits

- The text has been compared with itself on two readings, not with a second source. dansketaler.dk could not be reached. Nobody has compared it with the broadcast; the bookmakers settle on the published text.
- Prices are those of 27 December. The lists of 30 December (`data/markets/snapshots/prices_2026-12-30_*.md`) were not part of any registered forecast and are not scored.

## What happens next

The plan stands: nothing is retuned on this speech. Ideas for 2027 start from experiments on development years, with 2020–2026 counted as seen. Three are worth writing down now: a path from dated events of the year into v1, a faster decay of the predecessor's words, and the weight of the panel.
