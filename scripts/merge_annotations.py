"""Merge the two annotators' speech labels into soft labels per paragraph and per speech.

Usage: python scripts/merge_annotations.py
Reads data/processed/annotations/{A,B}/<year>.json and, for paragraph lengths,
data/raw/speeches/text/<year>.txt (rebuilt by data/raw/speeches/fetch_speeches.py).
Writes data/processed/paragraph_labels.csv and data/processed/speech_labels.csv.

No third opinion is used. Where the annotators differ, each label counts half.
Standard library only.
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from kongens_tale.settlement import tokenize  # noqa: E402

ANN = ROOT / "data/processed/annotations"
TEXT = ROOT / "data/raw/speeches/text"
OUT = ROOT / "data/processed"
SINGLE = ("slot", "tone", "time_direction", "voice")
MULTI = ("themes", "topics")


def paragraph_lengths(year: int, n: int) -> list[int]:
    blocks = [b for b in (TEXT / f"{year}.txt").read_text(encoding="utf-8").split("\n\n") if b.strip()]
    if len(blocks) != n:
        raise SystemExit(f"{year}: text has {len(blocks)} paragraphs, labels have {n}")
    return [len(tokenize(b)) for b in blocks]


def main() -> int:
    years = sorted(int(p.stem) for p in (ANN / "A").glob("[0-9]*.json"))
    para_rows, speech_rows = [], []
    for year in years:
        a, b = (json.loads((ANN / s / f"{year}.json").read_text(encoding="utf-8")) for s in "AB")
        n = len(a["paragraphs"])
        lengths = paragraph_lengths(year, n)
        total = sum(lengths)
        by_para = collections.defaultdict(float)    # (field, value) -> paragraphs carrying it
        by_token = collections.defaultdict(float)   # (field, value) -> tokens carrying it
        for pa, pb, length in zip(a["paragraphs"], b["paragraphs"], lengths):
            row = {"year": year, "i": pa["i"], "n_tokens": length}
            for f in SINGLE:
                row[f"{f}_a"], row[f"{f}_b"] = pa[f], pb[f]
            for f in MULTI:
                row[f"{f}_a"], row[f"{f}_b"] = "|".join(pa[f] or []), "|".join(pb[f] or [])
            para_rows.append(row)
            for p in (pa, pb):
                for f in SINGLE:
                    by_para[f, p[f]] += 0.5
                    by_token[f, p[f]] += 0.5 * length
                for f in MULTI:
                    for v in p[f] or []:
                        by_para[f, v] += 0.5
                        by_token[f, v] += 0.5 * length
        for (f, v), w in sorted(by_para.items()):
            speech_rows.append({"year": year, "field": f, "value": v,
                                "share_paragraphs": round(w / n, 4),
                                "share_tokens": round(by_token[f, v] / total, 4)})
        head = collections.Counter(t for d in (a, b) for t in d["headline_themes"])
        for v, c in sorted(head.items()):
            speech_rows.append({"year": year, "field": "headline_theme", "value": v,
                                "share_paragraphs": c / 2, "share_tokens": ""})
    for name, rows in (("paragraph_labels.csv", para_rows), ("speech_labels.csv", speech_rows)):
        with (OUT / name).open("w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
        print(f"{name}: {len(rows)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
