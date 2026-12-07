# Forecast for the speech of 31 December 2026

**Version of 7 December 2026: statistical models plus the first round of the language-model panel.** Written after the experiment ladder was frozen (run 8 in `docs/backtest.md`) and before the locked years were scored. It will be refreshed when the year record is updated (around 20 and 27 December) and the panel is asked again; each version is committed before any bet is placed.

`p_forecast` combines the final model (`p_E4`, weight two thirds) with the panel (`p_panel`, weight one third) in log-odds. The panel has no track record, so its weight is capped; the weight is a judgement fixed before the speech, and the 2026 speech is the first test of it.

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
