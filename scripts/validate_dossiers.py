"""Check year dossiers: schema, and that no source is dated after the cutoff.

Usage: python scripts/validate_dossiers.py [DIR]
DIR defaults to data/raw/dossiers and holds <year>/dossier.json.
Exits non-zero on errors. Standard library only.
"""
from __future__ import annotations

import collections
import json
import re
import sys
from pathlib import Path

TYPES = {"war_security", "politics_domestic", "politics_international", "royal_family",
         "royal_duty", "realm_greenland", "realm_faroe", "disaster_accident", "terror_crime",
         "economy", "climate_weather", "health", "sport", "culture", "science_tech",
         "death_notable", "anniversary", "other"}
DATE = re.compile(r"^\d{4}-\d{2}(-\d{2})?$")
LATE_END = "-12-30"


def check_events(events, year, limit, where, errs, warns):
    for ev in events:
        eid = ev.get("id", "?")
        date = ev.get("date") or ""
        if not DATE.match(date):
            errs.append(f"{where} {eid}: bad date {date!r}")
        elif date[:10] > limit:
            errs.append(f"{where} {eid}: event date {date} is after {limit}")
        if ev.get("type") not in TYPES:
            errs.append(f"{where} {eid}: unknown type {ev.get('type')!r}")
        if ev.get("salience") not in (1, 2, 3, 4, 5):
            errs.append(f"{where} {eid}: salience must be 1-5")
        sources = ev.get("sources") or []
        if not sources:
            errs.append(f"{where} {eid}: no source")
        dated = [s.get("published") for s in sources if s.get("published")]
        if not dated:
            warns.append(f"{where} {eid}: no source has a publication date")
        elif min(dated)[:10] > limit:
            errs.append(f"{where} {eid}: earliest source {min(dated)} is after {limit}")


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "data/raw/dossiers"
    errs, warns = [], []
    for path in sorted(root.glob("*/dossier.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        year, cutoff = d["year"], d["cutoff"]
        check_events(d.get("events", []), year, cutoff, f"{year}", errs, warns)
        check_events(d.get("late_events", []), year, f"{year}{LATE_END}", f"{year} late", errs, warns)
        months = collections.Counter((e.get("date") or "")[5:7] for e in d.get("events", []))
        thin = [m for m in (f"{i:02d}" for i in range(1, int(cutoff[5:7]) + 1)) if months[m] < 4]
        print(f"{year}: cutoff {cutoff}, {len(d.get('events', []))} events, "
              f"{len(d.get('late_events', []))} late, {len(d.get('lookahead', []))} lookahead, "
              f"thin months: {thin or 'none'}")
    for w in warns:
        print("WARN ", w)
    for e in errs:
        print("ERROR", e)
    print(f"{len(errs)} error(s), {len(warns)} warning(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
