# Pre-registered picks for the speech of 31 December 2026

**This is a test of the method, not betting advice.** On past speeches the rule showed no profit to rely on, and at odds of 2.5 to 12, where most of these picks lie, far fewer bets won than the model expected (`docs/review-2026-12-21.md`).

**No stakes, bankroll or account details are stored here or anywhere in this repository** (PLAN.md, section 11). This folder records *which* selections are bet and at *which* price, before the speech, so the result can be scored honestly afterwards.

## Picks of 27 December 2026

`picks_2026-12-27.csv`, written by:

```bash
PYTHONPATH=src python scripts/picks.py 2026-12-27 --books "Danske Spil" bet365 --own-view --panel-required --moves-since 2026-12-20
```

The command was fixed on 21 December (`docs/decisions.md`); `--moves-since` only adds the warning about price moves. The prices are those of 27 December, about 10:00 Danish time (`data/markets/snapshots/prices_2026-12-27.json`). bet365's are from affiliate pages dated 22 and 23 December. The probabilities are the ones of 21 December. No probability has moved since.

| Pick | Odds | Do not bet below | Panel | v1 / v2 with panel | Said by the King | Note |
|---|---|---|---|---|---|---|
| Historie/-r | 4.0 | 2.51 | 0.40 | 0.66 / 0.62 | 2025 | Passes in every variation tried. The estimate leans on v1 |
| Økonomiske | 10.0 | 8.10 | 0.12 | 0.21 / 0.21 | never | The King has never used the word in a speech we have |
| Far | 3.0 | 2.91 | 0.50 | 0.57 / 0.52 | 2025 | Just above its lowest price |
| Jord/-en | 2.5 | 2.42 | 0.63 | 0.61 / 0.60 | 2024 and 2025 | Just above its lowest price |
| Opgaver | 3.0 | 2.78 | 0.36 | 0.50 / 0.51 | 2025 | The weakest, see below |

`p_blended` in the file is each pick's probability after it is pulled halfway to the price. It is not a tested forecast of its own, and at these odds the rule's past bets won less often than it said (5 of 22, where the blend expected 7.9).

**Taken out by hand: Rigshospitalet/Riget (12.0).** The rule picks it, so it stands as `picked` = 1 in the file. It is not on the list, for two reasons. It is there only because Danske Spil raised it from 5.0 to 12.0 between 20 and 26 December, by far the largest move on the list; Merkur Bets still has 5.0. And the label pairs the word with the hospital's nickname, while the King's "riget" in 2024 meant the realm; whether that counts is not confirmed. This is a judgement, made before the speech, not a result of the rule. The post-mortem script scores all six; the return is to be given for the five as well.

**Opgaver is the weakest of the five.** It too is a pick only because Danske Spil raised its price, from 2.5 to 3.0, one ordinary step in a round where 55 of 404 words went up. It passes only with the panel's fourth round, not with any of the first three.

**Read with care:**

- **No profit has been shown.** At odds of 2.5 to 12 the rule's past bets lost 13% on 22 bets (`docs/review-2026-12-21.md`). PLAN.md section 9.6 says what follows from that: bet nothing, or only token amounts for the sake of the record.
- **The five probabilities share their source.** If the models are too high for one, they are probably too high for all. The words themselves have rarely been said in the same speech.
- **One ordinary price cut takes out four of the five.** Danske Spil's next steps down are 8, 2.5 and 2. Only Historie/-r survives its next step (3).

**Changes since 15 December.** Arbejde/-t is out because 1.5 is below the 1.53 it now needs, and Nytårsønsker because the panel is below the market. Opgaver is new.

**News of 21 to 27 December.** Nothing found that touches these words. The rule does not use news.

## Picks of 15 December 2026

`picks_2026-12-15.csv`, written by:

```bash
PYTHONPATH=src python scripts/picks.py 2026-12-15 --books "Danske Spil" bet365 --edge data/forecasts/2026/edge/edge_2026-12-14.csv
```

The probabilities come from the edge table of 14 December (`data/forecasts/2026/edge/edge_2026-12-14.csv`): v1, v2, the panel's two rounds, the X13 view and the change-of-monarch reference. The prices are the latest from Danske Spil and bet365. bet365's prices are from affiliate pages, so a tie goes to Danske Spil, whose list was read directly. When the bet is placed, bet365 is checked first and used if its price is the same or better.

A selection is picked when all of these hold at its price:

