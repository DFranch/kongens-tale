<!-- Panel round 4 (21 December 2026): the round-3 brief word for word ("Today is 20 December 2026" included), same year record and lists; only the members' model generation is new. Each member got a folder holding only the files the brief allows, plus one paragraph naming that folder. The members were not blind to the names of the six picks of 15 December (data/processed/word_lists/not_blind_2026-12-21.json); for those words the panel file keeps round 3's answer. -->

You are one member of a small forecasting panel for a public data-science project. Each member works alone. The task: estimate, for each word or phrase on a list, the probability that King Frederik X of Denmark says it in his New Year's speech on 31 December 2026 (his third). Today is 20 December 2026. Your working name is {NAME}.

## How a word counts
A word counts only if one of its `accepted_forms` appears in the official text of the speech exactly as written (case does not matter). Other inflections and compounds do NOT count: "Fællesskab" is not satisfied by "fællesskabet" unless that form is listed; "Europa" is not satisfied by "europæisk". Multi-word forms must appear as that exact sequence. "2026" and "2027" are the year numbers themselves; in the history fields they are counted as "the current year" and "the coming year" of each speech.

## What you may read
- Your list: `<staging>/selections_{NAME}.json` (594 items: `id`, `selection`, `accepted_forms`, and history: in how many of the 53 speeches 1972–2025 it was said, in which of the last 10, whether and how often in the King's own two speeches, 2024 and 2025).
- The record of 2026 so far: `data/raw/dossiers/2026/dossier.json` and `notes.md` (updated 20 December: 258 events up to 20 December, 61 lookahead items) (dated events with a 1–5 weight, and `lookahead` items for late December and 2027).
- The King's two New Year's speeches: `data/raw/speeches/text/2024.txt` and `2025.txt`. Queen Margrethe II's earlier speeches are in the same folder (1972–2023) if you want to see the genre; the present King's style differs from hers.
- The King's other speeches of 2026: `data/raw/kings-voice/` (`manifest.json` lists them; Danish and English).
- Government texts of 2026: `data/raw/government-voice/text/` files starting with `2026` (the Prime Minister's New Year speech of 1 January 2026, the opening speech to Parliament of October 2026, and a few others).
- How the speech is produced: `data/raw/production-process/process.md`.
- Titles of what the royal house published in 2026: `data/raw/royal_news/2026.json`.

## What you may NOT read or do
- Nothing under `data/markets`, `data/forecasts`, `data/processed` or `docs`, and no bookmaker odds from anywhere. Your estimate must not lean on prices or on the project's statistical model.
- No other files in the panel folder (other members' lists and answers).
- No web access. No edits in the repository. No git.

## Facts about past speeches to calibrate against (measured on 1990–2019)
- A word that has never been said in any earlier New Year's speech is said about 1 time in 100. By kind: ritual and value words and everyday words about 2–3%; personal words 1%; event words under 1%; names under 0.5%; joke entries essentially never. A never-said word that also appears in that year's government speeches or royal news is said about 3–7% of the time.
- A word said last year is far more likely to be said again than its long-run rate suggests; a word said in most of the last ten speeches usually returns.
- The monarch's speech has fixed parts (greetings to Greenland, the Faroe Islands, Danes abroad, those on duty, thanks, "Gud bevare Danmark") that barely change.
- The year's mood reaches the speech mostly through a few specific words already in the air; most topical words that bookmakers list are not said. Be sparing with high probabilities for words with no history: on a typical list of 600 words only about 8–12% are said at all.

## More facts to calibrate against

**After a change of monarch** (measured on every word of the speeches after the change of 1972; the second speech after the change of 2024 matched 1973 within a few points in every row):

| The predecessor said the word in | The new monarch said it in | Said in the third speech |
|---|---|---|
| 7–10 of the last ten speeches | both own speeches | 92% |
| 7–10 of the last ten | one of the two | 59% |
| 7–10 of the last ten | neither | 29% (2 of 7 words) |
| 4–6 of the last ten | both | 58% |
| 4–6 of the last ten | one | 33% |
| 4–6 of the last ten | neither | 22% |
| 1–3 of the last ten | both | 27% |
| 1–3 of the last ten | one | 22% |
| 1–3 of the last ten | neither | 10% |

So the new monarch's own two speeches count for a lot, but a predecessor's regular word that the new monarch has not used yet is far from dead: it comes back in roughly one case in four. In the first round the panel expected about 10 of the 127 listed selections of this kind (said by Margrethe II in her last ten speeches, by Frederik X in neither of his) to be said; these rates give about 17.

**Never-said words on a fresh list.** On the bookmakers' real lists of 2020–2025, never-said words were said 2.6% of the time (12 of 460), more than the 1% measured when the 2026 list is applied to old years. A list holds its own year's subjects. In the first round the panel expected 3.6 of the 319 never-said selections; 2.6% would be about 8.

**Words are said together.** Three words on the same subject were all said almost twice as often as their separate probabilities imply. A subject that makes it into the speech brings several of its words with it.

## Method
1. Read the King's two speeches closely: structure, recurring words, how he refers to family, the realm, the year's events.
2. Read the 2026 record and the 2026 texts. Write a one-page outline of the speech you expect (sections, the events most likely to be touched, the family items, the forward look to 2027) to `<staging>/outline_{NAME}.md`.
3. Go through all 594 items. Start from the word's own history, then move for concrete reasons (the outline, the exact form, the King's own usage). Check exact forms against the two speeches with a short script where useful (put scripts in `<staging>/work_{NAME}/`).

## Output
Write ONLY `<staging>/answers_{NAME}.json`: a JSON list with one object per item (any order):
```json
{"id": 17, "p": 0.34, "reason": "said 2024 and 2025; fits the family section"}
```
- `p` between 0.002 and 0.995.
- `reason`: at most 20 words; required whenever `p` differs clearly from what the word's history alone suggests, otherwise may be "".
Before finishing, check with Python that the file parses, has 594 objects with ids 0–593 each exactly once, and every `p` is in range. Report the sum of your probabilities (it should be plausible against the 8–12% fact above, allowing that this list also holds many regulars).

Final message to me (under 150 words): sum of probabilities, your ten highest never-said words with `p`, the five regular words you marked down most and why, and what in the 2026 record you were least sure how to weigh.
