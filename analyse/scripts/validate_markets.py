"""Check the bookmaker files in data/markets/ against the agreed schema.

Usage: python scripts/validate_markets.py
Exits non-zero if any file is malformed. Standard library only.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

MARKETS = Path(__file__).resolve().parent.parent / "data" / "markets"
BOOK_KEYS = {"bookmaker", "offers_market", "market_types", "settlement_rules",
             "word_form_rules", "odds", "open_questions"}
TRISTATE = (True, False, None)


def check_book(book: dict, where: str) -> list[str]:
    errs = [f"{where}: missing key '{k}'" for k in sorted(BOOK_KEYS - book.keys())]
    for year, val in (book.get("offers_market") or {}).items():
        if val not in TRISTATE:
            errs.append(f"{where}: offers_market[{year}] must be true/false/null")
    wf = book.get("word_form_rules") or {}
    for key in ("inflections_count", "compounds_count"):
        if wf.get(key) not in TRISTATE:
            errs.append(f"{where}: word_form_rules.{key} must be true/false/null")
    for i, rule in enumerate(book.get("settlement_rules") or []):
        if not rule.get("source_url"):
            errs.append(f"{where}: settlement_rules[{i}] has no source_url")
    for i, row in enumerate(book.get("odds") or []):
        odds = row.get("odds")
        if not isinstance(odds, (int, float)) or odds < 1.0:
            errs.append(f"{where}: odds[{i}] has invalid price {odds!r}")
        if not row.get("selection"):
            errs.append(f"{where}: odds[{i}] has no selection")
        if not isinstance(row.get("speech_year"), int):
            errs.append(f"{where}: odds[{i}] has no speech_year")
        if not row.get("source_url"):
            errs.append(f"{where}: odds[{i}] has no source_url")
    return errs


def main() -> int:
    errs: list[str] = []
    files = sorted(MARKETS.glob("*.json"))
    for path in files:
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errs.append(f"{path.name}: not valid JSON ({exc})")
            continue
        books = doc["bookmakers"] if "bookmakers" in doc else [doc]
        for book in books:
            name = book.get("bookmaker", "?")
            errs += check_book(book, f"{path.name}[{name}]")
            n = len(book.get("odds") or [])
            print(f"{path.name:28s} {name:20s} odds rows: {n}")
    # dated price snapshots: only the price rows are checked
    for path in sorted((MARKETS / "snapshots").glob("*.json")):
        files.append(path)
        try:
            doc = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errs.append(f"snapshots/{path.name}: not valid JSON ({exc})")
            continue
        for book in doc.get("bookmakers", []):
            name = book.get("bookmaker", "?")
            errs += [e for e in check_book(book, f"snapshots/{path.name}[{name}]") if "missing key" not in e]
            if not isinstance(book.get("complete"), bool):
                errs.append(f"snapshots/{path.name}[{name}]: 'complete' must be true or false")
            bad = [i for i, o in enumerate(book.get("odds") or [])
                   if o.get("market") not in ("word_said", "count", "combination", "other")]
            errs += [f"snapshots/{path.name}[{name}]: odds[{i}] has no valid market type" for i in bad]
            print(f"snapshots/{path.name:18s} {name:20s} odds rows: {len(book.get('odds') or [])}")
    for e in errs:
        print("ERROR", e)
    print(f"{len(files)} file(s), {len(errs)} error(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
