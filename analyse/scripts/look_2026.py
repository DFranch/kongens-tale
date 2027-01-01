"""The looks behind docs/learnings-2026.md: what separated hits from misses in the 2026 speech.

Usage: PYTHONPATH=src python scripts/look_2026.py

Read only. Made AFTER the speech, on years already seen: ideas to test, not results. Nothing here may be quoted as
the performance of a rule. Needs the 2026 post-mortem files and the texts of the King's other speeches.
"""
from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

from kongens_tale.settlement import accepted_forms, count_occurrences, tokenize

ROOT = Path(__file__).resolve().parent.parent
VOICE = ROOT / "data/raw/kings-voice"


def read(name: str) -> list[dict]:
    with (ROOT / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def line(label: str, bets: list[tuple[str, float, int]]) -> None:
    """bets: (selection, odds, said), one unit each."""
    if bets:
        back = sum(o * s for _, o, s in bets)
        print(f"  {label:58s} {len(bets):3d} bets, {sum(s for *_, s in bets):2d} won (the odds say "
              f"{sum(1 / o for _, o, _ in bets):4.1f}), return {back / len(bets) - 1:+.2f}")


def main() -> int:
    speech = {int(p.stem): tokenize(p.read_text(encoding="utf-8"))
              for p in (ROOT / "data/raw/speeches/text").glob("*.txt") if int(p.stem) >= 1972}
    said = lambda sel, year: int(count_occurrences(sel, speech[year]) > 0)
    manifest = json.loads((VOICE / "manifest.json").read_text(encoding="utf-8"))
    other = {y: [tokenize((VOICE / e["text_file"]).read_text(encoding="utf-8")) for e in manifest
                 if e.get("text_file") and e["language"] == "da" and e["speaker"] == "Frederik X"
                 and f"{y}-01-01" <= e["date"] <= f"{y}-12-20"] for y in (2024, 2025, 2026)}
    in_other = lambda sel, year: sum(count_occurrences(sel, t) > 0 for t in other[year])
    scored = read("data/forecasts/2026/postmortem/selections.csv")
    edge = read("data/forecasts/2026/edge/edge_2026-12-27.csv")

    print("1. The selections that passed the betting rule on 27 December, by the extra conditions of scripts/picks.py")
    passed = read("predictions/2026/picks_2026-12-27.csv")
    bet = lambda rows: [(p["selection"], float(p["odds"]), said(p["selection"], 2026)) for p in rows]
    line("all that passed", bet(passed))
    line("kept by the rules", bet([p for p in passed if p["picked"] == "1"]))
    five = [float(p["p_blended"]) for p in passed if p["picked"] == "1" and not p["selection"].startswith("Rigshospitalet")]
    chance = [1.0]   # chance[k]: exactly k of the registered five said, if their blended estimates were right and independent
    for p in five:
        chance = [a * (1 - p) + b * p for a, b in zip(chance + [0.0], [0.0] + chance)]
    print(f"  the registered five: {sum(five):.1f} wins expected by the blend, chance of three or more {sum(chance[3:]):.0%}")
    for reason in ("panel below market", "below break-even", "fails the view of the King's own"):
        line(f"thrown out by '{reason}'", bet([p for p in passed if reason in p["not_picked_because"]]))
    panel = [p for p in passed if p["panel_above_market"] == "1"]
    line("only condition: panel above the market", bet(panel))
    line("panel above the market, and in his other speeches", bet([p for p in panel if in_other(p["selection"], 2026)]))

    print("\n2. v1's bets, by whether the word was in the King's other Danish speeches of the year (to 20 December)")
    bets = {2025: [(r["selection"], float(r["odds"])) for r in read("data/forecasts/simulations/2025/bets.csv")
                   if r["bet_v1"] == "1" and r["prices"] == "best price across bookmakers"],
            2026: [(r["selection"], float(r["odds"])) for r in edge if r["best_in_group"] == "1" and r["passes_v1"] == "1"]}
    for label, want in (("in them", True), ("not in them", False)):
        both = []
        for year, rows in bets.items():
            part = [(s, o, said(s, year)) for s, o in rows if bool(in_other(s, year)) == want]
            line(f"{year}, {label}", part)
            both += part
        line(f"both years, {label}", both)
    print("  Listed selections said in 1-3 of the last ten speeches, and how many came:")
    listed, forms = [], set()
    for r in read("data/forecasts/2026/word_probabilities.csv"):
        if frozenset(accepted_forms(r["selection"])) not in forms and not r["selection"].isdigit():
            forms.add(frozenset(accepted_forms(r["selection"])))
            listed.append(r["selection"])
    for year in other:
        last = [y for y in sorted(speech) if y < year][-10:]
        rare = [s for s in listed if 1 <= sum(said(s, y) for y in last) <= 3]
        yes, no = ([said(s, year) for s in rare if bool(in_other(s, year)) == w] for w in (True, False))
        print(f"    {year} ({len(other[year])} other speeches): in them {sum(yes)} of {len(yes)}, not in them {sum(no)} of {len(no)}")

    print("\n3. The panel against v1 (one selection per wording group)")
    group = {frozenset(accepted_forms(r["selection"])): r["group"] for r in edge}
    first: dict[str, dict] = {}
    for r in scored:
        first.setdefault(group.get(frozenset(accepted_forms(r["selection"])), r["selection"]), r)
    gap = lambda r: float(r["p_panel"]) - float(r["p_v1"])
    for label, keep in (("panel at least 20 points higher", lambda r: gap(r) >= .2), ("panel at least 20 points lower", lambda r: gap(r) <= -.2)):
        rows = [r for r in first.values() if keep(r)]
        print(f"  {label}: {len(rows)} selections, {sum(int(r['said']) for r in rows)} said; expected by v1 "
              f"{sum(float(r['p_v1']) for r in rows):.1f}, panel {sum(float(r['p_panel']) for r in rows):.1f}, "
              f"forecast {sum(float(r['p_v1+panel']) for r in rows):.1f}")
    logit = lambda p: math.log(min(max(p, 1e-4), 1 - 1e-4) / (1 - min(max(p, 1e-4), 1 - 1e-4)))
    base = [r for r in scored if r["p_baseline"]]
    for w in (0, 1 / 3, .5, 2 / 3, 1):
        ps = [1 / (1 + math.exp(-(1 - w) * logit(float(r["p_v1"])) - w * logit(float(r["p_panel"])))) for r in base]
        print(f"  log loss with panel weight {w:.2f}: {-sum(math.log(p if r['said'] == '1' else 1 - p) for p, r in zip(ps, base)) / len(base):.4f}")

    print("\n4. Said in both 2024 and 2025")
    both = [r for r in first.values() if said(r["selection"], 2024) and said(r["selection"], 2025)]
    print(f"  {len(both)} selections, {sum(int(r['said']) for r in both)} said again in 2026; the forecast expected "
          f"{sum(float(r['p_v1+panel']) for r in both):.1f}")
    print("  said all three times:", ", ".join(f"{r['selection']} ({float(r['p_v1']):.2f}/{float(r['p_panel']):.2f})" for r in both if r["said"] == "1"))
    print("  did not come back:   ", ", ".join(f"{r['selection']} ({float(r['p_v1']):.2f}/{float(r['p_panel']):.2f})" for r in both if r["said"] == "0"))
    print("  (v1 / panel)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
