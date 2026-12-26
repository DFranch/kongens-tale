# Agent guide to the analysis

You are in the technical part of `kongens-tale`: plan, data, code, results and logs of a project that gives every word on the bookmakers' lists a probability of being said in King Frederik X's New Year's speech on 31 December 2026. This file is written for AI coding agents. People should start at the [front page](../README.md) (Danish).

**Status, 26 December 2026.** Models frozen 7 December. Forecast last changed 21 December. One more price collection and pick list are due 27 December. The speech has not been given; nothing has been scored on 2026.

## Before you do anything

1. **Work from this folder.** Every path in `docs/`, `PLAN.md` and the scripts is relative to `analyse/`. Most scripts need `PYTHONPATH=src`.
2. **Look things up; do not recompute.** Every result is committed. Name the file you took a number from.
3. **Scripts overwrite committed files in place.** Work on a branch or in a copy. Same inputs give identical files; `git restore .` undoes a run. See [Scripts](#scripts).
4. **Do not edit frozen things:** `models/*.json`, `data/forecasts/`, `predictions/`, panel files, the experiment files of finished experiments, and the feature code in `src/kongens_tale/backtest.py`, `betting.py` and `settlement.py`. A change there breaks the comparison with what was published before the speech.
5. **Do not tune anything on 2020–2025.** Those years were locked and have been used once.
6. **This is not betting advice.** The project found no profit to rely on. Say so if you are asked about bets.

## Look up a word

```
python scripts/word.py "dronning mary" ukraine
```

prints the word's history, the forecast and its parts, each panel member's reason, and the best odds. Read only, no packages needed.

**"The forecast" means `p_forecast` in `data/forecasts/2026/word_probabilities.csv`**: the tested model v1 (`p_E4`, weight 2/3) and the language-model panel (`p_panel`, 1/3), mixed in log-odds. The Danish pages use this number. `data/forecasts/2026-v2/` has a column with the same name but another model (v2); it is a second opinion. A word that is not in either file may be among the 161 later additions in `data/forecasts/2026/added_selections.csv`.

Only exact wordings count. "Krig" and "Krig/-en" are two selections with different accepted forms and different probabilities. Join files on `accepted_forms`, not on the printed name.

## Which file answers which question

| Question | Read |
|---|---|
| How likely is word X, and why? | `scripts/word.py`, or the files named above; reasons in `data/forecasts/2026/panel/panel_2026-12-21.csv` |
| How often has the monarch said X? | `data/processed/word_counts_by_year.csv` (exact lower-case forms; add up the forms you want), texts in `data/raw/speeches/text/` |
| Is the model any good? | `docs/locked-run.md`, then `docs/review-2026-12-21.md`, which corrects it |
| Could one have beaten the bookmakers? | The same two, and `data/forecasts/simulations/2025/report.txt` |
| Was the model right about word X in year Y? | `data/forecasts/locked/predictions.csv` (2020–2025). Keep `vocabulary` = `real` and `stand-in` apart |
| Where do forecast and odds disagree? | `data/forecasts/2026/edge/` (latest file, rows with `best_in_group` = 1) |
| Has idea X been tried? | `docs/experiments.md` (X01–X15), `docs/backtest.md` (the ladder E0–E4) |
| Why was it done this way? | `docs/decisions.md` (the newest row on a subject wins), `PLAN.md` (the original plan) |
| What exactly is the test, and the betting rule? | `docs/locked-run-protocol.md` |
| What will be scored after the speech? | `docs/postmortem-plan.md` |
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
| The betting rule at stand-in prices | 20 bets, +88%, all of it from one long shot that was hindsight ("Letland"); +1% without it | review |
| Themes, topics, mood | No gain, dropped | `docs/backtest.md` |
| v2 against v1 | Better on past years, but its word ratings were made by a model that knew the old speeches: an upper bound | `docs/experiments.md`, X06, X11 |

## Scripts

Install with `python3.13 -m venv .venv && . .venv/bin/activate && pip install -r requirements.lock`. Run as `PYTHONPATH=src python scripts/<name>`. A clone is needed, not a ZIP: the run records use git.

**Read only, safe to run**

| Script | Does | Time |
|---|---|---|
| `word.py WORD ...` | Everything about a word | 1 s |
| `speech_facts.py` | Counts about the speeches used on the Danish pages | 1 s |
| `verify_inputs.py`, `validate_markets.py`, `validate_dossiers.py`, `annotation_agreement.py` | Checksums, schemas, cutoff dates, agreement between annotators | 1 s |
| `python -m unittest discover -s tests` | Unit tests | 20 s |
| `fit_price_curve.py` | The curve behind the stand-in bookmaker | 25 s |
| `run_locked.py --locked` | Recomputes the test on 2020–2025 in a temporary folder and compares | 5 min |
| `look_locked.py v2` | The same for the look at v2 | 2 min |
| `postmortem.py YEAR --rehearse TEXT OUTDIR` | Tries the scoring on any text, outside the repo | 1 s |
| `panel_selections.py OUTDIR` | The word lists given to the panel | 5 s |

**Recompute and overwrite, identical on unchanged inputs**

`reproduce.py` runs everything below and compares with git (about 25 minutes). One at a time: `build_tables.py`, `merge_annotations.py`, `build_word_features.py`, `run_backtest.py`, `run_locked.py --dry-run`, `run_experiment.py X06` (ids match by prefix; X13 and X14 have their own scripts, `x13_monarch_blend.py` and `x14_own_speeches_weight.py`), `combination_backtest.py`, `monarch_change.py`, `forecast.py 2026`, `forecast_version.py v2 2026`, `forecast_added.py 2026`, `edge_table.py 2026`, `simulate_year.py 2025`, `make_figures.py` (the figures in `../historien/figurer/`).

**Maintainer only: do not run for a visitor**

- `picks.py`, `panel_combine.py`, `list_new_selections.py`, and any script that collects prices. They add dated files that later runs treat as registered picks, as the newest panel or as the newest prices. `list_new_selections.py` for an old date destroys that date's list.
- The fetch scripts (`fetch_*.py` here and in `data/raw/*/`). They overwrite stored sources, and some of the sites do not welcome automated reading. The stored copies are what every result is based on.

## Test a new idea

1. Write `experiments/X16-<name>.json` first, with the fields of the existing files: `hypothesis`, `source_of_idea`, `decision_rule`. The rule is written before the run and says when the idea is kept.
2. Put new features in `src/kongens_tale/experiments.py`, never in `backtest.py`.
3. Run `PYTHONPATH=src python scripts/run_experiment.py X16`. It tests on 1990–2019 and refuses 2020 and later.
4. Report the result against the rule, whichever way it goes. The 14 ideas tried so far, in 24 configurations, are in `docs/experiments.md`; three were kept.

With 30 test years and this many attempts, a gain of one or two percent is often luck.

## After the speech

Order matters. As soon as `data/raw/speeches/text/2026.txt` exists, the forecast scripts refuse to run and `tests/test_forecast.py` fails: the speech is no longer in the future. So commit every last run first, then add the text and its entry in `data/raw/speeches/manifest.json`, then run `PYTHONPATH=src python scripts/postmortem.py 2026`. It writes `data/forecasts/2026/postmortem/`. Do not change a forecast or pick file to match. To rebuild the forecast later, check out the last commit before the text was added.

## Terms

| Term | Meaning |
|---|---|
| selection | One entry on a bookmaker's list. It is "said" if one of its `accepted_forms` is in the text published on kongehuset.dk |
| year | The year that was ending: the speech of 31 December 2025 is 2025. 1979 has no text |
| B3, "the baseline" | How often the word was said, and whether it was said recently. Stands in for a sensible bookmaker |
| E1–E4, "the ladder" | Models that each add one idea. E4 is the final one |
| v1 = E4 = "final model" | Frozen 7 December 2026; the model that was tested |
| v2 | v1 plus word ratings and a calibration step. Later, second opinion |
| panel, P1–P3, E5 | Three language-model agents who read the year and the King's speeches, without odds or model numbers. Never tested before 2026. Round 4 (21 December) is in use |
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
- Git history before 26 December 2026 has these files at the root of the repo: `git show ee9fa10:data/forecasts/2026/word_probabilities.csv` is the forecast of 7 December. Commit ids in run records are often branch commits that squash merging removed.
- `predictions/`, `docs/experiments.md`, `data/forecasts/` and `scripts/word.py` show picks or model numbers. Keep them away from any agent that is to give an independent forecast.

## Where the material comes from

Speeches, government texts and royal news titles were read from the publishers' sites, year pages from Wikipedia as they stood on 20 December, prices from bookmakers and comparison sites (most 2025 prices from odds.dk). Agents wrote the year records as short summaries with links; no articles are stored. Some news sites ask AI crawlers to stay out, and the notes in `data/raw/dossiers/*/notes.md` say where that limited the work and where a page was read before the site's rules were checked. Do not fetch those pages again for a visitor.

What you may reuse is in [RETTIGHEDER.md](../RETTIGHEDER.md): code MIT, the project's own text and data CC BY 4.0; speeches, Wikipedia pages, quotations and bookmakers' lists belong to others.
