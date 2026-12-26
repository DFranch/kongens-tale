# Forecast for the speech of 31 December 2026

**State in use: 21 December 2026, panel round 4** (last dated section below). The sections above it tell how the forecast got there, oldest first. Everything here is a guess from public sources; nobody in the project has seen the speech.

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

## Panel round on the added selections, 14 December 2026

The bookmakers listed 149 selections after 7 December (`added_selections.csv`). The same three panel members rated them in a round of their own. The brief is `panel/brief_added_2026-12-14.md`: the round-2 brief cut down to the 149 items, with each member's own round-2 outline as a starting point. Three notes were added. Only the letters count, not the meaning, so the preposition "mod" counts for "Mod / Modet". The King named no politicians, entertainers or athletes in 2024 or 2025. A word the occasion required, such as a state guest's country, says less than one he chose himself. The members worked at high reasoning effort and checked every item's forms against the King's speeches and the 2026 texts.

Lists come from `scripts/panel_selections.py --added` and are combined by `scripts/panel_combine.py --added`. The results are `panel/panel_added_2026-12-14.csv` and each member's addendum to their outline, `panel/outline_added_*_2026-12-14.md`. `scripts/forecast.py` reads this file next to the latest main round. It never replaces the main round: it only adds forms the main round lacks, so the 594 main selections did not change. `added_selections.csv` now has `p_panel` and each version combined with the panel (`p_forecast_E4`, `p_forecast_v2`, weight one third as before). The edge table's panel columns now cover the added selections.

- **How many will be said:** the panel expects 10.0 of the 149 (the members are at 10.0, 9.9 and 10.3); E4 expects 10.4 and v2 10.6. Of the 116 never-said selections the panel expects 0.7, the models 0.5.
- **Panel much lower than the models:** Vietnam 0.02 against 0.67 (E4) and 0.53 (v2). All three members call it an occasion word, from the state visit the King hosted, and say that visits to Denmark are rarely mentioned. Also lower: Tradition / Traditioner (0.20 against 0.48–0.52), Arktis/-ke (0.55 against 0.74–0.76) and Styrke / Styrken (0.56 against 0.74–0.79).
- **Panel much higher than the models:**
  - Værnepligtige / Værnepligt, 0.69 against 0.14–0.19. In 2025 the King greeted the conscripts "som far", and Princess Isabella is a conscript now.
  - Beredskab / Beredskabet, 0.92 against 0.66. The King thanked "politiet, beredskabet og forsvaret" in both his speeches.
- **Never-said words the panel put highest:** Konfirmation / Konfirmeret 0.11 (the twins were confirmed in April), Digital / Digitale 0.07, Løjtnant/Sekondløjtnant 0.06, Rusland 0.04 and Tunesien 0.03. Names, slang and joke entries sit at the floor of 0.002–0.01.

## Refresh of 20 December 2026 (cutoff of the year record)

Same models and betting rule; inputs to 20 December and a third panel round.

- **Year record** (`data/raw/dossiers/2026/`): 46 new events (258 in all), 14 lookahead items added and 1 removed (61 in all), 8 of them for 21–31 December. A separate verifier checked every new event and lookahead source (`verification/report_2026-12-20.md`): 60 of 64 items ok, 4 dates corrected, and 1 month made exact. The list of changes is in `changes_2026-12-20.md`. The new events are tagged in `data/processed/event_tags/2026.json`. No new speech by the King or Queen was given between 15 and 20 December. The royal news index has 427 items, and the English Wikipedia page is at its revision of 18 December.
- **The models barely moved.** The expected number of selections said is 65.38 (65.37 on 14 December). The largest change in any probability is under 0.01.
- **Panel round 3** (`panel/brief_round_3_2026-12-20.md`): the round-2 brief with the date and the year record's counts moved. Results are in `panel/panel_2026-12-20.csv` and `outline_*_2026-12-20.md`.
  - The panel expects 71.8 of 594 selections said (68.3 in round 2); the members are at 78.4, 68.4 and 70.1.
  - **Largest moves up:** Ukraine 0.45 → 0.64, Mor 0.49 → 0.61, Tillid 0.42 → 0.53, Minder 0.10 → 0.21, Hjerte/-t 0.14 → 0.25, NATO 0.68 → 0.78.
  - **Largest moves down:** Harald 0.28 → 0.17, Kong Harald 0.25 → 0.15, Forskellige 0.78 → 0.66, Norge 0.20 → 0.11, Jord/-en 0.69 → 0.63.
