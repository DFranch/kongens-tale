"""Fetch Wikipedia year pages as they stood on 20 December of each year.

For each year, saves the wikitext of the Danish page "<year>" and the English page
"<year> in Denmark" at the last revision on or before the cutoff, so that year
dossiers for past years can be built without hindsight.

Usage: python scripts/fetch_wikipedia_asof.py [FIRST_YEAR] [LAST_YEAR] [--refresh]
--refresh fetches years already in the index again (for the current year, before its cutoff).
Output: data/raw/wikipedia_asof/<year>/{da,en}.wikitext and index.json
Wikipedia text is licensed CC BY-SA 4.0; revision ids are recorded for attribution.
Standard library only.
"""
from __future__ import annotations

import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "data" / "raw" / "wikipedia_asof"
USER_AGENT = "kongens-tale-research/0.1 (public research project; polite fetcher)"
PAUSE = 5.0
PAGES = {"da": ("da.wikipedia.org", "{year}"), "en": ("en.wikipedia.org", "{year} in Denmark")}


def api(host: str, params: dict) -> dict:
    url = f"https://{host}/w/api.php?" + urllib.parse.urlencode(params)
    for attempt in range(6):
        req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                return json.load(resp)
        except urllib.error.HTTPError as exc:
            if exc.code not in (429, 503):
                raise
            wait = int(exc.headers.get("Retry-After") or 0) or 30 * (attempt + 1)
            print(f"  rate limited ({exc.code}), waiting {wait}s", flush=True)
            time.sleep(wait)
    raise RuntimeError(f"gave up on {url}")


def fetch(year: int, lang: str) -> dict:
    host, pattern = PAGES[lang]
    title = pattern.format(year=year)
    data = api(host, {
        "action": "query", "prop": "revisions", "titles": title, "rvlimit": 1,
        "rvstart": f"{year}-12-20T23:59:59Z", "rvdir": "older",
        "rvprop": "ids|timestamp|content", "rvslots": "main",
        "format": "json", "formatversion": 2, "maxlag": 5,
    })
    page = data["query"]["pages"][0]
    revs = page.get("revisions")
    if not revs:
        return {"title": title, "revision_id": None, "timestamp": None, "chars": 0}
    rev = revs[0]
    text = rev["slots"]["main"]["content"]
    folder = OUT / str(year)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{lang}.wikitext").write_text(text, encoding="utf-8")
    return {"title": title, "revision_id": rev["revid"], "timestamp": rev["timestamp"], "chars": len(text)}


def main() -> int:
    refresh = "--refresh" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--refresh"]
    first = int(args[0]) if len(args) > 0 else 2004
    last = int(args[1]) if len(args) > 1 else 2025
    index_path = OUT / "index.json"
    OUT.mkdir(parents=True, exist_ok=True)
    index = json.loads(index_path.read_text()) if index_path.exists() else {}
    for year in range(first, last + 1):
        entry = index.get(str(year), {})
        for lang in PAGES:
            if entry.get(lang, {}).get("revision_id") and not refresh:
                continue
            entry[lang] = fetch(year, lang)
            print(year, lang, entry[lang], flush=True)
            time.sleep(PAUSE)
        entry["cutoff"] = f"{year}-12-20"
        index[str(year)] = entry
        index_path.write_text(json.dumps(index, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
