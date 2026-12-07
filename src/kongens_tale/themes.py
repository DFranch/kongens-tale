"""Theme and topic context for a year, built only from earlier speeches and same-year government texts.

For a test year Y this gives, per theme or topic:
- how much of recent speeches carried it (from the annotations of speeches before Y);
- for themes, how strongly the government's opening speech of year Y leans on the theme's
  characteristic words, compared with earlier opening speeches. The characteristic words
  (the theme lexicon) are learned from annotated speeches before Y.
"""
from __future__ import annotations

import collections
import csv
import math
from pathlib import Path

PROCESSED = Path(__file__).resolve().parents[2] / "data/processed"
LEXICON_SIZE = 40


class ThemeContext:
    def __init__(self, corpus):
        self.corpus = corpus
        # (year, paragraph) -> {("themes"|"topics", value): weight}, each annotator counting half
        labels: dict[tuple[int, int], dict[tuple[str, str], float]] = collections.defaultdict(dict)
        with (PROCESSED / "paragraph_labels.csv").open(encoding="utf-8") as fh:
            for row in csv.DictReader(fh):
                key = (int(row["year"]), int(row["i"]))
                for kind in ("themes", "topics"):
                    for col in (f"{kind}_a", f"{kind}_b"):
                        for v in filter(None, row[col].split("|")):
                            labels[key][kind, v] = labels[key].get((kind, v), 0.0) + 0.5
        self.share: dict[tuple[str, str, int], float] = collections.defaultdict(float)  # token-weighted
        self.values: dict[str, set[str]] = {"themes": set(), "topics": set()}
        self._lexicons: dict[int, dict[str, set[str]]] = {}
        theme_counts: dict[str, collections.Counter] = collections.defaultdict(collections.Counter)
        all_counts: collections.Counter = collections.Counter()
        for year in corpus.years:
            self._lexicons[year] = self._build_lexicons(theme_counts, all_counts)  # from earlier years only
            total = sum(len(p) for p in corpus.paragraphs[year]) or 1
            for i, tokens in enumerate(corpus.paragraphs[year]):
                words = [t for t in tokens if len(t) >= 4]
                all_counts.update(words)
                for (kind, v), w in labels.get((year, i), {}).items():
                    self.values[kind].add(v)
                    self.share[kind, v, year] += w * len(tokens) / total
                    if kind == "themes":
                        for t in words:
                            theme_counts[v][t] += w
        self._lexicons[corpus.years[-1] + 1] = self._build_lexicons(theme_counts, all_counts)

    @staticmethod
    def _build_lexicons(theme_counts, all_counts) -> dict[str, set[str]]:
        out = {}
        total, vocab = sum(all_counts.values()), len(all_counts) or 1
        for theme, counts in theme_counts.items():
            inside = sum(counts.values())
            outside = total - inside
            scored = []
            for word, a in counts.items():
                if a >= 3:
                    b = all_counts[word] - a
                    score = (math.log((a + 0.5) / (inside + 0.5 * vocab))
                             - math.log((b + 0.5) / (outside + 0.5 * vocab)))
                    scored.append((score, word))
            out[theme] = {w for _, w in sorted(scored, reverse=True)[:LEXICON_SIZE]}
        return out

    def lexicon(self, theme: str, year: int) -> set[str]:
        """Characteristic words of a theme, learned from speeches before `year`."""
        key = year if year in self._lexicons else min((y for y in self._lexicons if y >= year),
                                                      default=max(self._lexicons))
        return self._lexicons[key].get(theme, set())

    def _intensity(self, lexicon: set[str], year: int) -> float | None:
        tokens = self.corpus.upstream.get(("opening", year))
        if not tokens or not lexicon:
            return None
        return sum(t in lexicon for t in tokens) / len(tokens)

    def context(self, kind: str, value: str, year: int) -> dict[str, float]:
        past = [y for y in self.corpus.years if y < year][-5:]
        hist = sum(self.share[kind, value, y] for y in past) / len(past) if past else 0.0
        last = self.share[kind, value, past[-1]] if past else 0.0
        up_z = 0.0
        if kind == "themes":
            lexicon = self.lexicon(value, year)
            now = self._intensity(lexicon, year)
            before = [x for x in (self._intensity(lexicon, y) for y in range(year - 8, year)) if x is not None]
            if now is not None and len(before) >= 4:
                mean = sum(before) / len(before)
                sd = (sum((x - mean) ** 2 for x in before) / len(before)) ** 0.5
                up_z = max(-3.0, min(3.0, (now - mean) / sd)) if sd > 0 else 0.0
        return {"hist": hist, "last": last, "up_z": up_z}
