"""Join the taggers' answers about the words themselves into the tables the experiments read.

Usage: PYTHONPATH=src python scripts/build_word_features.py

Input:  data/processed/word_lists/selections.json   the 891 items the taggers were given (id, selection, accepted forms)
        data/processed/word_properties/{A,B}.json   two independent ratings of register, specificity, polarity, everyday
        data/processed/related_words/{A,B}.json     two independent lists of ten related words (if present)
Output: data/processed/word_properties.csv          mean of the two ratings, and each rating
        data/processed/related_words.csv            both lists per selection
Later lists: data/processed/word_lists/selections_<DATE>.json with word_properties/{A,B}_<DATE>.json give
        data/processed/word_properties_<DATE>.csv, in the same format (selections priced after the first lists),
        and word_tags/{A,B}_<DATE>.json give data/processed/word_tags_<DATE>.csv in the format of word_tags.csv.
Second round: data/processed/word_lists/ratings_round_2.json (every selection rated so far, one list) with
        word_properties/{C,D}_round_2.json give data/processed/word_ratings_round_2.csv, used only by X15.
The briefs are in docs/agent-briefs/ (rate-word-properties.md, list-related-words.md).
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

from kongens_tale.settlement import accepted_forms, tokenize

ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data/processed"
PROPERTIES = ("register", "specificity", "polarity", "everyday")


def load(folder: str, items: list[dict]) -> tuple[list[dict], list[dict]] | None:
    paths = [PROCESSED / folder / f"{name}.json" for name in "AB"]
    if not all(p.exists() for p in paths):
        return None
    a, b = (json.loads(p.read_text(encoding="utf-8")) for p in paths)
    assert [x["id"] for x in a] == [x["id"] for x in b] == [x["id"] for x in items], f"{folder}: ids do not match the list"
    return a, b


def main() -> int:
    items = json.loads((PROCESSED / "word_lists/selections.json").read_text(encoding="utf-8"))
    passes = load("word_properties", items)
    if passes:
        with (PROCESSED / "word_properties.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["selection", *PROPERTIES, *[f"{p}_a" for p in PROPERTIES], *[f"{p}_b" for p in PROPERTIES]])
            for item, a, b in zip(items, *passes):
                w.writerow([item["selection"], *[(a[p] + b[p]) / 2 for p in PROPERTIES],
                            *[a[p] for p in PROPERTIES], *[b[p] for p in PROPERTIES]])
        print(f"word_properties.csv: {len(items)} selections")
    for later in sorted((PROCESSED / "word_lists").glob("selections_*.json")):
        date = later.stem.removeprefix("selections_")
        ratings = [PROCESSED / "word_properties" / f"{name}_{date}.json" for name in "AB"]
        if not all(r.exists() for r in ratings):
            continue
        listed = json.loads(later.read_text(encoding="utf-8"))
        a, b = (json.loads(r.read_text(encoding="utf-8")) for r in ratings)
        assert [x["id"] for x in a] == [x["id"] for x in b] == [x["id"] for x in listed], f"{date}: ids do not match"
        with (PROCESSED / f"word_properties_{date}.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["selection", *PROPERTIES, *[f"{p}_a" for p in PROPERTIES], *[f"{p}_b" for p in PROPERTIES]])
            for item, x, y in zip(listed, a, b):
                w.writerow([item["selection"], *[(x[p] + y[p]) / 2 for p in PROPERTIES],
                            *[x[p] for p in PROPERTIES], *[y[p] for p in PROPERTIES]])
        print(f"word_properties_{date}.csv: {len(listed)} selections")
    second = [PROCESSED / "word_properties" / f"{name}_round_2.json" for name in "CD"]
    if all(p.exists() for p in second):
        listed = json.loads((PROCESSED / "word_lists/ratings_round_2.json").read_text(encoding="utf-8"))
        c, d = (json.loads(p.read_text(encoding="utf-8")) for p in second)
        assert [x["id"] for x in c] == [x["id"] for x in d] == [x["id"] for x in listed], "round 2: ids do not match"
        with (PROCESSED / "word_ratings_round_2.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["selection", *PROPERTIES, *[f"{p}_c" for p in PROPERTIES], *[f"{p}_d" for p in PROPERTIES]])
            for item, x, y in zip(listed, c, d):
                w.writerow([item["selection"], *[(x[p] + y[p]) / 2 for p in PROPERTIES],
                            *[x[p] for p in PROPERTIES], *[y[p] for p in PROPERTIES]])
        print(f"word_ratings_round_2.csv: {len(listed)} selections")
    for later in sorted((PROCESSED / "word_lists").glob("selections_*.json")):
        date = later.stem.removeprefix("selections_")
        tags = [PROCESSED / "word_tags" / f"{name}_{date}.json" for name in "AB"]
        if not all(t.exists() for t in tags):
            continue
        listed = json.loads(later.read_text(encoding="utf-8"))
        a, b = (json.loads(t.read_text(encoding="utf-8")) for t in tags)
        assert [x["id"] for x in a] == [x["id"] for x in b] == [x["id"] for x in listed], f"{date}: ids do not match"
        with (PROCESSED / f"word_tags_{date}.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["selection", "accepted_forms", "english", "type_a", "type_b", "topics_a", "topics_b",
                        "themes_a", "themes_b", "entity_a", "entity_b"])
            for item, x, y in zip(listed, a, b):
                w.writerow([item["selection"], " | ".join(item["accepted_forms"]), x.get("english", ""),
                            x["type"], y["type"], "|".join(x["topics"]), "|".join(y["topics"]),
                            "|".join(x["themes"]), "|".join(y["themes"]), x.get("entity") or "", y.get("entity") or ""])
        agree = sum(x["type"] == y["type"] for x, y in zip(a, b))
        print(f"word_tags_{date}.csv: {len(listed)} selections, type agreement {agree} of {len(listed)}")
    passes = load("related_words", items)
    if passes:
        dropped = 0
        with (PROCESSED / "related_words.csv").open("w", newline="", encoding="utf-8") as fh:
            w = csv.writer(fh)
            w.writerow(["selection", "related_a", "related_b"])
            for item, a, b in zip(items, *passes):
                own = {t for form in accepted_forms(item["selection"]) for t in form}
                lists = []
                for answer in (a, b):
                    words = []
                    for word in answer["related"]:
                        tokens = tokenize(word)
                        # one word, as the tokenizer sees it, and not a word of the selection itself
                        if len(tokens) == 1 and tokens[0] not in own and tokens[0] not in words:
                            words.append(tokens[0])
                        else:
                            dropped += 1
                    lists.append("|".join(words))
                w.writerow([item["selection"], *lists])
        print(f"related_words.csv: {len(items)} selections, {dropped} listed words dropped (not one word, repeated, or part of the selection)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
