# Data dictionary

Every table and file the project produces is described here. Add an entry in the same pull request that adds the data.

## `data/markets/` (Phase 0)

One JSON file per bookmaker (`danske-spil.json`, `bet25.json`), plus `other-bookmakers.json` which holds a list under `bookmakers`. Check them with `python scripts/validate_markets.py`.

`snapshots/prices_<date>.json` holds the prices observed on one day, as a list under `bookmakers`. Each row has `market` (`word_said`, `count`, `combination` or `other`), and count lines also have `line` and `side`. `complete: true` marks a bookmaker whose whole list was read from its own site or feed that day. For that year, its older rows in any file are then ignored by `betting.latest_prices`. `false` marks a partial list taken from affiliate pages. Each snapshot has a `_report.md` next to it. `prices_2026-12-30_bet365.md` and `prices_2026-12-30_danske-spil.md` are plain lists of that day's prices for reading; no script uses them and no registered forecast rests on them. The stand-in vocabulary (`data/processed/selections_2026.csv`) is built from the main files only, so a snapshot does not change it.

| Field | Meaning |
|---|---|
| `bookmaker` | Name of the bookmaker |
| `collected_at` | Date the file was researched |
| `offers_market` | Per speech year: `true`, `false`, or `null` when not established |
| `market_types[]` | Kinds of bet offered. `type` is `word_said`, `count`, `either_or` or `other`; `sides` is `yes_only`, `yes_no` or `unknown` |
| `settlement_rules[]` | One rule each: plain summary, verbatim quote where seen, source link and date, and `confidence` |
| `word_form_rules` | Whether inflected forms and compounds count, and whether the spoken word or the manuscript decides. `null` means not established |
| `limits` | Stake or payout limits where stated |
| `timing` | When the market opens and closes |
| `odds[]` | One row per selection and observation: `speech_year`, `selection`, decimal `odds`, `observed_date`, `result` (`won`, `lost` or `null`), `source_url`, and where known `market` (`word_said`, `count` or `combination`) |
| `open_questions[]` | What could not be established |

Rules for these files:

- Every rule and every price carries a source link.
- `null` means "not established". A gap is never filled with a guess.
- No stakes, bankroll or account details, and no long copied text.

### `history/market_history.json`, `history/summary.md`

Fragments of the word lists and prices bookmakers offered for the 2015–2022 speeches, recovered from press releases and news articles (227 rows, 183 with a price). No year has a full list; `year_notes` says how much of each list was recovered. Whether a word was said is deliberately not recorded here; outcomes come only from the settlement matcher.

| Field | Meaning |
|---|---|
| `odds[].speech_year`, `bookmaker`, `market`, `selection`, `odds` | As printed by the source; `odds` is null where the source gave no price |
| `odds[].observed_date`, `source_url`, `source_published`, `published_before_speech` | When and where the price was seen |
| `year_notes[]` | Per year and bookmaker: reported list size, rows recovered, completeness |
| `open_questions[]` | What could not be reached, and where the full lists probably are |

## `data/raw/production-process/` (Phase 1)

How the speech is drafted, edited and approved.

| File | Contents |
|---|---|
| `process.json` | One sourced claim per entry: `claim`, `question` (1–7, see below), `applies_to`, `period`, short `quote`, `source_url`, `source_date`, `source_type`, `confidence` |
| `process.md` | Short summary: best-supported account, timetable, late changes, conflicts between sources, unknowns |

Question numbers: 1 who drafts, edits and approves; 2 timetable; 3 late changes; 4 fixed elements; 5 constraints; 6 people involved; 7 how the theme is chosen.

## `data/raw/commentary_post_hoc/` (Phase 1)

What the press said about each speech afterwards, 2015–2025. **Written after the speeches, so it must never be used as a model input.** It is for interpreting results and cross-checking theme labels, and it covers the locked test years.

| File | Contents |
|---|---|
| `commentary.json` | One item each: `year`, `kind` (`headline_theme`, `surprise`, `expected_but_absent`, `singled_out_word`, `betting_outcome`, `spoken_vs_manuscript`), `content`, short `quote_da`, `source_url`, `publisher`, `published_date`, `post_hoc` (always true), `confidence` |
| `summary.md` | One row per year, plus a short note on patterns |

## `data/raw/speeches/` (Phase 1)

The monarch's New Year's speeches: 1972–2026 (1979 missing), plus Frederik IX 1947–1971 as an optional extra. `year` is the calendar year that was ending.

