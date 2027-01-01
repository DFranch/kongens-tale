# What 2026 taught us, for the 2027 speech

Written on 1 January 2027 by the agent that worked through the last days and the scoring. Read it when the work on 2027 starts. Results are in [postmortem-2026.md](postmortem-2026.md); the numbers below come from there, from `PYTHONPATH=src python scripts/look_2026.py` and from the price lists in `data/markets/snapshots/`.

**Keep this file away from the forecasting panel.** It shows model numbers, and it names words from the registered lists.

## How much of 2026 was luck

Three of the five registered words were said, at +0.90 per unit. The cautious estimates behind the list expected 1.9 and gave three or more a chance of 28%. So 2026 was a good draw from a decent list. **The same work next year should most often score lower.**

What can be improved is the list, not the luck. At odds of 2.5 to 12 the rule has now won 14 of 44 bets over all years. The blended estimate expected 15.4, and v1 alone 20.1. Trust the blend, never v1 alone.

Everything marked *idea* below was found after seeing the speech. It has to be tested, or registered before the 2027 prices are known, before anything is staked on it.

## The five lessons that matter most

### 1. Words from his other speeches of the year come back

This is the strongest pattern found, and it has the same sign in all three of the King's years.

| Said in 1–3 of the last ten New Year's speeches | In his other speeches that year | Not in them |
|---|---|---|
| 2024 | 13 of 53 | 4 of 74 |
| 2025 | 8 of 32 | 7 of 106 |
| 2026 | 12 of 38 | 9 of 112 |

v1's bets split the same way, at real prices from 2025 and 2026:

| | Bets | Won | The odds said | Return per unit |
|---|---|---|---|---|
| In his other speeches | 26 | 13 | 8.6 | +0.82 |
| Not in them | 16 | 1 | 2.3 | −0.75 |

- **Do:** collect every Danish speech he gives in 2027, as they come and up to 20 December. There were only six in 2025 and six in 2026, so one missing speech matters.
- **Do:** collect Margrethe II's other speeches, to test the pattern on years it was not found in. kongehuset.dk's speech archive holds about 30 of them, from 2012 to 2023, one to six a year (titles counted on 1 January 2027; the listing address is in `data/raw/kings-voice/coverage_report.md`). That is thin, but nothing else can test it.
- ***Idea:*** require it for a bet.
- **Beware:** a word can be there only because of the occasion. Vietnam was in a state-banquet speech, v1 gave it 67%, the panel 3%, and it was not said.

### 2. The extra conditions threw out the better half

17 selections passed the betting rule on 27 December. The rules then in force kept six, and one of those was taken out by hand.

| | Bets | Won | Return per unit |
|---|---|---|---|
| All 17 | 17 | 9 | +1.06 |
| Kept by the rules | 6 | 3 | +0.58 |
| Thrown out because the panel was below the market | 7 | 2 | +0.43 |
| Thrown out by the view of the King's own New Year's speeches (`--own-view`) | 10 | 6 | +1.55 |
| Only condition kept: panel above the market (`--panel-required`) | 10 | 7 | +1.50 |

- **`--panel-required` did its job.** Five of the seven it removed were not said.
- **`--own-view` cost the most.** It removed Miste/-t, Hjerte/-t, Støtte, Grænse/-n, Arbejde/-t and Atter, all said. It was added as a steer, and X14 had found no support for it. Two or three speeches are too few to say that he "does not use" a word.
- ***Idea:*** for 2027, drop `--own-view` and keep `--panel-required`. Ask the owner, since the filter was the owner's wish.
- **A longer list is a steadier list.** Six bets decide almost nothing; 10 to 17 at the same stake each depend less on one word.

### 3. Mix the panel and the model, and let the panel weigh more

Where the two differed by 20 points or more, both were wrong in their own direction, and the mix came closest:

