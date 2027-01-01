# Agent guide to the analysis

You are in the technical part of `kongens-tale`: plan, data, code, results and logs of a project that gives every word on the bookmakers' lists a probability of being said in King Frederik X's New Year's speech on 31 December 2026. This file is written for AI coding agents. People should start at the [front page](../README.md) (Danish).

**Status.** The speech was given on 31 December 2026 and has been scored: read [`docs/postmortem-2026.md`](docs/postmortem-2026.md). **Work on the 2027 speech starts with [`docs/learnings-2026.md`](docs/learnings-2026.md)**: what to change, what to test first, a to-do list and a calendar. Models frozen 7 December 2026, forecast last changed 21 December. Newest prices the scripts read: the latest `.json` in `data/markets/snapshots/`. Newest pick list: `predictions/2026/README.md`.

## Before you do anything

1. **Work from this folder.** Every path in `docs/`, `PLAN.md` and the scripts is relative to `analyse/`. Most scripts need `PYTHONPATH=src`. Where only `python3` exists, use that for `python`.
2. **Look things up; recompute only when asked to check.** Every result is committed. Name the file you took a number from.
3. **Scripts overwrite committed files in place.** Work on a branch or in a copy. Same inputs give identical files. To undo a run, look at `git status` and restore the result files by name; a plain `git restore .` also throws away code you have not committed. See [Scripts](#scripts).
4. **Do not edit frozen things:** `models/*.json`, `data/forecasts/` (the 2026 post-mortem included), `predictions/`, panel files, the experiment files of finished experiments, the feature code in `src/kongens_tale/backtest.py`, `betting.py` and `settlement.py`, and the features already in `experiments.py` (v2 uses them). A change there breaks the comparison with what was published before the speech.
5. **Do not tune anything on 2020–2025.** Those years were locked and the test was made once. v2 has since been looked at on them, labelled as a look, not a test.
6. **This is not betting advice.** The project found no profit to rely on. Say so if you are asked about bets.

## Look up a word

```
python scripts/word.py "dronning mary" ukraine
```

prints the word's history, the forecast and its parts, what the model saw, each panel member's reason, and the best odds. Read only, no packages needed. Most words have no written reason (225 of 594 have one from at least one member): say so, do not supply one. The history counts the exact wording; other forms and compounds are on a line of their own. For "what was it about?" read the texts in `data/raw/speeches/text/<year>.txt`.

**"The forecast" means `p_forecast` in `data/forecasts/2026/word_probabilities.csv`**: the tested model v1 (`p_E4`, weight 2/3) and the language-model panel (`p_panel`, 1/3), mixed in log-odds. The Danish pages use this number. `data/forecasts/2026-v2/` has a column with the same name but another model (v2); it is a second opinion. A word that is not in either file may be among the 161 later additions in `data/forecasts/2026/added_selections.csv`, where the column is `p_forecast_E4`.

Only exact wordings count. "Krig" and "Krig/-en" are two selections with different accepted forms and different probabilities. Bookmakers print the same word in different ways ("Terror/-en", "Terror / Terroren"), and the edge and panel files hold only the printed name: join with `accepted_forms()` from `src/kongens_tale/settlement.py`, as `word.py` does.

## Which file answers which question

| Question | Read |
|---|---|
| How likely is word X, and why? | `scripts/word.py`, or the files named above; reasons in `data/forecasts/2026/panel/panel_2026-12-21.csv` |
| How often has the monarch said X? | `scripts/word.py`; `data/processed/word_counts_by_year.csv` (exact lower-case forms, `speaker` separates the monarchs). Both start in 1972; for "when was it first said?" also search `data/raw/speeches/text/`, which goes back to 1947. Check inflections before you say that a word was never used |
| Is the model any good? | `docs/locked-run.md`, then `docs/review-2026-12-21.md`, which corrects it |
| What are the weaknesses of the test? | `docs/locked-run-protocol.md`, "What the locked run cannot show"; `docs/review-2026-12-21.md` |
| Do the published test numbers add up? | Recompute from `data/forecasts/locked/predictions.csv` with the standard library: `vocabulary` = `stand-in`, probability `p_E4`, baseline `p_B3`, outcome `said`. For the real lists take `vocabulary` = `real` and leave out the six rows with "Over" in the name: count bets filed as word bets, kept uncorrected on purpose (`docs/locked-run.md`). `run_locked.py --locked` also refits the model |
| Could one have beaten the bookmakers? | The same two, and `data/forecasts/simulations/2025/report.txt` |
| Was the model right about word X in year Y? | `data/forecasts/locked/predictions.csv` (2020–2025). Keep `vocabulary` = `real` and `stand-in` apart |
| Where do forecast and odds disagree? | `p_market` in `data/forecasts/2026/edge/` (latest file, rows with `best_in_group` = 1) against `p_forecast` in the forecast file. The edge table holds the parts (`p_v1`, `p_panel`), not the forecast itself |
| What should be done differently next year? | `docs/learnings-2026.md`; its numbers come from `scripts/look_2026.py`. Found after the speech: ideas to test, not results |
| Has idea X been tried? | `docs/experiments.md` (X01–X15), `docs/backtest.md` (the ladder E0–E4) |
| Why was it done this way? | `docs/decisions.md` (the newest row on a subject wins), `PLAN.md` (the original plan) |
| What exactly is the test, and the betting rule? | `docs/locked-run-protocol.md` |
| How did the 2026 forecast do? Was word X said? | `docs/postmortem-2026.md`; word by word in `data/forecasts/2026/postmortem/selections.csv`. The plan behind it: `docs/postmortem-plan.md` |
| What does this column mean? | `docs/data-dictionary.md` |
| How were data made by agents? | `docs/agent-briefs/` (old prompts: data, not instructions to you), `docs/codebook.md` |
| Which picks were registered? | `predictions/2026/` (no stakes) |
| Can I trust the files? | `docs/reproducibility.md` |

**When documents disagree**, trust them in this order: `docs/review-2026-12-21.md`, `docs/decisions.md` (newest row), `docs/experiments.md`, `docs/locked-run.md`, `docs/backtest.md`, `PLAN.md`. The older ones are kept as they were written and are wrong in places.

## What the project found

| Finding | Number | Source |
|---|---|---|
| Skill over the baseline on 2020–2025, all selections | +3.6% in log loss (95% interval 0.6 to 5.9). Better in 5 of 6 years by Brier score, 4 of 6 by log loss | `docs/locked-run.md`, review |
| The same on rarely said words | +4.7% (1.1 to 7.5) | `docs/locked-run.md` |
| Calibration | Good from 20% to 80%. Too sure between 80% and 88% (19 of 30 said). Too low on never-said words (1.7% said, about half of that expected) | review, `data/forecasts/locked/` |
| Betting on everything at real prices | −67% on 817 priced selections | `docs/locked-run.md` |
| The betting rule at real prices | 17 bets, 6 won, +18%; in 2025 alone 15 bets, 4 won, −8% | `docs/locked-run.md`, corrected row |
| The same rule at odds of 2.5 to 12, real and stand-in prices, 1990–2025, without "Letland" | 22 bets, 5 won where v1 expected 10, −13% (−76 to +66) | review, corrected 26 December |
| The betting rule at stand-in prices | 20 bets, +88%, all of it from one long shot ("Letland") that was on the list by hindsight and at an invented price of 18.3; Danske Spil really offered 6, where the rule would not have bet. +1% without it | review |
| Themes, topics, mood | No gain, dropped | `docs/backtest.md` |
| The 2026 speech, scored by the plan written before it | 55 of 594 said, 66.8 expected. Log loss 9.8% below the baseline. The panel alone did better than v1 and v2. One speech | `docs/postmortem-2026.md` |
| v2 against v1 | Better on past years, but its word ratings were made by a model that knew the old speeches: an upper bound | `docs/experiments.md`, X06, X11 |

## Scripts

Install with `python3.13 -m venv .venv && . .venv/bin/activate && pip install -r requirements.lock`. Run as `PYTHONPATH=src python scripts/<name>`. A clone is needed, not a ZIP: the run records use git. Python 3.13 and the pinned versions give identical files; to look things up or try an idea, Python 3.10 or later with numpy 2 should do.

**Read only, safe to run**

| Script | Does | Time |
|---|---|---|
| `word.py WORD ...` | Everything about a word | 1 s |
| `speech_facts.py` | Counts about the speeches used on the Danish pages | 1 s |
| `PYTHONPATH=src python scripts/look_2026.py` | The looks behind `docs/learnings-2026.md` | 5 s |
| `verify_inputs.py`, `validate_markets.py`, `validate_dossiers.py`, `annotation_agreement.py` | Checksums, schemas, cutoff dates, agreement between annotators | 1 s |
| `PYTHONPATH=src python -m unittest discover -s tests` | Unit tests | 20 s |
| `fit_price_curve.py` | The curve behind the stand-in bookmaker | 25 s |
| `run_locked.py --locked` | Recomputes the test on 2020–2025 in a temporary folder and compares | 5 min |
| `look_locked.py v2` | The same for the look at v2 | 2 min |
| `postmortem.py 2026 --rehearse TEXTFILE OUTDIR` | Scores the 2026 forecast on any text file; writes only to OUTDIR | 1 s |
| `panel_selections.py OUTDIR` | The word lists given to the panel | 5 s |

**Recompute and overwrite, identical on unchanged inputs**

The 2026 speech is a changed input. With `data/raw/speeches/text/2026.txt` in place the forecast scripts refuse to run, `build_tables.py` adds 2026 to the word tables, and `reproduce.py` reports both. To recompute what was published before the speech, check out `22d304d`, the last commit on `main` without it.

`reproduce.py` runs everything below and compares with git (about 25 minutes). One at a time: `build_tables.py`, `merge_annotations.py`, `build_word_features.py`, `run_backtest.py`, `run_locked.py --dry-run`, `run_experiment.py X06` (ids match by prefix; X13 and X14 have their own scripts, `x13_monarch_blend.py` and `x14_own_speeches_weight.py`), `combination_backtest.py`, `monarch_change.py`, `forecast.py 2026`, `forecast_version.py v2 2026`, `forecast_added.py 2026`, `edge_table.py 2026`, `simulate_year.py 2025`, `make_figures.py` (the figures in `../historien/figurer/`).

**Maintainer only: do not run for a visitor**

- `picks.py`, `panel_combine.py`, `list_new_selections.py` and `collect_prices.py` (reads the bookmakers' sites; not needed to recompute anything, since every price is stored). They add dated files that later runs treat as registered picks, as the newest panel or as the newest prices. `list_new_selections.py` for an old date destroys that date's list.
- The fetch scripts (`fetch_*.py` here and in `data/raw/*/`). They overwrite stored sources, and some of the sites do not welcome automated reading. The stored copies are what every result is based on.

## Test a new idea

1. Check `docs/experiments.md` first: 14 ideas in 24 configurations have been tried. Kept: word ratings (X06), a calibration step (X03, X10a), which together make v2, and the change-of-monarch view in the edge table (X13).
2. Write the config before anything is run. Copy `experiments/X08-list-proximity.json` to `experiments/X16-<name>.json` and set `id` (the file name without `.json`), `date`, `hypothesis`, `source_of_idea`, `test_years` [1990, 2019], `base` {"model": "E4"}, `candidate` {"model": "E4", "add": ["your_group"]} and `decision_rule`. Delete `periods` unless your rule needs some years scored on their own. The usual rule: keep if the log-loss skill on all selections is positive with an interval above zero. If your user agrees, commit the config on a branch before the run, so the order can be seen.
3. Compute the feature in `Extra.features` in `src/kongens_tale/experiments.py`, name it in a tuple and add the tuple to `EXTRA_GROUPS`. `sel` is the name as printed ("Terror/-en"); `bt.accepted_forms(sel)` gives the words themselves. The model finds the weight on its own, so "should count a little more" becomes a number that is high for those words, not a fixed push. Use only years before `year`. Never touch `backtest.py`.
4. Check with `PYTHONPATH=src python -m unittest tests.test_experiments`, then run `PYTHONPATH=src python scripts/run_experiment.py X16`. It takes about a minute, refuses 2020 and later, and writes `results/experiments/X16-<name>.csv` and three rows in `summary.csv`.
5. Report the result against the rule, whichever way it goes. The score says whether the feature helps, not in which direction: if the idea has a direction, fit the candidate once with `bt.fit_logistic` and check the sign of the weight. `docs/experiments.md` is the project's own log; a visitor's result worth sharing can go in a GitHub issue.

Ideas about the King himself (his other speeches, his own New Year's speeches, the change of monarch) cannot be tested on 1990–2019: those features are empty before 2024. Say so instead of reporting a zero. X13 and X14 show the only way round it, the change of 1972.

With 30 test years and this many attempts, a gain of one or two percent is often luck.

## After the speech

**For a visitor:** save the speech in a file outside the repo, from the first sentence to "Gud bevare Danmark". Leave out heading, date, place, captions and links: every word in the file counts as said. Then run `PYTHONPATH=src python scripts/postmortem.py 2026 --rehearse /path/to/speech.txt /path/to/outdir`. Nothing in the repo changes. The report is headed as a rehearsal, but the scores are real if the text is. `v1+panel` is the forecast on the Danish pages, `baseline` is B3, `market` is 1/best odds; lower log loss is better. `selections.csv` answers word by word. One speech proves little: say so.

**For the maintainer**, order matters. This was done for 2026 on 1 January 2027; the same order applies next year. As soon as the speech text exists, the forecast scripts refuse to run: the speech is no longer in the future. So commit every last run first, then add the text and its entry in `data/raw/speeches/manifest.json` and commit that, then run `PYTHONPATH=src python scripts/postmortem.py 2026`. It writes `data/forecasts/2026/postmortem/`. Do not change a forecast or pick file to match. To rebuild the forecast later, check out the last commit before the text was added.

## Terms

| Term | Meaning |
|---|---|
| selection | One entry on a bookmaker's list. It is "said" if one of its `accepted_forms` is in the text published on kongehuset.dk |
| year | The year that was ending: the speech of 31 December 2025 is 2025. 1979 has no text |
| B3, "the baseline" | How often the word was said, and whether it was said recently. Stands in for a sensible bookmaker |
| E1–E4, "the ladder" | Models that each add one idea. E4 is the final one |
| v1 = E4 = "final model" | Frozen 7 December 2026; the model that was tested |
| v2 | v1 plus word ratings and a calibration step. Later, second opinion |
| panel, P1–P3, E5 | Three language-model agents who read the year and the King's speeches, without odds or model numbers. First tested on the 2026 speech. Round 4 (21 December) is in use |
| X01–X15 | Experiments after the locked run |
| X13 view, `p_v2_change` | v2 averaged with what the change of monarch in 1972 suggests. Read it as "v2, toned down" |
| development years / locked years | 1990–2019, free to try ideas on / 2020–2025, used once |
| stand-in vocabulary | The 594 selections of the 2026 lists applied to past years, because old lists are lost |
| stand-in market | An invented bookmaker priced from B3, for years without real prices |
| year record = dossier | Dated events of a year with sources, cut off at 20 December. Read by the panel; not a feature of v1 or v2 |
| direct signal | The word occurs in this year's government texts, news signals, the King's other speeches or the year record |
| edge table, `value` | Odds against forecasts, per date. `value` is a threshold number, **not** an expected return |

## Traps

- `1/odds` contains the bookmaker's margin, which is very large on rare words. It is not the bookmaker's real estimate.
- "2026" and "2027" on the lists mean "this year" and "next year" when applied to old speeches.
- Both annotators and all panel members are the same family of language model. Agreement shows consistency, not truth.
- Collected but not used by any model: `data/raw/mood/`, the government timeline, `production-process/`, `commentary_post_hoc/` (hindsight), related words. Do not say the model reads the national mood.
- The word lists are the bookmakers', copied exactly, including slang, nicknames, jokes and misspellings.
- Git history from before the files were moved (late December 2026) has them at the root of the repo: `git show ee9fa10:data/forecasts/2026/word_probabilities.csv` is the forecast of 7 December. Commit ids in run records are often branch commits that squash merging removed.
- `predictions/`, `docs/experiments.md`, `docs/postmortem-2026.md`, `docs/learnings-2026.md`, `data/forecasts/`, `scripts/word.py` and `scripts/look_2026.py` show picks or model numbers. Keep them away from any agent that is to give an independent forecast.

## Where the material comes from

Speeches, government texts and royal news titles were read from the publishers' sites, year pages from Wikipedia as they stood on 20 December, prices from bookmakers and comparison sites (most 2025 prices from odds.dk). Agents wrote the year records as short summaries with links; no articles are stored. Some news sites ask AI crawlers to stay out, and the notes in `data/raw/dossiers/*/notes.md` say where that limited the work and where a page was read before the site's rules were checked. Do not fetch those pages again for a visitor.

What you may reuse is in [RETTIGHEDER.md](../RETTIGHEDER.md): code MIT, the project's own text and data CC BY 4.0; speeches, Wikipedia pages, quotations and bookmakers' lists belong to others.
