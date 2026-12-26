"""Collect today's prices for the 2026 speech and write them as a dated snapshot.

Usage: python scripts/collect_prices.py [DATE] [--out FILE]      (default: today in Copenhagen, data/markets/snapshots/)

Reads, once each and without logging in: Danske Spil's, Unibet's and Bet25's public feeds; Merkur Bets and LeoVegas as
rendered in headless Chromium (scripts/collect_prices_pages.js, needs Node with Playwright); and affiliate pages for
bet365 and Betano, whose own sites cannot be read from here. Affiliate rows carry the date the page shows.
Expekt (same sportsbook as LeoVegas) and NordicBet are not read. A bookmaker that cannot be read is left out, listed
under `not_readable`, and its earlier rows stand. An existing snapshot is never overwritten.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from zoneinfo import ZoneInfo

import requests

ROOT = Path(__file__).resolve().parent.parent
AGENT = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36"}
DANSKE_SPIL = ("https://content.sb.danskespil.dk/content-service/api/v1/q/event-list"
               "?drilldownTagIds=25652&includeChildMarkets=true&prices=true")
DANSKE_SPIL_PAGE = ("https://danskespil.dk/oddset/sports/competition/25652/underholdning/danmark/"
                    "danmark-kongens-nytarstale/outrights")
UNIBET = "https://eu-offering-api.kambicdn.com/offering/v2018/ubdk/betoffer/event/1029910585.json?lang=da_DK&market=DK"
BET25 = "https://api.bet25.dk/sport/content/events/compId/10969"
LEOVEGAS_PAGE = "https://www.leovegas.dk/betting/kongens-nytaarstale#/league/6062/futures"
SPILXPERTEN = "https://www.spilxperten.com/underholdning/kongens-nytaarstale/"
LIVETIPS = "https://www.livetipsportal.com/da/odds-nyheder/kongens-nytaarstale-odds/"
MONTHS = {m: i for i, names in enumerate(("jan", "feb", "mar", "apr", "maj may", "jun", "jul", "aug", "sep", "okt oct",
                                          "nov", "dec"), 1) for m in names.split()}


def get(url: str) -> requests.Response:
    reply = requests.get(url, headers=AGENT, timeout=60)
    reply.raise_for_status()
    return reply


def row(selection: str, odds: float, date: str, source: str, note: str, market: str = "word_said",
        line: float | None = None, side: str | None = None) -> dict:
    return {"speech_year": 2026, "selection": selection.strip(), "market": market, "line": line, "side": side,
            "odds": float(odds), "observed_date": date, "result": None, "source_url": source, "note": note}


def danske_spil(data: dict, date: str) -> list[dict]:
    rows = []
    for event in data["data"]["events"]:
        for market in event["markets"]:
            for o in market["outcomes"]:
                if market["status"] != "ACTIVE" or o["status"] != "ACTIVE" or not o["displayed"]:
                    continue
                count = re.search(r"nævnes (over|under) ([\d,]+) gange", o["name"])
                kind = ("count" if count else "combination" if event["name"].startswith("Kombinationer") else
                        "word_said" if "Hvilke ord nævner" in event["name"] else "other")
                rows.append(row(o["name"], o["prices"][0]["decimal"], date, DANSKE_SPIL_PAGE,
                                f"Oddset content API; event '{event['name']}'", kind,
                                float(count[2].replace(",", ".")) if count else None, count[1] if count else None))
    return rows


def unibet(data: dict, date: str) -> list[dict]:
    return [row(o["participant"], o["odds"] / 1000, date, UNIBET, "Kambi offering API, single Ja outcome")
            for offer in data["betOffers"] for o in offer["outcomes"] if o["status"] == "OPEN" and o["type"] == "OT_YES"]


def bet25(data: dict, date: str) -> list[dict]:
    return [row(i["bet"], i["odds"], date, BET25, f"Bet25 sportsbook API; event '{event['eventName']}'",
                "other" if "&" in i["bet"] else "word_said")
            for event in data["data"] or [] for market in event["marketList"] for i in market["itemList"]]


def leovegas(data: dict, date: str) -> list[dict]:
    rows = []
    for event in data["data"]:
        for market in event["markets"]:
            word = re.search(r"does the King say '(.+?)'\?", market["freeTextMarketName"])
            for o in market["outcomes"]:
                if market["betMarketStatus"] != "OPEN" or not o["isTraded"]:
                    continue
                name, kind, line, side = o["name"].strip(), "word_said", None, None
                if word:
                    side, number = re.match(r"(Under|Over) ([\d.]+)$", name).groups()
                    name, kind, line, side = f"{word[1]}: {name}", "count", float(number), side.lower()
                rows.append(row(name, o["odds"], date, LEOVEGAS_PAGE, "market: " + market["freeTextMarketName"], kind,
                                line, side))
    return rows


def merkur(pages: list[dict], date: str) -> list[dict]:
    rows = []
    for page in pages:
        lines = [x.strip() for x in page["text"].split("\n") if x.strip()]
        start = next(i for i, x in enumerate(lines) if x.startswith("2026.12.31."))
        body = lines[start + 1:lines.index("KUPON")]
        if len(body) % 2:
            raise ValueError("Merkur Bets: words and prices do not pair up")
        rows += [row(word, odds, date, page["url"], "Merkur Bets page rendered in headless Chromium",
                     "other" if "&" in word else "word_said") for word, odds in zip(body[::2], body[1::2])]
    return rows


def text_lines(page: str) -> list[str]:
    page = re.sub(r"(?s)<(script|style).*?</\1>", "", page)
    page = re.sub(r'<img[^>]*alt="([^"]*)"[^>]*>', r" [IMG:\1] ", page)
    page = html.unescape(re.sub(r"<[^>]+>", " | ", re.sub(r"</(tr|p|h\d|li|div)>", "\n", page)))
    lines = (re.sub(r"(\s*\|\s*)+", " | ", re.sub(r"[ \t]+", " ", x)).strip(" |") for x in page.split("\n"))
    return [x for x in lines if x]


def page_date(lines: list[str]) -> str:
    """The latest 2026 date the page shows as its own ('23. december 2026 kl. 22:46', 'december 22, 2026')."""
    found = []
    for x in lines:
        for day, month in re.findall(r"^(\d{1,2})\. (\w+) 2026 kl\.", x):
            found.append((MONTHS[month[:3].lower()], int(day)))
        for month, day in re.findall(r"\b([a-z]+) (\d{1,2}), 2026", x):
            found.append((MONTHS[month[:3]], int(day)))
    if not found:
        raise ValueError("affiliate page without a date")
    return "2026-%02d-%02d" % max(found)


def affiliates() -> dict[str, list[dict]]:
    rows: dict[str, list[dict]] = {"bet365": [], "Betano": []}
    note = "Affiliate page; observed_date is the date it shows. The bookmaker's own site is not readable from here"
    for url in (SPILXPERTEN, SPILXPERTEN + "bet365/"):
        lines = text_lines(get(url).text)
        date = page_date(lines)
        for word, logo, odds in zip(lines, lines[1:], lines[2:]):
            book = re.match(r"\[IMG:(Betano|Bet365)\]$", logo)
            if book and re.match(r"\d+\.\d\d$", odds):
                rows["bet365" if book[1] == "Bet365" else "Betano"].append(row(word, odds, date, url, note))
    lines = text_lines(get(LIVETIPS).text)
    date = page_date(lines)
    for x in lines:
        cells = [c.strip() for c in x.split("|")]
        if len(cells) >= 5 and all(re.match(r"\d+\.\d\d$", c) for c in cells[-4:]):    # bet365, Betano, Unibet, Merkur
            rows["bet365"].append(row(cells[0], cells[-4], date, LIVETIPS, note))
            rows["Betano"].append(row("Arktisk" if cells[0] == "Arktis" else cells[0], cells[-3], date, LIVETIPS, note))
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("date", nargs="?", default=dt.datetime.now(ZoneInfo("Europe/Copenhagen")).date().isoformat())
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    out = args.out or ROOT / f"data/markets/snapshots/prices_{args.date}.json"
    if out.exists():
        sys.exit(f"{out} exists: a snapshot is not overwritten")
    with tempfile.TemporaryDirectory() as folder:
        pages = Path(folder, "pages.json")
        subprocess.run(["node", str(ROOT / "scripts/collect_prices_pages.js"), str(pages)], timeout=300, check=False)
        rendered = json.loads(pages.read_text(encoding="utf-8")) if pages.exists() else {}
    books, failed = [], {"Expekt": "not read (same sportsbook as LeoVegas)", "NordicBet": "not read (country-blocked)"}
    readers = {
        "Danske Spil": ("own (Oddset, OpenBet)", lambda: danske_spil(get(DANSKE_SPIL).json(), args.date)),
        "Unibet": ("Kambi", lambda: unibet(get(UNIBET).json(), args.date)),
        "Bet25": ("own (Bet25 A/S sportsbook)", lambda: bet25(get(BET25).json(), args.date)),
        "Merkur Bets": ("own sportsbook", lambda: merkur(rendered["merkur"], args.date)),
        "LeoVegas": ("own (LeoVegas Group sportsbook)", lambda: leovegas(rendered["leovegas"], args.date)),
    }
    for name, (platform, read) in readers.items():
        try:
            rows = read()
            if not rows:
                raise ValueError("no prices found")
            books.append({"bookmaker": name, "platform": platform, "complete": True, "odds": rows,
                          "notes": "Whole list read from the bookmaker by scripts/collect_prices.py."})
        except Exception as error:   # one bookmaker's failure must not cost the others
            failed[name] = f"{type(error).__name__}: {str(error)[:200]}"
    try:
        for name, rows in affiliates().items():
            books.append({"bookmaker": name, "platform": "own", "complete": False, "odds": rows,
                          "notes": "Affiliate pages only; observed_date is the date the page shows."})
    except Exception as error:
        failed["bet365 and Betano (affiliate pages)"] = f"{type(error).__name__}: {str(error)[:200]}"
    out.write_text(json.dumps({"collected_at": args.date, "bookmakers": books, "not_readable": failed,
                               "notes": "Collected by scripts/collect_prices.py."}, ensure_ascii=False, indent=1) + "\n",
                   encoding="utf-8")
    for book in books:
        print(f"{book['bookmaker']:12s} {len(book['odds']):4d} rows {dict(Counter(o['market'] for o in book['odds']))} "
              f"{min(o['observed_date'] for o in book['odds'])}")
    for name, why in failed.items():
        print(f"not read: {name}: {why}")
    return 0 if any(b["bookmaker"] == "Danske Spil" for b in books) else 1


if __name__ == "__main__":
    sys.exit(main())
