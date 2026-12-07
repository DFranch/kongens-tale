"""Validate the two annotators' speech labels and measure how well they agree.

Usage: python scripts/annotation_agreement.py [DIR]
DIR holds A/<year>.json and B/<year>.json (default: data/processed/annotations).
Prints validation errors, then agreement per field. Standard library only.
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CB = json.loads((ROOT / "src/kongens_tale/codebook.json").read_text(encoding="utf-8"))
ALLOWED = {
    "slot": set(CB["slot"]), "themes": set(CB["theme"]), "topics": set(CB["topic"]),
    "tone": set(CB["tone"]), "time_direction": set(CB["time_direction"]), "voice": set(CB["voice"]),
}
SINGLE = ("slot", "tone", "time_direction", "voice")
MULTI = {"themes": 2, "topics": 3}


def validate(doc: dict, where: str) -> list[str]:
    errs = []
    paras = doc.get("paragraphs", [])
    if [p.get("i") for p in paras] != list(range(len(paras))) or doc.get("n_paragraphs") != len(paras):
        errs.append(f"{where}: paragraph numbering is off")
    for p in paras:
        for f in SINGLE:
            if p.get(f) not in ALLOWED[f]:
                errs.append(f"{where}[{p.get('i')}]: {f}={p.get(f)!r} not allowed")
        for f, limit in MULTI.items():
            vals = p.get(f) or []
            if len(vals) > limit or any(v not in ALLOWED[f] for v in vals):
                errs.append(f"{where}[{p.get('i')}]: bad {f} {vals}")
    ht = doc.get("headline_themes") or []
    if not 1 <= len(ht) <= 3 or any(t not in ALLOWED["themes"] or t == "none" for t in ht):
        errs.append(f"{where}: bad headline_themes {ht}")
    return errs


def kappa(pairs: list[tuple[str, str]]) -> float:
    n = len(pairs)
    agree = sum(a == b for a, b in pairs) / n
    ca, cb = collections.Counter(a for a, _ in pairs), collections.Counter(b for _, b in pairs)
    chance = sum(ca[k] * cb[k] for k in ca) / (n * n)
    return (agree - chance) / (1 - chance) if chance < 1 else 1.0


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/processed/annotations"
    docs = {ann: {int(p.stem): json.loads(p.read_text(encoding="utf-8"))
                  for p in sorted((root / ann).glob("[0-9]*.json"))} for ann in "AB"}
    errs = [e for ann in "AB" for y, d in docs[ann].items() for e in validate(d, f"{ann}/{y}")]
    both = sorted(set(docs["A"]) & set(docs["B"]))
    print(f"A: {len(docs['A'])} speeches, B: {len(docs['B'])} speeches, both: {len(both)}")
    single = {f: [] for f in SINGLE}
    jacc = {f: [] for f in MULTI}
    head_overlap, head_top = [], []
    for y in both:
        a, b = docs["A"][y], docs["B"][y]
        if len(a["paragraphs"]) != len(b["paragraphs"]):
            errs.append(f"{y}: annotators have different paragraph counts")
            continue
        for pa, pb in zip(a["paragraphs"], b["paragraphs"]):
            for f in SINGLE:
                single[f].append((pa[f], pb[f]))
            for f in MULTI:
                sa, sb = set(pa.get(f) or []), set(pb.get(f) or [])
                jacc[f].append(len(sa & sb) / len(sa | sb) if sa | sb else 1.0)
        ha, hb = a["headline_themes"], b["headline_themes"]
        head_overlap.append(bool(set(ha) & set(hb)))
        head_top.append(ha[0] == hb[0])
    for e in errs:
        print("ERROR", e)
    if not both:
        return 1 if errs else 0
    print(f"{'field':16s} {'agree':>6s} {'kappa':>6s}   (n paragraphs = {len(single['slot'])})")
    for f in SINGLE:
        pairs = single[f]
        print(f"{f:16s} {sum(x == y for x, y in pairs) / len(pairs):6.2f} {kappa(pairs):6.2f}")
    for f in MULTI:
        exact = sum(j == 1.0 for j in jacc[f]) / len(jacc[f])
        print(f"{f:16s} mean overlap {sum(jacc[f]) / len(jacc[f]):.2f}, identical {exact:.2f}")
    print(f"headline themes: share at least one {sum(head_overlap) / len(both):.2f}, "
          f"same first theme {sum(head_top) / len(both):.2f}  (n speeches = {len(both)})")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
