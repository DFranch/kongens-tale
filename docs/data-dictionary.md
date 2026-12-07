# Data dictionary

Every table and file the project produces is described here. Add an entry in the same pull request that adds the data.

## `data/markets/` (Phase 0)

One JSON file per bookmaker (`danske-spil.json`, `bet25.json`), plus `other-bookmakers.json` which holds a list under `bookmakers`. Check them with `python scripts/validate_markets.py`.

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