| | Selections | Said | v1 expected | Panel expected | Forecast expected |
|---|---|---|---|---|---|
| Panel much higher | 27 | 11 | 7.2 | 16.1 | 9.8 |
| Panel much lower | 17 | 5 | 9.6 | 4.0 | 7.5 |

- **When the panel is far below v1, lean towards the panel.** v1 was high on Vietnam, København, Nytårsønsker, Udvikle/-t and Minder, and none was said. It is a discount, not a veto: five of the 17 came anyway, Historie/-r among them.
- **When the panel is far above v1, be careful with the royal family.** It gave Isabella, Josephine, Vincent and Prinsesse Isabella 27–67%. He named none of them.
- ***Idea:*** raise the panel's weight from one third to one half. Log loss on 2026 was 0.2006 at one third, 0.1961 at one half and 0.1939 at two thirds. Decide it before the panel is asked.

### 4. v1 does not know the King's fixed phrases

21 words have now been said in all three of his speeches. v1 had some of them far too low, because it learns mostly from Margrethe II: **Kongeriget Danmark** (7%), **Forpligtet** (12%), Frihed/-en (47%), Taknemmelig/-hed (49%) and Fred/-en (54%). The panel had them at 83, 39, 82, 70 and 89%.

- His motto is "Forbundne, forpligtet, for Kongeriget Danmark". Forpligtet and Kongeriget Danmark came all three years, Forbundne in 2024 and 2026. The exact phrase "for Kongeriget Danmark" has never been said, so leave the bookmakers' combination of the three alone.
- He thanks those who serve every year: "politi", "beredskab", "forsvar", "udsendte". In 2024 and 2025 it was "politiet, beredskabet og forsvaret", in 2026 "politi, beredskab og forsvar". **Forsvaret (79%) and Beredskabet (75%) failed on the ending alone.**
- **Do:** where two bookmakers offer the same word, take the one that counts both forms, even at slightly lower odds.
- **But twice in a row is no guarantee.** Of 37 selections said in both 2024 and 2025, 21 came back; the forecast expected 25.9.
- ***Idea:*** a feature for "said in every one of his speeches so far". It cannot be fitted on 1990–2019; 1974–1981 is the only place to try it.

### 5. Events of the year need a way in

Kong Harald (1.8%), Solformørkelse (0.7%), Kunstig intelligens (5.9%), USA (8.0%) and Australien (8.6%) were all said. v1 knows whether a word is in the year's government texts, royal news titles and Wikipedia page, but that barely moved these. The panel reads the whole year record and had Kong Harald at 18%, Kunstig intelligens at 25% and Australien at 27%.

- **What he used:** a death in the family and one among his royal relatives, the state visit he *made* (not the ones he hosted), a sight everyone had shared, and one technology theme.
- **Far was said for the reason the panel gave:** all three members named the death of Queen Mary's father in the first round, on 7 December.
- ***Idea:*** a small flag in the forecast for deaths close to the royal family, his own state visits and national shared moments. For 2027, ask the panel to list these first, before it gives any probabilities.

## Mistakes of the last days, so they are not repeated

- **A swap on the last day was wrong.** On 30 December I advised Minder instead of Miste/-t, because a boost took Minder to 6.00 and it then passed every rule. The panel preferred Miste/-t (38% against 22%), and that was the one said. **No swaps after the list is registered.** If two words are close, follow the panel.
- **Boosted odds were read as market moves.** Danske Spil raises about six words at a time by half, for some hours or a day. On 30 December the set at 08:14 had been replaced by 13:25. In the feed a boost has two prices: `LP` (offered) and `LP_BASE` (normal). Our snapshots kept only the first. NATO 1.75 → 2.75, EU 3.0 → 4.5 and Harald 3.0 → 4.5 were stored as moves and were back at the next reading. Use the normal price for what the market believes and the boosted price for what the bet pays.
- **The combination I suggested would have lost.** It was Arbejde, Unge, Børn, Stolt, Styrke and Tillid together, at 15–18%. Only Arbejde was said. Several of them belong to the same subject, youth and pride, and when the speech was about something else they failed together. bet365 does not accept combinations within this market anyway.
- **Favourites were overrated.** Selections given 40–80% were said 18 times in 46, where 26 were expected. Short odds are not safe bets.

