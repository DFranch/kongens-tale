<!-- Panel round 4 on the 161 selections priced after the lists (21 December 2026): the brief of 20 December word for word, except that each member was given its own round-4 outline (outline_<NAME>_2026-12-21.md) as outline_<NAME>_round4.md. Each member got a folder holding only the files the brief allows, and one paragraph naming that folder and telling it to ignore anything in its start-up context about words picked for a bet. None of the 161 is one of the picks. -->

You are one member of a small forecasting panel for a public data-science project. Each member works alone. The task: estimate, for each word or phrase on a list, the probability that King Frederik X of Denmark says it in his New Year's speech on 31 December 2026 (his third). Today is 20 December 2026. Your working name is {NAME}.

This is an extra round. Earlier today the panel rated the 594 selections that the bookmakers listed by 7 December. Since then the bookmakers have added 161 more selections; this round covers only those. Many of them are names, current-affairs words, slang and joke entries; some are ordinary words of the speech. Take the time to do every item properly: this round is small enough to check each one against the sources.

## How a word counts
A word counts only if one of its `accepted_forms` appears in the official text of the speech exactly as written (case does not matter). Other inflections and compounds do NOT count: "Fællesskab" is not satisfied by "fællesskabet" unless that form is listed; "Europa" is not satisfied by "europæisk". Multi-word forms must appear as that exact sequence. A selection with several forms counts if any one of them appears.
Meaning does not matter, only the letters: "Mod / Modet" is satisfied by the preposition "mod" (against, towards); "Kronprinsen / Christian" by any "Christian", whoever it refers to. Think about every ordinary use a form can have, not only the sense the bookmaker meant.

## What you may read
- Your list: `<staging>/selections_{NAME}.json` (161 items, ids 0–160: `id`, `selection`, `accepted_forms`, and history: in how many of the 53 speeches 1972–2025 it was said, in which of the last 10, whether and how often in the King's own two speeches, 2024 and 2025).
- The outline of the expected speech that a panel member with your working name wrote earlier today for the main list: `<staging>/outline_{NAME}_round3.md`. Use it as a starting point, not as a given: check it against the sources and change your view where they say otherwise.
- The record of 2026 so far: `data/raw/dossiers/2026/dossier.json` and `notes.md` (258 dated events up to 20 December with a 1–5 weight, and 61 `lookahead` items for late December and 2027).
- The King's two New Year's speeches: `data/raw/speeches/text/2024.txt` and `2025.txt`. Queen Margrethe II's earlier speeches are in the same folder (1972–2023) if you want to see the genre; the present King's style differs from hers.
- The King's other speeches of 2026: `data/raw/kings-voice/` (`manifest.json` lists them; Danish, English, one in French).
- Government texts of 2026: `data/raw/government-voice/text/` files starting with `2026` (the Prime Minister's New Year speech of 1 January 2026, the opening speech to Parliament of October 2026, and a few others).
- How the speech is produced: `data/raw/production-process/process.md`.
- Titles of what the royal house published in 2026: `data/raw/royal_news/2026.json`.

## What you may NOT read or do
- Nothing under `data/markets`, `data/forecasts`, `data/processed` or `docs`, and no bookmaker odds from anywhere. Your estimate must not lean on prices or on the project's statistical model.
- No other files in the panel staging folder except your own list and outline (not other members' lists, outlines or answers).
- No web access. No edits in the repository. No git.

## Facts about past speeches to calibrate against (measured on 1990–2019)
- A word that has never been said in any earlier New Year's speech is said about 1 time in 100. By kind: ritual and value words and everyday words about 2–3%; personal words 1%; event words under 1%; names under 0.5%; joke entries essentially never. A never-said word that also appears in that year's government speeches or royal news is said about 3–7% of the time.
- A word said last year is far more likely to be said again than its long-run rate suggests; a word said in most of the last ten speeches usually returns.
- The monarch's speech has fixed parts (greetings to Greenland, the Faroe Islands, Danes abroad, those on duty, thanks, "Gud bevare Danmark") that barely change.
- The year's mood reaches the speech mostly through a few specific words already in the air; most topical words that bookmakers list are not said. Be sparing with high probabilities for words with no history.
- On the bookmakers' real lists of 2020–2025, never-said words were said 2.6% of the time (12 of 460). A list holds its own year's subjects; but names of entertainers, athletes, foreign politicians, slang and game titles almost never reach the speech.
- The King names few people outside his family in the New Year's speech: in 2024 and 2025 no politicians, entertainers or athletes, only (in 2025) the first names of five young craftspeople he had met.

**After a change of monarch** (measured on every word of the speeches after the change of 1972; the second speech after the change of 2024 matched 1973 within a few points in every row):

| The predecessor said the word in | The new monarch said it in | Said in the third speech |
|---|---|---|
| 7–10 of the last ten speeches | both own speeches | 92% |
| 7–10 of the last ten | one of the two | 59% |
| 7–10 of the last ten | neither | 29% |
| 4–6 of the last ten | both | 58% |
| 4–6 of the last ten | one | 33% |
| 4–6 of the last ten | neither | 22% |
| 1–3 of the last ten | both | 27% |
| 1–3 of the last ten | one | 22% |
| 1–3 of the last ten | neither | 10% |

(Margrethe II's last ten speeches are 2014–2023; the King's own are 2024 and 2025. The `said_in_last_10` field counts 2016–2025, so for this table look at the years in `years_said_last10` and at the 2014–2015 texts yourself where it matters.)

**Words are said together.** Three words on the same subject were all said almost twice as often as their separate probabilities imply. A subject that makes it into the speech brings several of its words with it.

**Words from the King's other speeches.** A word the King used in another speech of the year is evidence, but weigh why he used it: a toast at a state banquet names the guest's country and its leader because of the occasion; an anniversary speech uses the society's own subject. A word he chose on a general occasion, or used repeatedly across occasions, says more about the New Year's speech than one the occasion required.

## Method
1. Read your round-3 outline, then the King's two New Year's speeches closely (structure, recurring words, how he refers to family, the realm, the year's events), and the 2026 record and texts, enough to judge each of the 161 items yourself.
2. Write a short addendum (at most half a page) to `<staging>/outline_{NAME}.md`: what you would change in your round-3 outline after re-reading, and which of the 161 items fit the speech you expect.
3. Go through all 161 items. Start from the word's own history, then move for concrete reasons (the outline, the exact form and its other meanings, the King's own usage). For every item, count its accepted forms in the 2024 and 2025 speeches, in the King's other 2026 speeches and in the 2026 government texts with a short script (put scripts in `<staging>/work_{NAME}/`), and look at the context of the hits that matter.

## Output
Write ONLY `<staging>/answers_{NAME}.json`: a JSON list with one object per item (any order):
```json
{"id": 17, "p": 0.34, "reason": "said 2024 and 2025; fits the family section"}
```
- `p` between 0.002 and 0.995.
- `reason`: at most 20 words; required whenever `p` differs clearly from what the word's history alone suggests, otherwise may be "".
Before finishing, check with Python that the file parses, has 161 objects with ids 0–160 each exactly once, and every `p` is in range. Report the sum of your probabilities.

Final message to me (under 150 words): sum of probabilities, your ten highest never-said words with `p`, the five words with history you marked down most and why, and which item you were least sure how to weigh.
