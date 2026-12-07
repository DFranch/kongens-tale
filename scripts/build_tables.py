"""Build the Phase 2 tables from the speech texts and the bookmaker lists.

Needs the speech texts in data/raw/speeches/text/ (run data/raw/speeches/fetch_speeches.py).

Outputs in data/processed/:
  word_counts_by_year.csv   one row per (year, word): how often the word occurs in that speech
  selections_2026.csv       every 2026 selection on offer, its accepted forms, latest odds,
                            and whether it would have won in each past speech
"""
from __future__ import annotations

import collections
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from kongens_tale.settlement import accepted_forms, count_occurrences, tokenize  # noqa: E402

SPEECHES = ROOT / "data/raw/speeches"
MARKETS = ROOT / "data/markets"
OUT = ROOT / "data/processed"
FIRST_YEAR = 1972  # Margrethe II onward; earlier speeches are kept out of the tables


def load_speeches() -> dict[int, dict]:
    speeches = {}
    for e in json.loads((SPEECHES / "manifest.json").read_text(encoding="utf-8")):
        if e["year"] < FIRST_YEAR or not e["text_file"]:
            continue
        path = SPEECHES / e["text_file"]
        if not path.exists():
            sys.exit(f"Missing {path}: run data/raw/speeches/fetch_speeches.py first")
        speeches[e["year"]] = {"speaker": e["speaker"], "tokens": tokenize(path.read_text(encoding="utf-8"))}
    return speeches


def load_selections(year: int) -> list[dict]:
    """Latest observed price per bookmaker and selection for the given speech year."""
    latest: dict[tuple, dict] = {}
    for path in sorted(MARKETS.glob("*.json")):
        doc = json.loads(path.read_text(encoding="utf-8"))
        for book in doc.get("bookmakers", [doc]):
            for row in book.get("odds", []):
                if row.get("speech_year") != year:
                    continue
                market = row.get("market", "word_said")
                key = (book["bookmaker"], market, row["selection"])
                if key not in latest or (row.get("observed_date") or "") >= (latest[key].get("observed_date") or ""):
                    latest[key] = {**row, "bookmaker": book["bookmaker"], "market": market}
    return list(latest.values())


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    speeches = load_speeches()
    years = sorted(speeches)

    with open(OUT / "word_counts_by_year.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "speaker", "word", "count"])
        for y in years:
            for word, n in sorted(collections.Counter(speeches[y]["tokens"]).items()):
                w.writerow([y, speeches[y]["speaker"], word, n])

    rows = []
    for sel in load_selections(2026):
        if sel["market"] != "word_said":
            continue
        counts = {y: count_occurrences(sel["selection"], speeches[y]["tokens"]) for y in years}
        said = [y for y in years if counts[y] > 0]
        last10 = years[-10:]
        rows.append({
            "bookmaker": sel["bookmaker"],
            "selection": sel["selection"],
            "accepted_forms": " | ".join(" ".join(f) for f in accepted_forms(sel["selection"])),
            "odds": sel["odds"],
            "observed_date": sel.get("observed_date"),
            "implied_prob": round(1 / sel["odds"], 4),
            "n_speeches": len(years),
            "n_said": len(said),
            "rate_all": round(len(said) / len(years), 4),
            "rate_last10": round(sum(counts[y] > 0 for y in last10) / len(last10), 4),
            "said_2024": int(counts.get(2024, 0) > 0),
            "said_2025": int(counts.get(2025, 0) > 0),
            "last_year_said": said[-1] if said else "",
            "years_said_last10": " ".join(str(y) for y in last10 if counts[y] > 0),
        })
    rows.sort(key=lambda r: (r["bookmaker"], r["odds"], r["selection"]))
    with open(OUT / "selections_2026.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(years)} speeches ({years[0]}-{years[-1]}), {len(rows)} selections for 2026")
    return 0


if __name__ == "__main__":
    sys.exit(main())
