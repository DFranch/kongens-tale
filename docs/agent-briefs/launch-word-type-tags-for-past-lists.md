<!-- Word-type tags for past lists (the short message that started the agent; it points to the brief). Model family: Opus. Paths: <staging> is a folder outside the repo. -->

Read the brief at <staging>/phase2/wordtags/PROMPT.md and carry it out exactly, with these changes:

- Input list: <staging>/phase3/pasttags/selections.json (297 items, ids 0–296; same format as in the brief). These are words bookmakers offered in earlier years (2016–2025).
- Output: write ONLY <staging>/phase3/pasttags/tags.json (the brief's `{PASS}.json` becomes this file), 297 objects with ids 0–296 in order. Put any helper script in <staging>/phase3/pasttags/work/.
- A selection that is a year number (for example "2023") means "the year of that speech" or "the coming year"; tag it `function`.
- Do not open the other files in <staging>/phase2/wordtags/ (earlier tagging passes).

All other rules in the brief apply unchanged: tag the meaning of the word, not whether it was said; no speech texts, no odds, no web, no edits under <repo>, no git; run the Python check (297 objects, allowed values) before finishing. Final message as the brief asks.
