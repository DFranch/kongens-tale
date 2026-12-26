"""The counts about the speeches themselves used on the Danish page ../historien/4-sjovt-om-talerne.md.

Usage: python scripts/speech_facts.py

Read only, standard library only. Counts exact wordings in the 78 New Year's speeches 1947-2025 (1979 is missing).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    texts = {int(p.stem): re.sub(r"\s+", " ", p.read_text(encoding="utf-8")).lower()
             for p in sorted((ROOT / "data/raw/speeches/text").glob("*.txt")) if int(p.stem) <= 2025}
    words = {y: re.findall(r"[^\W_]+(?:-[^\W_]+)*", t) for y, t in texts.items()}
    margrethe = [y for y in texts if 1972 <= y <= 2023]
    frederik = [y for y in texts if y >= 2024]
    since = margrethe + frederik

    def years(pattern: str, among) -> list[int]:
        return [y for y in among if re.search(rf"\b(?:{pattern})\b", texts[y])]

    def show(label: str, value) -> None:
        print(f"{label:62s} {value}")

    show("speeches: all / since 1972", f"{len(texts)} / {len(since)}")
    show("'søens folk'", years("søens folk", texts))
    show("'statsminister' in any form", years(r"statsminister\w*", texts))
    show("'gud bevare danmark'", f"{len(years('gud bevare danmark', texts))} of {len(texts)}")
    show("'abdicere' in any form", years(r"abdicer\w*", texts))
    show("'træde tilbage' 2023", bool(years("træde tilbage", [2023])))
    show("vor, vort or vore: Margrethe II", f"{len(years('vor|vort|vore', margrethe))} of {len(margrethe)}")
    show("vor, vort or vore: Frederik X", f"{len(years('vor|vort|vore', frederik))} of {len(frederik)}")
    show("'vores': most in one speech by Margrethe II", max((words[y].count("vores"), y) for y in margrethe))
    show("'vores': Frederik X", {y: words[y].count("vores") for y in frederik})
    show("a word with 'samfund': Margrethe II / Frederik X",
         f"{sum('samfund' in texts[y] for y in margrethe)} of {len(margrethe)} / {sum('samfund' in texts[y] for y in frederik)} of {len(frederik)}")
    show("'nato' as a word of its own", [y for y in texts if "nato" in words[y]])
    show("'nato' only in compounds or as 'natos'", [y for y in texts if "nato" not in words[y] and re.search(r"\bnato", texts[y])])
    show("exact 'grønland' missing since 1972", [y for y in since if y not in years("grønland", since)])
    show("exact 'færøerne' missing since 1972", [y for y in since if y not in years("færøerne", since)])
    show("arbejdsløshed or arbejdsløse", years(r"arbejdsløs\w*", since))
    for low, high in ((1972, 1978), (1980, 1989), (1990, 1999), (2000, 2009), (2010, 2019), (2020, 2025)):
        span = [len(words[y]) for y in since if low <= y <= high]
        show(f"words per speech, average {low}-{high}", round(sum(span) / len(span)))
    show("shortest and longest since 1972", (min((len(words[y]), y) for y in since), max((len(words[y]), y) for y in since)))
    sets = {y: set(words[y]) for y in since}
    everywhere = set.intersection(*sets.values())
    vocabulary = set.union(*sets.values())
    once = sum(1 for w in vocabulary if sum(w in s for s in sets.values()) == 1)
    show("different words since 1972 / said in one speech only", f"{len(vocabulary)} / {once}")
    show("words in every speech since 1972", f"{len(everywhere)}: {' '.join(sorted(everywhere))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