1. The betting rule of `docs/locked-run-protocol.md` passes on v1 and v2, both alone and with the panel mixed in.
2. Either the panel on its own is above the market's 1/odds, or the X13 view and the change-of-monarch reference also pass (all six views agree).
3. At the low end of v2's resampled range the bet still breaks even. This test keeps out picks that rest on a few past years.

| Pick | Odds | Do not bet below | Panel | v1 / v2 with panel | Why it is in |
|---|---|---|---|---|---|
| Historie/-r | 4.0 | 2.15 | 0.34 | 0.64 / 0.60 | Highest value (1.67). The panel is also above the market. The King said it in 2025 |
| Økonomiske | 10.0 | 7.0 | 0.08 | 0.19 / 0.19 | All six views agree. The panel is just below the market |
| Jord/-en | 2.5 | 2.24 | 0.69 | 0.63 / 0.62 | All six views agree and the panel is well above the market. The King said it in 2024 and 2025 |
| Far | 3.0 | 2.56 | 0.47 | 0.56 / 0.51 | The panel is above the market. The King said "som far" in 2025 |
| Nytårsønsker | 3.0 | 2.83 | 0.22 | 0.46 / 0.46 | All six views agree. Margrethe II said it every year 2014–2022, the King never. The panel disagrees |
| Arbejde/-t | 1.5 | 1.44 | 0.86 | 0.90 / 0.88 | The panel is above the market. The King said it in both of his speeches |

**Correction of 26 December: the "Do not bet below" prices were too low.** They tested rule 1 only, not the panel (rule 2) or the low end (rule 3). The lowest prices at which each pick meets all three rules are: Historie/-r 2.92, Økonomiske 7.08, Jord/-en 2.42, Far 2.73, Nytårsønsker 2.84, Arbejde/-t 1.44. The picks themselves are the same. The table above and the file stay as they were registered.

**Left out.** København, Jul/-en, Hjerte/-t and Minder pass the rule on all four views, but the panel is below the market and the other two views do not agree. Herning (20.0) falls below break-even at the low end of v2's range. All five are in the file with `picked` = 0 and the reason.

**Read with care:**

- **The measured edge is close to zero.** In the locked run the rule earned +1% on 19 of its 20 bets; one long shot made the whole profit (`docs/locked-run.md`).
- **Five of the six picks are one idea.** Historie, Jord, Arbejde, Nytårsønsker and Økonomiske are all regular words of Margrethe II. They are one correlated position, not five independent bets.
- **The model is overconfident on favourites.** Favourites it puts near 90% came in near 80% in the locked run, which matters most for Arbejde/-t at 1.5.

**Owner's steer of 15 December.** The King's speeches are to weigh above Margrethe II's. X14 found no support for a larger weight inside the model (`docs/experiments.md`). So from the list of 27 December on, a pick must also pass the view of the King's own speeches (X13): `scripts/picks.py ... --own-view`. At the prices of 14 December that removes Arbejde/-t at 1.5 (it needs 1.53) and raises the lowest acceptable price for Historie/-r to 2.49 and for Far to 2.91. This file is not changed.

**Owner's choice of 21 December.** From the list of 27 December on, the panel must be above the market for every pick (`--panel-required`). Rule 2's other route, all six views, is closed: the review found those views close to one opinion (`docs/review-2026-12-21.md`).

**Next** (done, see the list above)**.** The list is checked again on 27 December (PLAN.md, section 10) with fresh prices and the updated year record. A later list gets a new dated file; this one is not edited. After the speech each pick is scored as won or lost at the price recorded here, and the post-mortem reports the return per unit staked.

Columns: `selection` (as the bookmaker prints it), `bookmaker`, `odds`, `price_date`, `min_odds` (lowest price at which rule 1 still passes; in lists made after 26 December, every rule in force), `odds_before`, `odds_move` and `passes_at_odds_before` (only in lists made after 26 December: the same bookmaker's earlier price, the ratio between the two, and whether the selection was already a pick at the earlier price), `accepted_forms`, `said_in_kings_new_year_speeches`, `said_in_predecessors_last_ten`, `p_market`, `p_panel`, `p_v1`, `p_v2`, `p_v1_panel`, `p_v2_panel`, `p_v2_change` (X13), `p_change_of_monarch`, `p_blended` (the lower of the two panel views blended half and half with the market, as the rule does), `value` (`p_blended` × odds), `value_low_v2`, `panel_above_market`, `all_six_views`, `picked`, `not_picked_because`.