## Prices

- **Danske Spil was the better bookmaker.** On 30 December it paid more than bet365 on 150 of 250 shared words, and bet365 paid more on 16. Check both, but plan for Danske Spil.
- **Do not wait once a word passes.** Between 08:10 and 13:30 on 30 December bet365 cut Historie(r) from 4.00 to 3.50 and Jord(en) from 2.25 to 2.10. Danske Spil moved neither. Small margins disappear first: two of the five registered words were less than 0.10 above their lowest acceptable price.
- **bet365 and Betano cannot be read from here.** The owner can: for Danske Spil a PDF print holds the whole list; for bet365 it holds only the first screen, so take screenshots and let them overlap by a row.
- **LeoVegas mixes markets.** "First Word Mentioned" looks like the ordinary market in its feed. `collect_prices.py` read Folk/-et at 1.95 (really 1.05) and would have made a false pick.

## To do before the 2027 forecast

**Data**
1. The King's other speeches of 2027, and Margrethe II's from 2012 to 2023 (lesson 1).
2. A second source for the 2026 text; dansketaler.dk could not be reached on 1 January.
3. Rebuild the word tables with 2026 in them (`build_tables.py`).

**Code**
4. `collect_prices.py`: store `LP_BASE`, and keep LeoVegas' "First Word Mentioned" out of `word_said`.
5. `betting.latest_prices`: the 2019 opening odds (decision of 26 December 2026).
6. The word-family feature for the year itself ("2027", "2028"), left wrong in v1 and v2 on purpose (`docs/review-2026-12-21.md`).
7. The year is written into the code in `collect_prices.py` (also the bookmakers' event ids), `build_tables.py`, `panel_selections.py`, `panel_combine.py`, `list_new_selections.py`, `forecast_added.py`, `picks.py`, `make_figures.py`, `speech_facts.py`, `fit_price_curve.py` and `reproduce.py`. Search for 2025 and 2026.

**Tests, with a rule written first (README, "Test a new idea")**
8. Other speeches of the year, on Margrethe II's speeches of 2012–2019. Her years 2020–2023 are locked years that have been seen: a look, not a test.
9. Said in every one of the monarch's speeches so far, on 1974–1981.
10. A faster decay of the predecessor's words, on 1974–1981. In 2026, 14 of 127 words that only she had used came back; v1 expected 19.5 and the panel 13.6.

**Rules to register before the first 2027 prices are read**
11. Keep the 2026 rule (`--own-view --panel-required`) and score it, so the years can be compared.
12. Register one challenger beside it: the betting rule on all four views, the panel above the market, and the word in his other speeches of the year. On 2026 it would have won 7 of 8. **That number is hindsight:** the rule was built from those words. 2027 is its first test.
13. Ask the owner which of the two is played.

## Calendar

| When | What |
|---|---|
| January to October | Tests, code, his speeches as he gives them |
| From mid-November | The lists open. Read prices once a week, boosts marked |
| Early December | Freeze the models. First panel round. Register the rules |
| 20 December | Year record closes. Last panel round, last forecast |
| 27 December | Fresh prices, register the list, and place the bets that day |
| 30 December | Check prices for the record only. No new words, no swaps |
| 31 December, 18:00 | The text was on kongehuset.dk by 18:16: `/nyheder/laes-h-m-kongens-nytaarstale-<year>` |
| 1 January | README, "After the speech" |

## Keep doing

- Everything committed before the speech, and the scoring written before it.
- A panel that sees no odds, no model numbers and no picks. Never name a pick in a session that starts panel agents.
- A lowest acceptable price for every bet.
- Saying plainly that no reliable profit has been shown. One good year does not change that.
