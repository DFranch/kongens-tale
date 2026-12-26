"""Everything the project knows about a word: speech history, the 2026 forecast, the panel's reasons, the odds.

Usage: python scripts/word.py WORD [WORD ...]          (quote phrases: python scripts/word.py "dronning mary")

Read only, standard library only. Bookmakers print the same word in different ways ("Terror/-en",
"Terror / Terroren"), so forecasts, panel answers and odds are joined on the accepted forms, which
src/kongens_tale/settlement.py works out from the printed name. The columns behind it are explained in
docs/data-dictionary.md.
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from kongens_tale.settlement import accepted_forms, tokenize   # noqa: E402

SIGNALS = (("in_government_text", "this year's government texts"), ("in_news_signals", "this year's dated news signals"),
           ("in_kings_other_speeches", "the King's other speeches"))


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def latest(folder: str, pattern: str, skip: str = "\0") -> Path:
    """Newest dated file: the date is the last part of the name."""
    return max((p for p in (ROOT / folder).glob(pattern) if skip not in p.name), key=lambda p: p.stem.rsplit("_", 1)[1])


def key(printed_name: str) -> frozenset:
    return frozenset(accepted_forms(printed_name))


def times(tokens: list[str], phrase: list[str]) -> int:
    n = len(phrase)
    return sum(tokens[i:i + n] == phrase for i in range(len(tokens) - n + 1))


def history(word: str, speeches: dict[int, list[str]]) -> None:
    phrase = tokenize(word)
    said = {y: n for y, tokens in speeches.items() if (n := times(tokens, phrase))}
    print(f"  history   this exact wording: {len(said)} of {len(speeches)} New Year's speeches since 1972 (1979 is missing)")
    if said:
        print("            " + ", ".join(str(y) if n == 1 else f"{y} (x{n})" for y, n in said.items()))
    if len(phrase) == 1 and len(phrase[0]) >= 4:
        others = defaultdict(list)
        for y, tokens in speeches.items():
            for token in set(tokens):
                if phrase[0] in token and token != phrase[0]:
                    others[token].append(y)
        shown = sorted(others.items(), key=lambda t: (-len(t[1]), t[0]))
        if shown:
            print("  not counted above, other forms and compounds: "
                  + "; ".join(f"{t} {', '.join(map(str, ys)) if len(ys) <= 6 else f'{len(ys)} speeches'}" for t, ys in shown[:12])
                  + (f"; and {len(shown) - 12} more" if len(shown) > 12 else ""))


def pct(value: str) -> str:
    return "-" if value in ("", None) else f"{100 * float(value):.1f}%"


def main() -> int:
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) > 1 else 2
    speeches = {int(p.stem): tokenize(p.read_text(encoding="utf-8"))
                for p in sorted((ROOT / "data/raw/speeches/text").glob("*.txt")) if int(p.stem) >= 1972}
    v2 = {r["selection"]: r["p_v2"] for r in read(ROOT / "data/forecasts/2026-v2/word_probabilities.csv")}
    panel = {key(r["selection"]): r for path in (latest("data/forecasts/2026/panel", "panel_added_*.csv"),
                                                 latest("data/forecasts/2026/panel", "panel_*.csv", skip="added")) for r in read(path)}
    edge_path = latest("data/forecasts/2026/edge", "edge_*.csv")
    odds = {}
    for r in read(edge_path):
        if key(r["selection"]) not in odds or float(r["odds"]) > float(odds[key(r["selection"])]["odds"]):
            odds[key(r["selection"])] = r
    listed = [(r, v2[r["selection"]], r["p_forecast"], "") for r in read(ROOT / "data/forecasts/2026/word_probabilities.csv")]
    listed += [(r, r["p_v2"], r["p_forecast_E4"], " (added to the lists after 7 December)")
               for r in read(ROOT / "data/forecasts/2026/added_selections.csv")]
    for word in sys.argv[1:]:
        print(f"\n{word}")
        history(word, speeches)
        wanted = tuple(tokenize(word))
        hits = [h for h in listed if wanted in key(h[0]["selection"])]
        if not hits:
            near = sorted({h[0]["selection"] for h in listed if word.lower() in h[0]["accepted_forms"].lower()})
            print("  forecast  none: this wording is on no list" + (f". Close: {', '.join(near[:8])}" if near else ""))
        for row, second, forecast, note in hits:
            name, answer = row["selection"], panel.get(key(row["selection"]), {})
            print(f"  forecast  '{name}'{note}: {pct(forecast)}   counts if said: {row['accepted_forms']}")
            print(f"            mix of the statistical model {pct(row['p_E4'])} (v1, weight 2/3) and the panel {pct(row['p_panel'])} (1/3) in log-odds."
                  f" Second opinion v2: {pct(second)}")
            if "p_B3" in row:
                on = [text for column, text in SIGNALS if row[column] == "1"]
                print(f"            model saw: said in {row['said_in_last_10']} of the last ten speeches, "
                      f"{'also' if row['said_last_year'] == '1' else 'not'} in the last one; "
                      f"found in {', '.join(on) if on else 'none of this year' + chr(39) + 's texts'}. History alone (B3): {pct(row['p_B3'])}")
            for member in ("P1", "P2", "P3"):
                if answer.get(f"p_{member}"):
                    print(f"            panel {member} {pct(answer[f'p_{member}'])}: {answer[f'reason_{member}'] or '(no reason written)'}")
            if answer.get("carried_over_from"):
                print(f"            the panel's figure is kept from {answer['carried_over_from']}: the members of the last round were not blind to this word")
            if key(name) in odds:
                o = odds[key(name)]
                print(f"  odds      {o['odds']} at {o['bookmaker']}, or {pct(o['p_market'])} with the bookmaker's margin left in ({edge_path.name})")
            else:
                print(f"  odds      none for exactly these forms in {edge_path.name}")
    print("\nForecast committed before the speech of 31 December 2026. Not betting advice.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
