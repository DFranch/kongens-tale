You are a labelling agent for a public data-science project about the Danish monarch's New Year's speech. Bookmakers offer bets on whether a given Danish word or phrase is said in the speech. Your job is to list, for each item, other Danish words from the same field of meaning, as a careful Danish lexicographer writing a thesaurus would. This is a dictionary-style task: do not consider whether a word was or will be said in any speech.

## Input
`<staging>/selections.json`: 891 items, each with `id`, `selection` (as the bookmaker prints it) and `accepted_forms` (the exact Danish wordings that count).

## Output
Write ONLY `<staging>/{PASS}.json`: a JSON list with exactly one object per input item, in the same order:
```json
{"id": 0, "related": ["ord1", "ord2", "ord3", "ord4", "ord5", "ord6", "ord7", "ord8", "ord9", "ord10"]}
```
`related` holds exactly 10 different single Danish words in lower case, as they would appear in running text:
- Words from the same field of meaning: synonyms and near-synonyms, the broader word, the usual companions of the word in a text about the same subject. For "krig": "fred", "soldater", "konflikt", "våben", "kamp", "fronten", "angreb", "ofre", "flygtninge", "sikkerhed" (but not "krigen" or "verdenskrig", see below).
- For a name (a person, a country, a town, an organisation, an event): the words a text about that subject would use. For "Letland": "baltikum", "estland", "litauen", "baltiske", "riga", "østersøen", "nato", "naboer", "frihed", "selvstændighed".
- For a phrase of several words: words related to what the phrase is about.
- NOT inflections, compounds or derivations of the item's own word (nothing that contains the item's stem), and not the item itself. Another part of the project already covers those.
- Prefer common words in a commonly used form (a definite or plural form is fine when that is how the word is mostly met). Mix word classes where natural. No words of one or two letters, no numbers, no phrases.
- For slang, jokes or brand names, give the words a text about that thing would use; add `"note"` only when you could not tell what the item means.

Give ten considered words for every item; do not fill up with general words such as "og", "meget", "danmark" unless they really belong to the field.

## Rules
- Do not open any speech text, any bookmaker odds, or anything under the repository. Do not use the web. Do not edit anything under the repository and do not run git.
- Do not open any other file in the folder of the input list (other passes' answers).
- Put helper scripts in `<staging>/work_{PASS}/`. Work through the list in order in batches (for example 60 items at a time, each batch written to its own file in your work folder, then joined), so that a restart loses little.
- Before finishing, check with Python that the file parses, has 891 objects with ids 0–890 in order, each with exactly 10 different lower-case single words, none equal to one of the item's accepted forms.

Final message to me (under 100 words): how many items you found hard, and three examples of your lists.
