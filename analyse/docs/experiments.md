# Experiments after the locked run

The model ladder was frozen and tested once on 2020–2025 ([locked-run.md](locked-run.md)). This page is the log of what has been tried since: new features and settings that come out of what was learned, each run in a way that can be repeated exactly.

## Rules

1. **The frozen model stays.** The final model of the ladder (E4, here called **v1**) and its 2026 forecast in `data/forecasts/2026/` are not changed. A better model becomes a new numbered version with its own forecast next to v1.
2. **Development years only.** Every experiment is scored on 1990–2019, each year predicted from earlier years. The runner refuses test years from 2020. The locked years have been seen once; choosing between candidates on them would be tuning to them.
3. **Written down first.** An experiment is a file in `experiments/` holding the hypothesis, where the idea came from, and the rule that decides whether it is kept. The rule is written before the run.
4. **The same yardstick.** The candidate is compared with v1 on log loss (the measure that reacts to rarely said words), on all selections, on those with a base rate under 20%, and on never-said words. Intervals come from 2,000 resamples of whole years, seed 0.
5. **The clean test is the 2026 speech.** Ideas that came from the locked run cannot be confirmed on the locked years. A new version may be looked at once on 2020–2025, labelled as a look and not as a test.
6. **The betting rule does not change.** It was fixed in [locked-run-protocol.md](locked-run-protocol.md).

Run them: `PYTHONPATH=src python scripts/run_experiment.py` (all), or with ids (`X06 X07a`). Results go to `results/experiments/<id>.csv` with a run record. `scripts/reproduce.py` reruns all of them and compares.

## From learnings to experiments

| What was learned | Where | Experiment |
|---|---|---|
| Never-said words differ widely (a solemn word against a joke entry); the model only sees this year's and the last five years' government texts | Run 8 | X01, X02: has the word been used in earlier government texts or news signals at all |
| The kind of word was the largest gain for never-said words; the panel's reasons were often about register | Run 5, panel round 1 | X06: word properties rated by two taggers |
| The panel reasoned from the subject, not the exact word ("the subject is in his vocabulary") | Panel round 1, run 7 | X07: related words listed by two taggers |
| Calibration slope 0.82 in the locked years; favourites predicted at 89% came in at 81% | Locked run | X03: calibration step; X04: other penalties |
| Skill dropped in 2025, the second speech of a new monarch | Locked run | X05a: speeches from 1947; X05b: new-monarch features; X09: recent years weigh more; the change-of-monarch analysis below |
| Never-said words were said twice to three times as often as predicted (1.7% on the 2026 list, 2.6% on the real lists, against 0.7–0.8%) | Locked run | X08: closeness to the year the list was made |
| Combination bets ("A & B & C are all said") only had bounds | First forecast | The combination analysis below |

## Results

Log-loss skill of the candidate over v1, in percent, with 95% interval. Test years 1990–2019 unless stated.

