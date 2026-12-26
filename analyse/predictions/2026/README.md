# Pre-registered picks for the speech of 31 December 2026

**This is a test of the method, not betting advice.** On past speeches the rule showed no profit to rely on, and at odds of 2.5 to 12, where most of these picks lie, far fewer bets won than the model expected (`docs/review-2026-12-21.md`).

**No stakes, bankroll or account details are stored here or anywhere in this repository** (PLAN.md, section 11). This folder records *which* selections are bet and at *which* price, before the speech, so the result can be scored honestly afterwards.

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

**Next.** The list is checked again on 27 December (PLAN.md, section 10) with fresh prices and the updated year record. A later list gets a new dated file; this one is not edited. After the speech each pick is scored as won or lost at the price recorded here, and the post-mortem reports the return per unit staked.

Columns: `selection` (as the bookmaker prints it), `bookmaker`, `odds`, `price_date`, `min_odds` (lowest price at which rule 1 still passes; in lists made after 26 December, every rule in force), `odds_before`, `odds_move` and `passes_at_odds_before` (only in lists made after 26 December: the same bookmaker's earlier price, the ratio between the two, and whether the selection was already a pick at the earlier price), `accepted_forms`, `said_in_kings_new_year_speeches`, `said_in_predecessors_last_ten`, `p_market`, `p_panel`, `p_v1`, `p_v2`, `p_v1_panel`, `p_v2_panel`, `p_v2_change` (X13), `p_change_of_monarch`, `p_blended` (the lower of the two panel views blended half and half with the market, as the rule does), `value` (`p_blended` × odds), `value_low_v2`, `panel_above_market`, `all_six_views`, `picked`, `not_picked_because`.