| File | Contents |
|---|---|
| `manifest.json` | One entry per speech: `year`, `date`, `speaker`, `text_file`, `sha256`, `n_words`, `sources[]` (link, publisher, date retrieved, `kind`), `second_source_check`, `notes` |
| `fetch_speeches.py` | Rebuilds `text/<year>.txt` from the links in the manifest; `--check` confirms the checksums |
| `text/` | The speech texts, stored here since 7 December 2026. The rights belong to the speakers and publishers (`reuse_terms.md`) |
| `reuse_terms.md` | What each source says about reuse of the texts |
| `quality_report.md` | Per year: present or missing, word count, agreement between sources |

From 2001 the text is the one published by the royal house, which is the text bookmakers settle on.

## `data/raw/kings-voice/` (Phase 1)

Other public speeches by Frederik X (as King since January 2024, and as Crown Prince 2018–2023) and by Queen Mary. Used to learn the King's vocabulary and the subjects he returns to. His New Year's speeches are not in this folder.

| File | Contents |
|---|---|
| `manifest.json` | One entry per speech: `id`, `date`, `speaker`, `occasion`, `type`, `place`, `language`, link, `text_file`, `sha256`, `n_words`, `notes` |
| `fetch_kings_voice.py` | Rebuilds `text/` from the manifest |
| `text/` | The speech texts, stored here since 7 December 2026. The rights belong to the speakers and publishers |
| `coverage_report.md` | Counts, completeness check, gaps, and recurring 2026 subjects |

## `data/raw/government-voice/` (Phase 1)

Speeches from the Prime Minister's Office, which writes the first draft of the monarch's speech.

| File | Contents |
|---|---|
| `manifest.json` | One entry per speech: `id`, `kind` (`opening_speech`, `pm_new_year`, `other_2026`), `delivered_date`, `follows_royal_speech_year`, `speaker`, link, `text_file`, `sha256`, `n_words`, `notes` |
| `government_timeline.json` | Per year 1972–2026: Prime Minister on 1 October and 31 December, governing parties, election date, change of Prime Minister |
| `fetch_government_voice.py` | Rebuilds `text/` from the manifest |
| `text/` | The speech texts, stored here since 7 December 2026. The rights belong to the speakers and publishers |
| `coverage_report.md` | Coverage and gaps |

The Prime Minister's New Year's speech is given the day **after** the monarch's, so it is never an input for the same year (`follows_royal_speech_year` says which royal speech it follows). The 2026 opening speech appears twice (two wordings); count it once.

## `data/raw/dossiers/<year>/` (Phase 1)

What was publicly known about the year before the speech. For past years the cutoff is 20 December and nothing dated later may appear; for the current year the cutoff is the collection date. Check with `python scripts/validate_dossiers.py`.

| Field in `dossier.json` | Meaning |
|---|---|
| `year`, `cutoff`, `collected_at` | The year covered, the last date an event or source may carry, and when it was collected |
| `wikipedia_asof` | Revision ids of the Wikipedia pages as they stood at the cutoff |
| `events[]` | `id`, `date`, `end_date`, `type`, `title`, `description`, `people`, `places`, `royal_involved`, `danish_relevance`, `salience` (1–5, judged from coverage at the time), `valence`, `sources[]` (link and publication date) |
| `late_events[]` | Same structure, for 21–30 December |
| `lookahead[]` | Events and anniversaries in the following year that were already known |
| `government` | Prime Minister, parties, election date, changes at the Prime Minister's Office or the court |
| `tone` | `crisis_level` 0–4, `dominant_kinds`, `valence` −2 to +2, short rationale |
| `open_questions[]` | What could not be established |

`notes.md` lists thin areas and where hindsight may still have crept in.

## `data/raw/royal_news/<year>.json` (Phase 1)

The royal house's news archive, one file per year from 2011, written by `scripts/fetch_royal_news_index.py`: `date`, `title`, `url`, `type` and `royal_tags` of every item. Titles only, no article text. The models read the Danish titles up to 20 December of each year.

## `data/raw/wikipedia_asof/<year>/` (Phase 1)

Wikipedia year pages as they stood on 20 December of each year, fetched with `scripts/fetch_wikipedia_asof.py`. They are the dated starting point for year dossiers, so that event selection does not depend on hindsight.

| File | Contents |
|---|---|
| `da.wikitext` | Danish Wikipedia page "<year>" at the last revision on or before the cutoff |
| `en.wikitext` | English Wikipedia page "<year> in Denmark" at the same cutoff |
| `../index.json` | Per year and language: page title, revision id, revision timestamp, length |

Text from Wikipedia, licensed CC BY-SA 4.0; the revision ids in `index.json` identify the exact versions and their authors.