| Id | Change | All selections | Base rate under 20% | Never said before | Kept? |
|---|---|---|---|---|---|
| X01 | Earlier use in government texts and news, for every word | −0.7 (−2.1 to 0.3) | −0.1 (−1.1 to 0.8) | +1.5 (0.2 to 2.6) | No |
| X02 | The same, for never-said words only | +0.4 (−0.0 to 0.8) | +0.4 (−0.2 to 1.2) | +1.9 (−0.4 to 4.4) | No (close) |
| X03 | Calibration step on the model's own earlier predictions | +0.2 (−0.2 to 0.6); slope 0.93 → 0.95 | +0.2 (−0.5 to 0.8) | −0.3 (−0.7 to 0.1) | Yes, as a step |
| X04 | Penalty 3 / 30 / 100 instead of 10 | −0.3 / +0.2 / +0.1 | −0.4 / +0.2 / +0.1 | −0.1 / +0.1 / −0.2 | No |
| X05a | Speeches from 1947 instead of 1972 | −0.6 (−1.4 to 0.2) | −0.5 (−1.5 to 0.5) | +0.6 (−0.2 to 1.6) | No |
| X05b | New-monarch features, 1973–1981 | −0.2 (−2.4 to 2.1) | +0.1 (−2.5 to 2.9) | −0.7 (−4.6 to 1.8) | No |
| X06 | Word properties (register, how narrow, tone, how common) | +1.8 (1.1 to 2.5) | +2.5 (1.6 to 3.6) | +8.2 (5.9 to 10.5) | **Yes** |
| X06a | … without the register rating | +0.7 (0.3 to 1.2) | +1.2 (0.6 to 2.0) | +5.3 (3.3 to 7.4) | (part of X06) |
| X06b | … the register rating alone | +1.3 (0.8 to 2.0) | +1.7 (1.0 to 2.5) | +4.6 (2.5 to 6.5) | (part of X06) |
| X08 | Closeness to the year the list was made | −0.2 (−0.5 to 0.1) | −0.3 (−0.8 to 0.1) | −1.1 (−2.8 to 0.2) | No |
| X09 | A training year 15 years back counts half | −0.0 (−0.2 to 0.2) | −0.0 (−0.2 to 0.2) | −0.0 (−0.3 to 0.3) | No |
| X07a | Related words (two lists of ten per selection): how much of the word's field of meaning is in earlier speeches and this year's texts | −0.0 (−0.3 to 0.3) | −0.0 (−0.4 to 0.3) | +0.4 (−0.6 to 1.6) | No |
| X07b | … also counting other endings and compounds of a related word | +0.0 (−0.3 to 0.3) | +0.1 (−0.3 to 0.5) | +1.0 (−0.5 to 2.3) | No |
| X10a | Calibration step on top of X06 (against X06) | +0.4 (−0.1 to 0.8); slope 0.90 → 0.94 | +0.5 (−0.3 to 1.2) | −0.2 (−0.7 to 0.3) | **Yes** |
| X10b | X02's earlier use, on top of X06 (against X06) | −0.1 (−0.3 to 0.1) | −0.2 (−0.5 to 0.1) | −0.6 (−1.8 to 0.6) | No |
| X12 | Curved terms for the history rates (against v2) | −0.1 (−0.2 to 0.0) | −0.1 (−0.3 to 0.0) | +0.0 (−0.2 to 0.2) | No |
| X11 | **v2 = v1 + word properties + calibration step** | **+2.2 (1.5 to 2.8)** | **+3.0 (2.2 to 3.8)** | **+8.0 (5.9 to 10.2)** | v2 |
| X13 | v2 blended with the change-of-monarch relation (against v2; test years 1974–1981, see below) | +1.2 (−0.3 to 2.5) | | | Yes, as an edge-table view |
| X14 | A larger weight on the new monarch's own speeches in X13's blend (against X13; test years 1974–1981, see below) | 0.0: the weight chosen is always 0.5 | | | No; the owner's steer goes into the pick rule |
| X15a | Word properties averaged over four raters instead of two (against v2) | −0.1 (−0.3 to 0.1) | −0.1 (−0.4 to 0.2) | +0.0 (−0.8 to 0.8) | No |
| X15b | … from the two new raters alone (against v2) | −0.5 (−1.0 to −0.1) | −0.6 (−1.2 to −0.1) | −1.1 (−2.7 to 0.4) | (descriptive) |
| X15c | … pooled, without the register rating (against v2's ratings without it) | −0.1 (−0.2 to 0.1) | −0.1 (−0.3 to 0.1) | −0.7 (−1.4 to −0.0) | (descriptive) |


### Reading the results

- **Word properties are the one clear gain (X06).** Two taggers rated each of the 891 selections as words of the Danish language, without seeing speeches or odds: how well the word fits a solemn address, how narrow its meaning is, its tone, and how common it is. They agreed closely (correlation 0.92–0.97). For never-said words the gain is larger than anything on the original ladder.
- **A caution about that gain.** The taggers are language models that know the speeches of the test years. "Fits a solemn address by a head of state" is the rating where that knowledge can leak in. Without it (X06a) about two thirds of the never-said gain remains, from ratings a dictionary could give. So the gain is real in kind, and its size on past years is an upper bound. The 2026 speech is the first test where no leak is possible.
- **Earlier use by the government (X01, X02) points the same way but is weaker.** It is the leak-free cousin of the register rating: counted from texts, not rated. It helps never-said words in 2008–2019 (+4.8%, interval 0.9 to 8.4) and misses its rule on 1990–2019.
- **Related words do nothing (X07).** Two taggers listed ten words from the same field of meaning for every selection (they shared six of ten on average). Whether those words are in recent speeches or in this year's government texts says nothing more about the selection itself. The subject being in the monarch's vocabulary is not what makes a particular word likely; the character of the word is.
- **Calibration (X03) does what it should and no more.** It pulls the slope toward 1 without costing log loss. It is a step after the model, so it was tested again on top of the word properties (X10a), where it passed the same rule.
- **The penalty is about right (X04)**, a longer corpus does not help (X05a), and nothing tried for the change of monarch helps (X05b, X09).
- **The low level for never-said words is not fixed (X08).** On the 2026 list, never-said words were first said at a rate that fell until 2005–2009 (0.4%) and has risen since (1.2% in 2015–2019, 1.7% in 2020–2025). A closeness feature cannot learn a turn it has not seen yet, and it made the development years worse. This stays a known bias: **both v1 and anything built here understate never-said words on a fresh list, probably by a factor of two to three.** The betting rule does not depend on it: it needs a direct signal for a never-said word, and at the prices offered for them (median odds 15 in 2020–2025) even three times the model's probability is far from a bet.

## Combination bets

`scripts/combination_backtest.py` → `results/combinations.csv`. For each year 1990–2019 it draws 4,000 triples of selections (fixed seed), at random and from selections that share a subject tag, and asks how often all three were said, against what v1's three probabilities imply.

| Triples | All three said | If independent (product) | If fully tied (smallest of the three) | Fitted between the two |
|---|---|---|---|---|
| Random | 1.48% | 1.22% | 7.59% | 1.52% (weight 0.15) |
| Same subject | 2.79% | 1.54% | 7.89% | 2.16% (weight 0.20, each year fitted on earlier years) |

- Words are said together more often than independence implies: by a fifth for unrelated words, by four fifths for words on the same subject.
- The estimate used from now on is `product^(1 − w) × smallest^w` with `w = 0.2`. For same-subject triples it is still too low (the weight fitted on all years together is 0.4), so it is a cautious estimate, which is the right side to err on for a bet.

## A change of monarch

`scripts/monarch_change.py` → `results/monarch_change.csv`. The only earlier change in the data is 1972. For Margrethe II's speeches of 1973–1981 each selection is predicted from the predecessor's last ten speeches, from her own speeches so far, and from a blend of the two.

| Her speech number | Best weight on her own speeches | Log loss: predecessor only | Own only | Last ten speeches, whoever gave them | Best blend |
|---|---|---|---|---|---|
| 2 (1973) | 0.5 | 0.151 | 0.153 | 0.146 | 0.140 |
| 3 (1974) | 0.3 | 0.186 | 0.212 | 0.186 | 0.176 |
| 4 (1975) | 0.4 | 0.127 | 0.143 | 0.121 | 0.116 |
| 5 (1976) | 0.5 | 0.139 | 0.138 | 0.132 | 0.124 |
| 6 (1977) | 0.6 | 0.142 | 0.132 | 0.126 | 0.123 |
| 7 (1978) | 0.7 | 0.191 | 0.158 | 0.161 | 0.149 |
| 8 (1980; the 1979 text is not in the collection) | 0.6 | 0.152 | 0.145 | 0.139 | 0.134 |
| 9 (1981) | 1.0 | 0.184 | 0.138 | 0.142 | 0.138 |

- At the third speech, which is where Frederik X is in 2026, two own speeches deserved a weight of about a third to a half: more than their share of the last ten speeches (two in ten), but the predecessor's record still carried most of the information. From the fifth or sixth speech the monarch's own record weighs more.
- This is one change of monarch and eight speeches, so it is a description and not a tested rule. It supports the judgement already in the count model (the King's own speeches count three times) and does not justify more. The features that tried to put it into the word model (X05b) did nothing.

### Every word, not only bookmaker words

The 2026 lists hold only about ten words that were regular for Frederik IX, too few to see anything. `results/monarch_change_words.csv` therefore counts every word of the speeches: of the words the predecessor said in so-and-so many of the last ten speeches, and the new monarch in so-and-so many of the first ones, how many were said in the next speech?

| Predecessor said it in | New monarch so far | Second speech 1973: said | Second speech 2025: said | Third speech 1974: said |
|---|---|---|---|---|
| 7–10 of 10 | none | 6 of 13 (46%) | 18 of 38 (47%) | 2 of 7 (29%) |
| 7–10 of 10 | all | 64 of 75 (85%) | 117 of 140 (84%) | 59 of 64 (92%) |
| 4–6 of 10 | none | 20 of 65 (31%) | 54 of 173 (31%) | 10 of 45 (22%) |
| 4–6 of 10 | all | 26 of 51 (51%) | 47 of 89 (53%) | 15 of 26 (58%) |
| 1–3 of 10 | none | 75 of 874 (9%) | 120 of 1,967 (6%) | 77 of 799 (10%) |
| 1–3 of 10 | all | 30 of 109 (28%) | 44 of 165 (27%) | 8 of 30 (27%) |

(Third speech, said in one of the first two: 59%, 33% and 22% for the three rows of predecessor use.)

- **The two changes of monarch look alike.** At the second speech the shares of 1973 and 2025 agree within a few points in every row, 52 years apart. (2025 is a year already seen in the locked run; it is shown as a comparison and nothing is fitted on it.)
- **A new monarch's own habits take over quickly.** A word the predecessor said almost every year and the new monarch has used in both own speeches is close to certain (92%). The same word unused in both own speeches came back in 2 of 7 cases. Without a change of monarch (1990–2019), a regular word that skipped two years came back 56% of the time.
- **A reference for 2026.** A relation fitted on the 1974 row of this table (predecessor's count, own count, nothing else) gives a probability for every selection the predecessor said at least once in the last ten speeches. It knows nothing about topics or the kind of word. It is put in the edge table as a fourth view next to v1, v2 and the panel.
- **What it shows on 7 December.** Of the 127 listed selections that Margrethe II said in her last ten speeches and Frederik X in neither of his: v1 expects 19 to be said, v2 21, the reference 17, the panel 10. So the models are not out of line with 1974 on the level; the panel is the low one. The difference is in which words: the models' favourites in this group (København 0.45, Samarbejde 0.54, Minder 0.51) get 0.08 to 0.20 from the reference.

## Version 2

`models/v2.json`, frozen on 7 December 2026: **the frozen first version plus the word properties (X06) plus the calibration step (X10a).** Nothing else passed its rule.

| Development years, v2 against v1 (X11) | Log-loss skill (95% interval) | Calibration slope, v1 → v2 |
|---|---|---|
| 1990–2019, all selections | +2.2% (1.5 to 2.8) | 0.93 → 0.94 |
| 1990–2019, base rate under 20% | +3.0% (2.2 to 3.8) | 1.00 → 0.97 |
| 1990–2019, never said before | +8.0% (5.9 to 10.2) | 0.99 → 1.18 |
| 2008–2019, all selections | +2.0% (1.1 to 2.9) | 0.89 → 0.91 |
| 2008–2019, base rate under 20% | +2.5% (1.4 to 3.5) | 1.00 → 0.97 |
| 2008–2019, never said before | +6.6% (3.4 to 10.6) | 0.89 → 1.04 |

What to keep in mind:

- The gain on past years is an upper bound, because the taggers know those speeches (see above). v2 is the better guess, not a proven improvement.
- A slope above 1 on never-said words means v2 is, if anything, too timid about them. That is the safer side.
- v1 stays the tested model. Both forecasts are published: `data/forecasts/2026/` (v1) and `data/forecasts/2026-v2/` (`scripts/forecast_version.py v2 2026`). Where they disagree about a bet, that is shown in the edge table and the choice is the project owner's.

### The look at 2020–2025

`scripts/look_locked.py v2` scores v2 next to v1 on the locked years, once. Written here before it was run:

- The look changes nothing in v2. No feature, setting or weight is revisited because of it.
- If v2's log loss on selections with a base rate under 20% is worse than v1's there, the forecast files stay as they are and the edge table is read with v1 first. If it is better, v2 is read first. Either way both are shown.
- The numbers are not evidence of the same kind as the locked run: the taggers know these speeches too, and the years have been seen.

Made once, on 7 December 2026, after the lines above were committed. Full output: `data/forecasts/locked/look_v2.txt`.

| 2020–2025, stand-in vocabulary | v1 log loss | v2 log loss | Skill of v2 over v1 (95% interval) | Slope v1 → v2 |
|---|---|---|---|---|
| All selections (3,564; 422 said) | 0.2409 | 0.2351 | +2.4% (0.3 to 3.9) | 0.82 → 0.87 |
| Base rate under 20% (3,090; 170 said) | 0.1808 | 0.1751 | +3.2% (0.3 to 5.0) | 0.75 → 0.76 |
| Never said before (2,058; 36 said) | 0.0879 | 0.0800 | +9.0% (4.0 to 12.5) | 0.86 → 1.16 |

By year, v2 over v1: 2020 −0.5%, 2021 −1.7%, 2022 +3.4%, 2023 +3.0%, 2024 +2.7%, 2025 +5.3%.

| The fixed betting rule at the locked run's realistic stand-in prices | Bets | Won | Return per unit staked |
|---|---|---|---|
| v1 | 20 | 12 | +88% (one long shot, Letland at 18.3, is the whole profit; the other 19 return +1%) |
| v2 | 9 | 3 | −43% |

- **v2 predicts better on these years too**, by about as much as on the development years, and in the two speeches of Frederik X most of all. By the line written beforehand, v2 is read first.
- **It did not bet better.** v2 is less sure of the favourites, so the rule placed 9 bets instead of 20, and it did not place the one long shot that made v1's result. Three wins in nine bets and one long shot in twenty are both too few to tell the versions apart; what the two results share is that the rule finds few bets and their outcome is mostly luck. The verdict of the locked run stands: no dependable profit has been shown.
- **Neither version fixes the level of never-said words.** 36 were said; v1 expected 16.6 and v2 expected 16.8. v2 ranks them better, it does not expect more of them.

### The 2026 forecast of v2

`data/forecasts/2026-v2/`. v2 expects 67.5 of the 594 selections to be said (v1: 63.9), and 2.2 of the 319 never-said ones (v1: 1.9). The largest moves: up for Mærkedag (0.12 → 0.20), Mærkeår (0.08 → 0.14), Krig (0.33 → 0.41), Sygdom (0.34 → 0.41), Skelsættende (0.10 → 0.16), Uro/-en (0.08 → 0.14); down for Politi/-et (0.81 → 0.73), NATO (0.49 → 0.42), Far (0.60 → 0.53), Sommer/-en (0.74 → 0.68).

## The edge table

`scripts/edge_table.py` → `data/forecasts/2026/edge/edge_<date>.csv`: for every selection with a collected price, the best price across bookmakers next to each version, and whether the fixed rule would bet. **It is not a bet list.** Prices and lists change until the speech, bet365's 2026 list was not yet collected, and the last refresh is planned for about 27 December.

At the prices collected on 7 December 2026 (594 priced selections, the same word in two spellings counted once):

| View | Selections where the rule passes |
|---|---|
| v1 | 23 |
| v2 | 26 (20 shared with v1) |
| v1, at the low end of its range when refitted on resampled past years | 7 |
| v2, at the low end of its range | 12 |
| v1 and v2, each with the panel mixed in (untested) | 9 |
| v1, v2 and the change-of-monarch reference | 3: Økonomiske (10.0), Nytårsønsker (3.5), Jord/-en (2.5); these also pass with the panel mixed in |

- **Most of what the rule picks are words the King has not used.** Of v1's 23, 14 were said in neither of his two New Year's speeches, 7 in one, 2 in both. The models rate them on Margrethe II's long record and on this year's government texts; the bookmakers and the panel rate them on his own style. Which is right is the main open question of this forecast, and the post-mortem scores it separately.
- **The numbers behind several picks are not firm.** Refitting on resampled past years moves many of them by 0.2 or more (the table has the range per selection). The King's-own-speeches features rest on two years.
- A selection that passes on every view is the strongest case and there are three. One that passes on a single view is weak.

## Round two

- **X12, curved history terms on top of v2: no effect** (−0.1%, interval −0.2 to 0.0). The straight-line model is not what limits calibration.
- The range of each forecast under resampled training years, and the two counts of own and predecessor use, are now columns of the edge table.

## The 2025 speech replayed

`scripts/simulate_year.py 2025` → `data/forecasts/simulations/2025/`. Every view is trained on speeches up to 2024 and applied to the 502 selections that had a collected pre-speech price for 2025; the fixed rule decides the bets, one unit each, the same word once. Six count-style entries that sat among the word bets are taken out. 2025 is a year already seen, so this is a description of what happened, not a test.

| Prices | View | Bets | Won | Profit in units | Per unit staked |
|---|---|---|---|---|---|
| Best price across all bookmakers (496 selections, 63 said) | v1 | 12 | 3 | −1.25 | −10% |
| | v2 | 11 | 2 | −2.00 | −18% |
| | Change-of-monarch reference | 13 | 4 | −2.00 | −15% |
| | All three agree | 2 | 1 | +1.00 | +50% |
| | A bet on everything | 443 | 49 | −310.56 | −70% |
| bet365 alone (132 selections, 26 said) | v1 | 4 | 1 | −1.00 | −25% |
| | v2 | 3 | 1 | 0.00 | 0% |
| | Change-of-monarch reference | 4 | 1 | −1.50 | −38% |
| | A bet on everything | 132 | 26 | −68.46 | −52% |
| Expekt alone (214 selections, 37 said) | v1 | 10 | 3 | +0.60 | +6% |
| | v2 | 8 | 2 | +1.00 | +13% |
| | Change-of-monarch reference | 7 | 4 | +4.00 | +57% |

- **Every view ends close to zero, a little below.** A dozen bets at one unit each lose one or two units. Betting on everything loses 70 units in every 100.
- **The winners were Historie/-r (6.0), Tillid/-en (3.0) and Frihed (1.75) for v1.** The losers were mostly Queen Margrethe's regular words that the King did not say (Kultur, Igen, Grænse, Hjerte, Sygdom) and long shots (Tour de France, Folketinget, Tyskland).
- **Where the price is taken matters as much as the model.** Expekt's list alone gave a small profit, Unibet's and Betano's a loss, with the same probabilities.
- The six count entries (for example "Tak: Over 4,5") all lost. The count model rated none of them a bet.

## X13: v2 blended with the change-of-monarch relation

`experiments/X13-change-of-monarch-blend.json` (rule committed before the run), `scripts/x13_monarch_blend.py` → `results/experiments/X13-change-of-monarch-blend.csv`.

The development years hold no change of monarch, so this is scored on Margrethe II's speeches 1974–1981 (her third to ninth; 1979 has no text). These years are older than every development year and were never used to choose a setting. v2 is trained on the speeches from 1947 up to the year before. The reference knows only two things per word: the share of Frederik IX's last ten speeches that had it, and the share of Margrethe II's own speeches so far that had it. It is fitted on every word of the speeches of 1973–1981 other than the test year (leave one speech out). The blend is the log-odds average of v2 and the reference (weight 0.5, fixed), only for selections the predecessor said at least once in his last ten speeches.

| 1974–1981, log-loss skill of the blend over v2 | Selections (said) | v2 | Blend | Skill (95% interval) | Years better |
|---|---|---|---|---|---|
| Where the blend applies | 665 (187) | 0.5060 | 0.4959 | +2.0% (−0.5 to 3.9) | 5 of 7 |
| All selections | 4,158 (239) | 0.1320 | 0.1304 | +1.2% (−0.3 to 2.5) | 5 of 7 |

By year, where the blend applies: 1974 +4.6%, 1975 +4.1%, 1976 −4.1%, 1977 +4.3%, 1978 +2.7%, 1980 +2.9%, 1981 −1.8%.

- **Added on 21 December 2026:** blending v2 with the plain baseline B3 instead does better on the same speeches (+3.9%, interval 0.2 to 6.6, 5 of 7 years). The gain comes from averaging, not from knowing about the change of monarch ([review-2026-12-21.md](review-2026-12-21.md)).
- **The rule is met** (lower pooled log loss, better in 5 of 7 years), so the blend is added to the edge table as a view, `p_v2_change`, with the relation fitted on all of 1973–1981. v1 and v2 are unchanged.
- **The evidence is weak.** The interval includes zero. It is one change of monarch, seven speeches, and a word model that in the 1970s lacks most of its present inputs (no government texts or news signals then). Read the view as a second opinion on the predecessor's words. It is not a better model.
- It adds the most at the third and fourth speech, which is where Frederik X is in 2026.

## X14: a larger weight on the King's own speeches

`experiments/X14-own-speeches-weight.json` (rule committed before the run), `scripts/x14_own_speeches_weight.py` → `results/experiments/X14-own-speeches-weight.csv`.

The owner asked on 15 December 2026 for the King's speeches to weigh above Margrethe II's, since the King need not choose her words. X13 already blends v2 half and half with a relation that knows only the predecessor's and the new monarch's own use of a word. X14 asks whether the relation should weigh more: 0.75, or 1.0 (the relation alone). Each test year is scored with the weight chosen on the other six test years, so no year is scored with a weight chosen on itself. The test years, v2 and the relation are X13's.

| 1974–1981, where the blend applies (665 selections, 187 said) | Log loss | Against X13 |
|---|---|---|
| v2 | 0.5060 | |
| X13, weight 0.5 | 0.4959 | |
| Weight 0.75 | 0.5026 | −1.3% |
| Weight 1.0 (the relation alone) | 0.5165 | −4.2% |
| X14, weight chosen on the other years | 0.4959 | 0.0%: 0.5 was chosen for every year |

For information only, the King's own second speech (2025, a year already seen): v2 0.4273, weight 0.5 0.4227, weight 0.75 0.4469 (−5.7% against 0.5), weight 1.0 0.4870 (−15.2%). It did not enter the decision.

- **The rule is not met**, so the view of the King's own speeches keeps weight 0.5.
- **What it means:** the new monarch's own speeches already carry the right weight in X13. Leaning further on them loses the predecessor's words that do come back. At a change of monarch those return far more often than never (the every-word table above: about one in four of the words the predecessor said in four or more of ten speeches, even when the new monarch has not used them yet; about one in ten of all the predecessor's words). It held in the 1970s, and more clearly in the King's own 2025 speech.
- **The owner's steer is applied in the pick rule instead.** From the list of 27 December on, a pick must also pass the view of the King's own speeches (`scripts/picks.py --own-view`). At the prices of 14 December this removes Arbejde/-t at 1.5 (it needs 1.53). The other five picks of 15 December pass.

## X15: the word ratings redone by two new raters

`experiments/X15a-ratings-pooled.json`, `X15b-ratings-new-only.json`, `X15c-ratings-pooled-without-register.json` (rules committed before any new rating existed).

On 21 December 2026 the owner asked for the parts of the analysis that language-model agents wrote to be redone with the newer model generation. The statistical models have no such part except the word properties of version 2, which rest on two raters. Two new raters get the same brief and one list of all 1,035 selections rated so far.

- **X15a** pools the four raters and is the only candidate for a version 3. Its rule is X06's, with version 2 as the base.
- **X15b** (the new raters alone) and **X15c** (pooled, without the register rating) are descriptive. X15c is there because register is where a rater who knows the old speeches can leak them, and a newer model may know them better.

**Result: the rule is not met, so there is no version 3.**

- Four raters are no better than two. Averaging would help if the ratings were noisy, and they are not: the new raters agree with each other (correlation 0.91 to 0.95) and with the old ones (0.85 to 0.95).
- The new raters alone are slightly worse than the old ones, by about half a percent. A newer model generation is not a better judge of these words.
- This supports version 2: its gain does not hang on which two raters were asked.
- **Blindness.** The new raters had seen the names of the six picks of 15 December. Those words keep their first ratings here (`data/processed/word_lists/not_blind_2026-12-21.json`). One rater also reported raising the register rating of Nytårsønsker because the monarch uses the word, which the brief forbids. It is the leak described under X06, seen in the open, and a reason to keep reading that gain as an upper bound.

## Still open

- The level of never-said words on a fresh list (above). The 2026 speech will show how large the gap is on a list in its own year.
- Whether the word properties hold up without hindsight: the 2026 speech is the first clean test, and the post-mortem compares v1 and v2 on it.
- The panel's track record starts with the 2026 speech.
