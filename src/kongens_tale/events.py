"""The year's events as model input: what the dossier for a year says, per topic, theme and Danish term.

Only events dated up to the dossier's cutoff (20 December) are used; late events are ignored.
"""
from __future__ import annotations

import collections
import json
from pathlib import Path

from .settlement import tokenize

ROOT = Path(__file__).resolve().parents[2]
DOSSIERS = ROOT / "data/raw/dossiers"
TAGS = ROOT / "data/processed/event_tags"


class EventContext:
    def __init__(self, last_year: int):
        self.years: set[int] = set()
        self.topic_mass: dict[tuple[int, str], float] = collections.defaultdict(float)
        self.topic_max: dict[tuple[int, str], int] = collections.defaultdict(int)
        self.theme_mass: dict[tuple[int, str], float] = collections.defaultdict(float)
        self.term_max: dict[tuple[int, str], int] = collections.defaultdict(int)
        self.term_count: dict[tuple[int, str], int] = collections.defaultdict(int)
        self.total: dict[int, float] = collections.defaultdict(float)
        for path in sorted(DOSSIERS.glob("*/dossier.json")):
            year = int(path.parent.name)
            tags_path = TAGS / f"{year}.json"
            if year > last_year or not tags_path.exists():
                continue
            dossier = json.loads(path.read_text(encoding="utf-8"))
            tags = {t["id"]: t for t in json.loads(tags_path.read_text(encoding="utf-8"))}
            self.years.add(year)
            for event in dossier["events"]:
                tag = tags.get(event["id"])
                if not tag:
                    continue
                sal = event["salience"]
                self.total[year] += sal
                for topic in tag["topics"]:
                    self.topic_mass[year, topic] += sal / len(tag["topics"])
                    self.topic_max[year, topic] = max(self.topic_max[year, topic], sal)
                for theme in tag["themes_evoked"]:
                    self.theme_mass[year, theme] += sal / len(tag["themes_evoked"])
                for term in {w for t in tag["danish_terms"] for w in tokenize(t.replace("-", " ")) + tokenize(t)}:
                    self.term_max[year, term] = max(self.term_max[year, term], sal)
                    self.term_count[year, term] += 1

    def features(self, year: int, forms: list[tuple[str, ...]], topics: dict[str, float],
                 themes: dict[str, float]) -> dict[str, float]:
        out = {"has_dossier": 0.0, "term_hit": 0.0, "term_count": 0.0,
               "topic_share": 0.0, "topic_max": 0.0, "evoked_share": 0.0}
        if year not in self.years:
            return out
        out["has_dossier"] = 1.0
        words = {w for form in forms for w in form if len(w) >= 3}
        out["term_hit"] = max((self.term_max[year, w] for w in words), default=0) / 5
        out["term_count"] = float(min(3, sum(self.term_count[year, w] for w in words)))
        total = self.total[year] or 1.0
        if topics:
            weight = sum(topics.values())
            out["topic_share"] = sum(w * self.topic_mass[year, t] for t, w in topics.items()) / weight / total
            out["topic_max"] = sum(w * self.topic_max[year, t] for t, w in topics.items()) / weight / 5
        if themes:
            weight = sum(themes.values())
            out["evoked_share"] = sum(w * self.theme_mass[year, t] for t, w in themes.items()) / weight / total
        return out