## `data/raw/mood/` (Phase 1)

Measurements of national mood that are public before the speech.

| File | Contents |
|---|---|
| `consumer_confidence.csv` | Monthly consumer confidence from Statistics Denmark (`month`, `value`), 1974-10 onward; `fetch_consumer_confidence.py` re-downloads it |
| `word_of_year.json` | Per year: winner, shortlist, announcement date, and whether it was out before 31 December |
| `year_lists.json` | December lists such as Google's Year in Search for Denmark, with publication dates |
| `surveys.json` | Headline numbers from trust and security surveys, with publication dates |
| `indicators.md` | Coverage, timing and caveats per indicator |

Only use a value in a backtest if its publication date is before the cutoff for that year.

## `docs/literature/`

| File | Contents |
|---|---|
| `literature.json` | Papers, datasets and tools: `area`, `title`, `authors`, `year`, `venue`, `url`, `type`, `verified`, `summary`, `relevance`, `implication_for_project` |
| `review.md` | The findings that matter most, with recommendations |

## `data/processed/` (Phase 2)

Word tables are built by `python scripts/build_tables.py` from the speech texts and the bookmaker files. Label tables are built by `python scripts/merge_annotations.py`.

### `word_counts_by_year.csv`

One row per speech and word, 1972–2025 (1979 missing). Words are lower-cased; a hyphenated word is one word.

| Column | Meaning |
|---|---|
| `year` | The year that was ending when the speech was given |
| `speaker` | Margrethe II or Frederik X |
| `word` | The word exactly as written, lower-cased (no stemming) |
| `count` | Times it occurs in that speech |

### `selections_2026.csv`

One row per bookmaker and "will it be said" selection for the 2026 speech, with its history.

| Column | Meaning |
|---|---|
| `bookmaker`, `selection` | As offered |
| `accepted_forms` | The exact wordings that would win, as read by `src/kongens_tale/settlement.py` |
| `odds`, `observed_date` | Latest price seen and when |
| `implied_prob` | 1 / odds, before removing the bookmaker's margin |
| `n_speeches`, `n_said`, `rate_all` | How many of the 53 past speeches would have paid out on this selection |
| `rate_last10` | The same for the last ten speeches |
| `said_2024`, `said_2025` | Whether Frederik X's two speeches would have paid out |
| `last_year_said`, `years_said_last10` | When it last paid out |

The settlement matcher assumes that upper and lower case do not matter; no bookmaker's rules confirm this.

### `annotations/A/<year>.json`, `annotations/B/<year>.json`

Two independent labellings of every speech 1972–2025 (1979 missing), following `docs/codebook.md`. Labels are stored by paragraph number; the only speech text in them is the few words that carry a reference (`words_used`).

| Field | Meaning |
|---|---|
| `year`, `annotator`, `codebook_version`, `n_paragraphs` | Which speech, which pass |
| `headline_themes` | One to three themes for the speech as a whole, most important first |
| `paragraphs[].i` | Paragraph number, from 0 |
| `paragraphs[].slot`, `themes`, `topics`, `tone`, `time_direction`, `voice` | Codebook labels |
| `paragraphs[].referents` | Real-world events, people or things referred to: `what`, `when`, `explicitness`, `words_used` |
| `paragraphs[].note` | Annotator's remark, mostly on doubtful cases |

Identifications marked "possibly" in `what` are the annotator's guess at a hint, not a fact.

### `paragraph_labels.csv`

One row per paragraph with both annotators' labels side by side.

| Column | Meaning |
|---|---|
| `year`, `i` | Speech and paragraph number |
| `n_tokens` | Words in the paragraph |
| `<field>_a`, `<field>_b` | Each annotator's label; `themes` and `topics` are joined with a vertical bar |

### `speech_labels.csv`

One row per speech, field and value: how much of the speech carries each label.

| Column | Meaning |
|---|---|
| `year`, `field`, `value` | For example 2022, `themes`, `togetherness` |
| `share_paragraphs` | Share of paragraphs with that label, each annotator counting half |
| `share_tokens` | The same, weighted by paragraph length |

For `field` = `headline_theme`, `share_paragraphs` is the share of annotators (0.5 or 1.0) who named the theme, and `share_tokens` is empty. A paragraph can carry up to two themes and three topics, so those shares can add to more than 1.

### `word_tags/A.json`, `word_tags/B.json`, `word_tags.csv`

Two independent taggings of the 594 distinct 2026 selections by meaning: `type` (ritual, value, event, name, personal, forward, function, other), up to two codebook `themes` and `topics`, `entity` kind for names, and an English gloss. The CSV puts the two passes side by side. The taggers saw no speech text and no odds.

