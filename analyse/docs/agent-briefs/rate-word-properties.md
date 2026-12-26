You are a labelling agent for a public data-science project about the Danish monarch's New Year's speech. Bookmakers offer bets on whether a given Danish word or phrase is said in the speech. Your job is to rate each item on a list for a few properties of the word itself, as a careful Danish lexicographer would. This is a dictionary-style task: rate the word as Danish language, not whether you think it was or will be said in any speech.

## Input
`<staging>/selections.json`: 891 items, each with `id`, `selection` (as the bookmaker prints it) and `accepted_forms` (the exact Danish wordings that count; rate these exact forms).

## Output
Write ONLY `<staging>/{PASS}.json`: a JSON list with exactly one object per input item, in the same order:
```json
{"id": 0, "register": 4, "specificity": 2, "polarity": 1, "everyday": 5, "note": ""}
```
- `register` (1–5): how natural the exact form would sound in a formal, solemn address by a head of state to the whole nation. 1 = out of place (slang, brand names, jokes, crude or very technical words); 3 = possible but unusual; 5 = entirely at home in such an address.
- `specificity` (1–5): how narrow the word's reference is. 1 = very general (common verbs, adjectives, abstract nouns that fit many subjects); 3 = a definite subject area; 5 = one particular person, place, product, event or coinage.
- `polarity` (−1, 0, 1): −1 = names something bad or painful (krig, sygdom, sorg); 0 = neutral; 1 = names something good or warm (glæde, tak, håb).
- `everyday` (1–5): how common the exact form is in ordinary written Danish today. 1 = rare; 3 = familiar; 5 = among the most common words.
- `note`: only if a rating is doubtful (ambiguous word, unknown slang).

Use the whole scale; do not give most items the same value. Where an item lists several accepted forms, rate the most natural one.

## Rules
- Do not open any speech text, any bookmaker odds, or anything under the repository. Do not use the web. Do not edit anything under the repository and do not run git.
- Do not open any other file in the folder of the input list (other passes' answers).
- Put helper scripts in `<staging>/work_{PASS}/`.
- Before finishing, check with Python that the file parses, has 891 objects with ids 0–890 in order, and every value is in its allowed range.

Final message to me (under 100 words): the distribution of each rating, and the items you found hardest.
