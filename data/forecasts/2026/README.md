# Forecast for the speech of 31 December 2026

**Version of 7 December 2026: statistical models only.** Written after the experiment ladder was frozen (run 8 in `docs/backtest.md`) and before the locked years were scored. It will be refreshed when the year record is updated (around 20 and 27 December) and when the language-model panel has reported; each version is committed before any bet is placed.

| File | Content |
|---|---|
| `word_probabilities.csv` | One row per distinct selection on the 2026 lists: probability of being said from the baseline blend (`p_B3`), the model without the King's own speeches (`p_E1T`) and the final model (`p_E4`), with the signals behind it |
| `count_markets.csv` | Over/under lines: expected count, the King's and Queen's last five counts, model probability, and the same pulled halfway toward 50% (run 7 found the raw value overconfident) |
| `combinations.csv` | "All of these are said" markets: each word's probability, their product (as if independent) and the smallest of them (the upper bound). The truth lies between; words in one combination usually rise and fall together |

No prices are used. Known weak spots of this version:

- The models cannot know how a new monarch differs from the last beyond two speeches. Example: Margrethe II usually named the year; Frederik X has not in either speech, and the models still give "2026" about 77%.
- The King's-own-speeches features rest on two years and are untested.
- Never-said words are capped by history at a few percent whatever the news; the panel is meant to add judgement there.