- **Panel round on the selections priced after the lists** (`panel/brief_added_2026-12-20.md`, `panel/panel_added_2026-12-20.csv`): all 161 selections, the 149 of 14 December plus 12 new ones. Each member started from their own round-3 outline. This round replaces the round of 14 December for these selections. The panel expects 11.0 of the 161 (members at 11.3, 10.8 and 11.1), against 10.0 of 149 before.
- **New selections:** 11 had no tags from an earlier year (for example Medmenneske / Medmennesket / Medmennesker, Militær/-et, Våbenhvile and Dronningen). Two taggers and two raters scored them (`data/processed/word_tags_2026-12-20.csv`, `word_properties_2026-12-20.csv`); the taggers agreed on the word type for 9 of 11. None of the 11 passes the betting rule.
- The members of these rounds ran at the default reasoning effort; the round of 14 December on the added selections ran at high effort.

## Panel round 4, 21 December 2026

The agent-written inputs were redone with a newer model generation at the owner's request. Year record, prices, brief and lists are those of round 3; only the panel members are new. The statistical models did not change, and neither did any of their probabilities.

- **Listed selections** (`panel/panel_2026-12-21.csv`): the panel expects 75.1 of 594 said (71.8 in round 3); the members are at 78.4, 73.1 and 75.6. The two rounds correlate 0.98 in log-odds.
  - **Largest moves up:** Miste/-t 0.19 → 0.38, Student/-er 0.04 → 0.22, Fællesskab/-et 0.43 → 0.59, Sammenhold 0.16 → 0.30, Kunstig intelligens 0.13 → 0.25, Krig/-en 0.80 → 0.92, Ukraine 0.64 → 0.75.
  - **Largest moves down:** Christian 0.23 → 0.12, Dagligdag/-en 0.46 → 0.36, NATO 0.78 → 0.69.
- **Selections priced after the lists** (`panel/panel_added_2026-12-21.csv`): 11.5 of 161 (11.0 before). Sorg/Sorgen 0.17 → 0.32.
- **Not blind to seven entries.** The members had seen the names of the six picks of 15 December, though no price or probability. For those entries `p_panel` keeps round 3's answer, marked in `carried_over_from`; their own answers stay in the file. Do not read round 4 as a second opinion on the picks.
- **Which round is better** is not known. The forecast uses the latest one, by a rule older than this round, and the post-mortem scores every round side by side.
- New word ratings were tested as a possible version 3 and dropped (X15 in `docs/experiments.md`).
- `count_markets.csv` now holds the 24 lines on offer on 20 December. MARY has no estimate.

| File | Content |
|---|---|
| `word_probabilities.csv` | One row per distinct selection on the 2026 lists: probability of being said from the baseline blend (`p_B3`), the model without the King's own speeches (`p_E1T`) and the final model (`p_E4`), with the signals behind it |
| `count_markets.csv` | Over/under lines on offer at the latest price collection: expected count, the King's and Queen's last five counts, model probability, and the same pulled halfway toward 50% (run 7 found the raw value overconfident) |
| `combinations.csv` | "All of these are said" markets: each word's probability, their product (as if independent) and the smallest of them (the upper bound). The truth lies between; words in one combination usually rise and fall together |
| `panel/` | The panel: three independent Opus agents who read the 2026 year record, the King's speeches and the 2026 government texts, without prices or model output. `brief.md` is what they were asked; `panel_<date>.csv` holds each member's probability and reasons and their average (in log-odds); `outline_*.md` is the speech each expected; `panel_added_<date>.csv`, `brief_added_<date>.md` and `outline_added_*.md` are the same for the selections priced after the lists |
| `added_selections.csv` | The selections priced after the lists (written by `scripts/forecast_added.py`), forecast by both versions without being trained on, with the panel's answer and each version combined with it |

No prices are used. Where the panel and the models disagree most (7 December): the panel is far higher on the family items of the year (Isabella, Vincent, Queen Mary), "Kongeriget Danmark", Australia and the late King Harald; far lower on words Margrethe II used and Frederik X has not (year numbers, "nytårsønsker", "fødselsdag").

Known weak spots of this version:

- The models cannot know how a new monarch differs from the last beyond two speeches. Example: Margrethe II usually named the year; Frederik X has not in either speech, and the models still give "2026" about 77%.
- The King's-own-speeches features rest on two years and are untested.
- Never-said words are capped by history at a few percent whatever the news; the panel is meant to add judgement there.