Agreement between the passes: type 0.91 (kappa 0.89); topics mean overlap 0.91; themes 0.87. Most type differences are between `function` and `event` or `value`.


### `word_lists/added_2026.json`, `word_lists/selections_<date>.json`, `word_tags_<date>.csv`, `word_properties_<date>.csv`

Selections priced after the stand-in vocabulary was fixed (`scripts/list_new_selections.py`). `added_2026.json` lists all of them. They are forecast (`scripts/forecast_added.py`, the edge table) but never trained on. `selections_<date>.json` holds those that had no tags from an earlier year's list; it is what the taggers were given. `word_tags/{A,B}_<date>.json` and `word_properties/{A,B}_<date>.json` hold the two passes, and `scripts/build_word_features.py` joins them into the dated CSV files in the format of the main ones. The loaders read the dated files after the main ones, and a dated file never overrides an earlier tagging.

### `word_tags/past.json`

One tagging, in the same format, of the 297 selections that were on bookmaker lists in 2016–2025 but are not on the 2026 lists. Used only when a model is tested on an earlier year's real list.

### `word_lists/selections.json`

The 891 items given to the taggers of word properties and related words: `id`, `selection` as the bookmaker prints it, and `accepted_forms`. The 594 distinct selections of the 2026 lists come first, then the 297 from earlier lists. The taggers' answers refer to these ids.

### `word_properties/A.json`, `word_properties/B.json`, `word_properties.csv`

Two independent ratings of each item as a word of the Danish language (brief: `docs/agent-briefs/rate-word-properties.md`): `register` 1–5 (how natural in a solemn address by a head of state), `specificity` 1–5 (how narrow its reference), `polarity` −1/0/1, `everyday` 1–5 (how common in ordinary written Danish). The CSV holds the mean of the two and each rating (`_a`, `_b`). Built by `scripts/build_word_features.py`. The taggers saw no speech text and no odds.

Agreement between the passes (correlation, share of identical ratings): register 0.94 (0.76), specificity 0.97 (0.86), polarity 0.92 (0.95), everyday 0.93 (0.83).

### `word_properties/C_round_2.json`, `word_properties/D_round_2.json`, `word_ratings_round_2.csv`, `word_lists/ratings_round_2.json`

A second round of the same ratings by two new raters (21 December 2026), on all 1,035 items: the 891 of `selections.json` and the 144 added later. `ratings_round_2.json` is the list they were given; the CSV holds both answers (`_c`, `_d`) and their mean. Used only by experiment X15, which did not meet its rule, so no forecast uses them.

### `word_lists/not_blind_2026-12-21.json`

The words whose names the agents of 21 December had seen as picks, and why. Panel round 4 and X15 keep the earlier answers for them.

### `related_words/A.json`, `related_words/B.json`, `related_words.csv`

Two independent lists of ten Danish words from the same field of meaning as each item (brief: `docs/agent-briefs/list-related-words.md`), not inflections or compounds of the item itself. The CSV holds both lists per selection, `|`-separated, after dropping entries that are not a single word or that repeat a word of the selection. Built by `scripts/build_word_features.py`.

### `event_tags/<year>.json`

One object per event in that year's dossier (`data/raw/dossiers/<year>/dossier.json`), in dossier order:

| Field | Meaning |
|---|---|
| `id` | The event's id in the dossier |
| `topics` | One or two codebook topics the event is about |
| `themes_evoked` | Up to two codebook themes a speaker would naturally connect with the event |
| `danish_terms` | Three to six Danish words the news used for the event at the time |

The tagger saw the dossier and the codebook only, no speech text.

## `data/forecasts/`

