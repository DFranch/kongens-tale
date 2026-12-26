"""Build a dated index of the royal house's news archive (titles, dates, links).

The archive on kongehuset.dk covers 2011 onward. For each year this saves one file
with every item's date, title, link, type and the royal persons it is tagged with.
Only this listing metadata is stored, not article text. It is the dated starting
point for the royal-calendar part of each year dossier.

Usage: python scripts/fetch_royal_news_index.py [FIRST_YEAR] [LAST_YEAR] [--refresh]
--refresh fetches years that already have a file again (for the current year, as it grows).
Output: data/raw/royal_news/<year>.json
Standard library only.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "raw" / "royal_news"
API = "https://www.kongehuset.dk/umbraco/api/NewsArchiveApi/Initialize"
SITE = "https://www.kongehuset.dk"
USER_AGENT = "kongens-tale-research/0.1 (public research project; polite fetcher)"
PAUSE = 1.5
MONTHS = {m: i + 1 for i, m in enumerate(
    ["januar", "februar", "marts", "april", "maj", "juni", "juli", "august",
     "september", "oktober", "november", "december"])}


def iso_date(text: str) -> str | None:
    parts = (text or "").replace(".", "").split()
    if len(parts) == 3 and parts[1].lower() in MONTHS:
        return f"{int(parts[2]):04d}-{MONTHS[parts[1].lower()]:02d}-{int(parts[0]):02d}"
    return None


def get_page(year: int, month: int, page: int) -> list:
    query = urllib.parse.urlencode({"culture": "da", "yearFilter": year,
                                    "monthFilter": month, "currentPage": page})
    req = urllib.request.Request(f"{API}?{query}", headers={"User-Agent": USER_AGENT})
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except Exception as exc:  # network hiccup: wait and retry
            print(f"  retry {year}-{month:02d} p{page}: {exc}", flush=True)
            time.sleep(20 * (attempt + 1))
    raise RuntimeError(f"gave up on {year}-{month:02d} page {page}")


def fetch_year(year: int) -> list[dict]:
    items: dict[str, dict] = {}
    for month in range(1, 13):
        for page in range(1, 60):
            batch = get_page(year, month, page)
            time.sleep(PAUSE)
            new = 0
            for post in batch:
                url = ((post.get("Link") or {}).get("Url") or "").strip()
                if not url or url in items:
                    continue
                new += 1
                items[url] = {
                    "date": iso_date(post.get("Date")),
                    "title": (post.get("Title") or "").strip(),
                    "url": url if url.startswith("http") else SITE + url,
                    "type": post.get("TypeLabel"),
                    "royal_tags": [t.get("Name") if isinstance(t, dict) else t
                                   for t in (post.get("RoyalTags") or [])],
                }
            if not batch or new == 0:
                break
    return sorted(items.values(), key=lambda x: (x["date"] or "", x["title"]))


def main() -> int:
    refresh = "--refresh" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--refresh"]
    first = int(args[0]) if len(args) > 0 else 2011
    last = int(args[1]) if len(args) > 1 else 2026
    OUT.mkdir(parents=True, exist_ok=True)
    for year in range(first, last + 1):
        path = OUT / f"{year}.json"
        if path.exists() and not refresh:
            continue
        rows = fetch_year(year)
        path.write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
        undated = sum(1 for r in rows if not r["date"])
        print(year, len(rows), "items,", undated, "undated", flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
