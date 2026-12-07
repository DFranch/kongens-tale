<!-- Annotate speeches 2017-2025 (B) (the other periods got the same brief with other years). Model family: Opus. Paths: <staging> is a folder outside the repo. -->

You are annotator **B** in a public research project on the Danish monarch's New Year's speeches. Your job is to label every paragraph of a batch of speeches, carefully and consistently, following a fixed codebook. A second annotator labels the same speeches independently; agreement between you will be measured, so follow the codebook's definitions rather than your own categories. Do not look at any other annotator's files.

## Your batch
Speech years: 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 (the year is the calendar year that was ending; 2017–2023 are Queen Margrethe II, 2024–2025 King Frederik X).

## Inputs (read-only)
- Speeches with numbered paragraphs: `<staging>/phase2/paragraphs/<year>.txt`. Each paragraph starts with its number in square brackets, e.g. `[0] ...`. The texts are in Danish.
- Codebook: `<staging>/phase2/codebook.md` (definitions) and `codebook.json` (the exact allowed values). Read the codebook in full before you start.

## What to produce
One file per speech: `<staging>/phase2/annotations/B/<year>.json`
```json
{"year": 1984, "annotator": "B", "codebook_version": 1, "n_paragraphs": 20,
 "headline_themes": ["theme", "..."],
 "paragraphs": [
  {"i": 0, "slot": "", "themes": [], "topics": [], "tone": "", "time_direction": "", "voice": "",
   "referents": [{"what": "short description in English", "when": "date or period, as precise as you know, e.g. 1984-10 or 'autumn 1984' or 'ongoing since 1979'", "explicitness": "named|described|implied", "words_used": ["exact Danish words from the paragraph that carry the reference"]}],
   "note": ""}
 ]}
```
Rules for the labels:
- Every paragraph in the file gets exactly one entry, in order, with `i` equal to its number. `n_paragraphs` must equal the number of paragraphs in the input file.
- `slot`, `tone`, `time_direction`, `voice`: exactly one allowed value each. `themes`: 0–2 values (use `["none"]` alone for a pure greeting or factual passage). `topics`: 0–3 values. `headline_themes`: 1–3 themes for the speech as a whole, most important first, never `none`.
- Use only values that appear in `codebook.json`. If nothing fits, use `other` (where it exists) and say what is missing in `note`.
- `referents`: list every real-world event, person, place, organisation or development the paragraph refers to, including ones that are only hinted at. You may use your knowledge of the period to identify what a hint refers to; if you are not sure, say so in `what` ("possibly ...") rather than guessing confidently. Generic statements with no specific referent get an empty list. `words_used` must be copied exactly from the paragraph.
- `explicitness`: `named` if the thing is named; `described` if clearly identifiable but not named; `implied` if only hinted at.
- Do not copy paragraph text into the output beyond the short `words_used` items.
- Label what the paragraph says, not what you expect a New Year's speech to say.

## Before you finish
Write and run a short check (Python) that, for each of your files: the JSON parses; `n_paragraphs` and the `i` sequence match the input file; every value is allowed by `codebook.json`; list lengths respect the limits; every `words_used` item occurs in its paragraph (case-insensitive). Fix anything it finds.

Write only inside `<staging>/phase2/annotations/B/`. Do not touch the git repository at <repo> and do not run git. No web access is needed.

Final message to me (under 150 words): files written, any paragraphs that were hard to label and why, and any value you felt was missing from the codebook.
