"""Everything the project knows about a word: speech history, the 2026 forecast, the panel's reasons, the odds.

Usage: python scripts/word.py WORD [WORD ...]          (quote phrases: python scripts/word.py "dronning mary")

Read only, standard library only. A word on the bookmakers' lists is found by its accepted forms (the exact
wordings that count), not by the printed name, because bookmakers print the same word in different ways.
Meant for a quick answer; the columns are explained in docs/data-dictionary.md.
"""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def latest(folder: str, pattern: str) -> Path:
    """Newest dated file: the date is the last part of the name."""
    return max((ROOT / folder).glob(pattern), key=lambda p: p.stem.rsplit("_", 1)[1])


def counts(text: str, wording: str) -> int:
    return len(re.findall(rf"(?<![\w-]){re.escape(wording)}(?![\w-])", text, flags=re.IGNORECASE))


def history(wording: str) -> None:
    said, speeches = {}, 0
    for path in sorted((ROOT / "data/raw/speeches/text").glob("*.txt")):
        if int(path.stem) >= 1972:
            speeches += 1
            n = counts(re.sub(r"\s+", " ", path.read_text(encoding="utf-8")), wording)
            if n:
                said[path.stem] = n
    print(f"  history   said in {len(said)} of {speeches} New Year's speeches since 1972 (1979 missing), this exact wording")
    if said:
        print("            " + ", ".join(y if n == 1 else f"{y} (x{n})" for y, n in said.items()))


def pct(value: str) -> str:
    return "-" if value in ("", None) else f"{100 * float(value):.1f}%"


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    v2 = {r["accepted_forms"]: r for r in read(ROOT / "data/forecasts/2026-v2/word_probabilities.csv")}
    panel = {r["selection"]: r for r in read(latest("data/forecasts/2026/panel", "panel_added_*.csv"))}
    panel.update({r["selection"]: r for r in read(max(
        (p for p in (ROOT / "data/forecasts/2026/panel").glob("panel_*.csv") if "added" not in p.stem),
        key=lambda p: p.stem.rsplit("_", 1)[1]))})
    edge_path = latest("data/forecasts/2026/edge", "edge_*.csv")
    odds = {r["selection"]: r for r in read(edge_path)}
    listed = []
    for r in read(ROOT / "data/forecasts/2026/word_probabilities.csv"):
        listed.append((r, r["p_E4"], v2[r["accepted_forms"]]["p_v2"], r["p_panel"], r["p_forecast"], ""))
    for r in read(ROOT / "data/forecasts/2026/added_selections.csv"):
        listed.append((r, r["p_E4"], r["p_v2"], r["p_panel"], r["p_forecast_E4"], " (priced after 7 December, not trained on)"))
    for word in sys.argv[1:]:
        print(f"\n{word}")
        history(word)
        hits = [h for h in listed if word.lower() in h[0]["accepted_forms"].lower().split(" | ")]
        if not hits:
            near = sorted({h[0]["selection"] for h in listed if word.lower() in h[0]["accepted_forms"].lower()})
            print("  forecast  none: no bookmaker list had this exact wording" + (f". Close: {', '.join(near[:8])}" if near else ""))
        for row, v1, second, p_panel, forecast, note in hits:
            name = row["selection"]
            print(f"  forecast  '{name}'{note}: {pct(forecast)}   [counts if said: {row['accepted_forms']}]")
            print(f"            = statistical model v1 {pct(v1)} (weight 2/3) and panel {pct(p_panel)} (1/3), mixed in log-odds; v2 says {pct(second)}")
            for member in ("P1", "P2", "P3"):
                p = panel.get(name, {})
                if p.get(f"p_{member}"):
                    print(f"            panel {member} {pct(p[f'p_{member}'])}: {p[f'reason_{member}'] or '(no reason written)'}")
            if p := panel.get(name, {}).get("carried_over_from"):
                print(f"            (the panel figure is carried over from the round of {p}: the members of the last round were not blind to this word)")
            if name in odds:
                o = odds[name]
                print(f"  odds      {o['odds']} at {o['bookmaker']}, i.e. {pct(o['p_market'])} with the bookmaker's margin left in ({edge_path.name})")
            else:
                print(f"  odds      none under this printed name in {edge_path.name}; the same word may be printed differently")
    print("\nCommitted before the speech of 31 December 2026. Not betting advice.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
