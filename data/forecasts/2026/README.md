# Forecast for the speech of 31 December 2026

**Version of 7 December 2026: statistical models plus the first round of the language-model panel.** Written after the experiment ladder was frozen (run 8 in `docs/backtest.md`) and before the locked years were scored. It will be refreshed when the year record is updated (around 20 and 27 December) and the panel is asked again; each version is committed before any bet is placed.

`p_forecast` combines the final model (`p_E4`, weight two thirds) with the panel (`p_panel`, weight one third) in log-odds. The panel has no track record, so its weight is capped; the weight is a judgement fixed before the speech, and the 2026 speech is the first test of it.

## Refresh of 14 December 2026

Same models, same panel round (7 December); only the inputs were brought up to 14 December:

- the royal house's news index for 2026 (416 items, 15 new) and two new speeches by the King (9 December in Tunisia, in French, so not used by the Danish word model; 14 December at the Royal Danish Geographical Society's 150th anniversary);
- the year record (`data/raw/dossiers/2026/`): 62 new events, 48 lookahead items for 2027, checked by a separate verifier (`verification/report_2026-12-14.md`). The year record is read by the panel and the edge table's signals; the frozen models do not use it, and their numbers did not move because of it. The Wikipedia page had not been edited since 7 December.

Largest moves in the final model (`p_E4`): Arktis 0.21 → 0.67, Christian 0.39 → 0.52, Hjerte/-t 0.37 → 0.50, Udvikle/-t 0.29 → 0.41, Særlig 0.63 → 0.74. Expected selections said: 63.9 → 65.4.

**Caution.** These moves all come from one 364-word speech. Its symposium was about the Arctic and it opens with King Christian IX, so the occasion chose the words, not the King. The King's-own-speeches features cannot tell the two apart; they rest on two years and did not help in the locked run. "Arktis" now passes the betting rule at odds 2.0 on v1 and v2; read that as weak.

## Panel round 2, 14 December 2026

The panel was asked again with the updated year record. The brief is `panel/brief_round_2_2026-12-14.md`: the first brief with the date moved and the additions of 7 December (`brief_round_2_additions.md`) inserted. Lists are from `scripts/panel_selections.py` and the answers are combined by `scripts/panel_combine.py`. Results: `panel/panel_2026-12-14.csv` and `outline_*_2026-12-14.md`. `p_forecast` now uses this round; the weight is unchanged (one third).

- The panel expects 68.3 of 594 selections said (63.6 in round 1). The members are at 66.1, 66.9 and 73.3.
- **Largest moves up:** Margrethe II's regular words that the King has not used (Forskellige 0.46 → 0.78, Arbejde 0.58 → 0.83, Jord/-en 0.48 → 0.69, Stolt/-e 0.65 → 0.86). This follows the change-of-monarch rates added to the brief.
- **Largest moves down:** Ukraine 0.62 → 0.45, Isabella 0.70 → 0.59, Fællesskab/-et 0.50 → 0.39, Australien 0.37 → 0.26.
- **Never-said words:** all three members put the late King Harald (0.12–0.45), Vincent and the two state-visit countries Estland and Litauen highest. Never-said words sum to 4.6–6.5 per member, below the 2.6% rate on real lists (about 8) given in the brief.

| File | Content |
|---|---|
| `word_probabilities.csv` | One row per distinct selection on the 2026 lists: probability of being said from the baseline blend (`p_B3`), the model without the King's own speeches (`p_E1T`) and the final model (`p_E4`), with the signals behind it |
| `count_markets.csv` | Over/under lines: expected count, the King's and Queen's last five counts, model probability, and the same pulled halfway toward 50% (run 7 found the raw value overconfident) |
| `combinations.csv` | "All of these are said" markets: each word's probability, their product (as if independent) and the smallest of them (the upper bound). The truth lies between; words in one combination usually rise and fall together |

| `panel/` | The panel: three independent Opus agents who read the 2026 year record, the King's speeches and the 2026 government texts, without prices or model output. `brief.md` is what they were asked; `panel_<date>.csv` holds each member's probability and reasons and their average (in log-odds); `outline_*.md` is the speech each expected |

No prices are used. Where the panel and the models disagree most (7 December): the panel is far higher on the family items of the year (Isabella, Vincent, Queen Mary), "Kongeriget Danmark", Australia and the late King Harald; far lower on words Margrethe II used and Frederik X has not (year numbers, "nytårsønsker", "fødselsdag").

Known weak spots of this version:

- The models cannot know how a new monarch differs from the last beyond two speeches. Example: Margrethe II usually named the year; Frederik X has not in either speech, and the models still give "2026" about 77%.
- The King's-own-speeches features rest on two years and are untested.
- Never-said words are capped by history at a few percent whatever the news; the panel is meant to add judgement there.