| Folder | Content |
|---|---|
| `dry-run/predictions.csv` | Rehearsal of the locked run on development years 2014–2019: one row per selection and year with each model's probability, the price it was offered at (stand-in or real), whether it was said, and whether the betting rule would have bet |
| `locked/predictions.csv` | The same for the locked years 2020–2025, written once by `scripts/run_locked.py --locked` |
| `<year>/` | The forecast for a speech not yet given from the frozen first version (v1), written by `scripts/forecast.py`: `word_probabilities.csv`, `count_markets.csv` (the lines of the latest price collection; `note` says why a line has no estimate), `combinations.csv` |
| `<year>-<version>/` | The same from a later version (`models/<version>.json`), written by `scripts/forecast_version.py`: `word_probabilities.csv` (with `p_v1` next to the version's probability before and after calibration) and `combinations.csv` (with `p_estimate`, the joint probability between independent and fully tied) |
| `<year>/edge/edge_<date>.csv` | Where the fixed betting rule would bet at the latest prices, per version; the date is that of the price collection or the panel round, whichever is later (`scripts/edge_table.py`). A reading aid, not a bet list: `value_<version>` is blended probability × odds (the rule bets above 1.15; it is not an expected return, see `docs/review-2026-12-21.md`), `group` marks selections that are the same word in two spellings |
| `<year>/panel/panel_<date>.csv` | One panel round: each member's probability and reason, and `p_panel`, their average in log-odds. `carried_over_from` (round 4) names the earlier round whose `p_panel` is kept because the members were not blind to that word; their own answers stay in `p_P1`–`p_P3` |
| `<year>/postmortem/` | After the speech: `scores.csv`, `selections.csv`, `report.txt` from `scripts/postmortem.py` (plan: `docs/postmortem-plan.md`). Written for 2026 on 1 January 2027; read with `docs/postmortem-2026.md` |
| `simulations/<year>/` | The fixed betting rule replayed on a past speech at the prices really offered (`scripts/simulate_year.py`): `report.txt` (every bet and its outcome), `summary.csv` (bets, wins and profit in units per view and price source), `bets.csv` (every priced selection with each view's probability). For years from 2020 a look at a year already seen, not a test |
| `locked/look_<version>.csv`, `.txt` | One labelled look at a later version on 2020–2025 next to v1 (`scripts/look_locked.py`). Not a test: the version was chosen before and is not changed by it |

Columns of `<year>/word_probabilities.csv` (one row per distinct selection of the lists of 7 December):

| Column | Meaning |
|---|---|
| `selection`, `accepted_forms` | As printed, and the exact wordings that count, separated by ` \| ` |
| `never_said`, `said_last_year`, `said_in_last_10` | History in the New Year's speeches since 1972 |
| `in_government_text` | 1 if a form is in this year's opening speech to the Folketing or the Prime Minister's New Year speech |
| `in_news_signals` | 1 if a form is on the Danish Wikipedia page of the year or in the royal house's news titles, both up to 20 December |
| `in_kings_other_speeches` | 1 if a form is in the King's other Danish speeches of the year, up to 20 December |
| `in_event_terms` | 1 if a form is among the terms of the year record. Not used by the model, only by the betting rule's direct signal |
| `p_B3`, `p_E1T`, `p_E4` | Probability from the baseline; from the model without the King's own speeches and without word families; and from the final model (v1), which has both |
| `p_panel` | The panel's latest answer |
| `p_forecast` | **The forecast**: `p_E4` (weight 2/3) and `p_panel` (1/3), mixed in log-odds |

`<year>/added_selections.csv` holds the selections priced after 7 December, with `word_type` and `rated` (1 if the word has the ratings v2 uses), `p_E4`, `p_v2`, `p_panel`, and each version mixed with the panel in the same way: `p_forecast_E4` (the forecast) and `p_forecast_v2`.

Columns of `predictions.csv`: `vocabulary` (`stand-in` = the 2026 selections at realistic synthetic prices; `real` = selections with a published pre-speech price that year), `year`, `selection`, `said`, `never_said`, `odds`, `bet`, and `p_<model>`.

Each folder also holds `run.json`, the run record described in `docs/reproducibility.md`; `dry-run/` and `locked/` hold `report.txt`, the printed report of that run.

## `results/`

| File | Content |
|---|---|
| `backtest_development.csv` | Every score of the development backtest (test years 1990–2019): one row per segment and model with observations, how many were said, Brier score, log loss, calibration slope, skill over B3 in both scores with its 95% interval, and log-loss skill over the previous rung |
| `backtest_development.run.json` | Its run record |
| `experiments/<id>.csv` | Scores of one experiment made after the locked run (`experiments/<id>.json`): one row per period and segment with observations, how many were said, log loss and Brier score of base and candidate, the candidate's skill over the base with its 95% interval, and both calibration slopes |
| `experiments/summary.csv` | The rows of every experiment's main period in one file |
| `combinations.csv` | How often three selections were all said, against the product and the smallest of their probabilities, and the fitted weight between the two (`scripts/combination_backtest.py`) |
| `monarch_change_words.csv` | The same question on every word of the speeches: by predecessor use and own use so far, how many words were said in the next speech (1973–1976, and 2025 for comparison), and the relation fitted for the third speech that the edge table uses |
| `monarch_change.csv` | Margrethe II's speeches 1973–1981 predicted from her predecessor's record, her own, and blends (`scripts/monarch_change.py`) |

Every result file has a run record next to it (`<name>.run.json`).

