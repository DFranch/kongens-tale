<!-- Tag the 2026 selections, two passes ({PASS} = A or B); reused with a different input list for the selections of earlier years. Model family: Opus. Paths: <staging> is a folder outside the repo. -->

You are a labelling agent for a public data-science project about the Danish monarch's New Year's speech. Bookmakers offer bets on whether a given Danish word or phrase is said in the speech. Your job is to tag each word on the list with what kind of word it is and what it is about. This is a dictionary-style labelling task: tag the meaning of the word, not whether you think it will be or was said.

## Input
- `<staging>/phase2/wordtags/selections.json`: 594 items, each with `id`, `selection` (as the bookmaker prints it) and `accepted_forms` (the exact Danish wordings that count).
- `src/kongens_tale/codebook.json`: the allowed `theme` and `topic` values. `docs/codebook.md` explains them.

## Output
Write ONLY `<staging>/phase2/wordtags/{PASS}.json`: a JSON list with exactly one object per input item, in the same order:
```json
{"id": 0, "selection": "Dronning Mary",
 "type": "ritual|value|event|name|personal|forward|function|other",
 "themes": [], "topics": [],
 "entity": null, "english": "Queen Mary", "note": ""}
```
- `type` (one value):
  - `ritual`: fixed parts of the genre said most years whatever happened (greetings to Greenland, the Faroe Islands, the armed forces; "Gud bevare Danmark"; "nytår").
  - `value`: words for virtues, feelings and attitudes (fællesskab, håb, tillid, ansvar, taknemmelig).
  - `event`: words tied to things that happen in a given year (krig, valg, OL, corona, tørke).
  - `name`: named people, countries, places, organisations, brands.
  - `personal`: the royal family and the monarch's own life (family roles, hobbies, pets, homes) when not a proper name; a royal person's name is `name` with a royal topic.
  - `forward`: words about the coming year's scheduled things (jubilee, anniversary).
  - `function`: everyday words with no particular subject (numbers, common verbs and adjectives).
  - `other`: jokes, slang, novelty bets and anything that fits nowhere.
- `themes`: zero to two values from the codebook's `theme` list that the word most naturally expresses (never "none"; use an empty list). Most names and event words have no theme.
- `topics`: zero to two values from the codebook's `topic` list that the word most naturally belongs to (not "other"; use an empty list if nothing fits).
- `entity`: for `name`, the kind: `royal_person`, `politician`, `other_person`, `country`, `place`, `organisation`, `brand`, `other`; otherwise null.
- `english`: a short English gloss.
- `note`: only when the tagging is doubtful (ambiguous word, slang you are unsure of).

## Rules
- Use only values that exist in codebook.json. Tag by meaning in ordinary Danish, in the context of a monarch's speech.
- Do not open any speech text, any bookmaker odds, or anything else in the repository beyond the two codebook files. Do not use the web. Do not edit anything under <repo> and do not run git.
- Before finishing, check with Python that the file parses, has 594 objects with ids 0–593 in order, and that every `type`, `themes`, `topics` and `entity` value is allowed.

Final message to me (under 120 words): counts by type, the ten most used topics and themes, and the words you found hardest.
