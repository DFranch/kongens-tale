"""The pre-registered pick list: which selections to bet, at which price, before the speech. No stakes.

Usage: PYTHONPATH=src python scripts/picks.py DATE --books BOOK [BOOK ...] [--edge EDGE_CSV] [--own-view] [--panel-required] [--force]

Reads the probabilities of an edge table (default: the latest data/forecasts/2026/edge/edge_*.csv) and the
latest price of each selection at the named bookmakers (the first named wins a tie). A selection is picked when,
at that price,
  1. the betting rule (docs/locked-run-protocol.md) passes on v1 and v2, both alone and with the panel mixed in;
  2. the panel on its own is above the market's 1/odds, or the X13 view and the change-of-monarch reference pass as
     well (all six views agree);
  3. at the low end of v2's resampled range (10th percentile) the bet still breaks even: blended value above 1;
  4. with --own-view: the rule also passes on the view of the King's own speeches (X13, `p_v2_change`). The owner
     asked on 15 December 2026 for the King's speeches to weigh above Margrethe II's; X14 found no support for a
     larger weight in the blend itself (experiments/X14-own-speeches-weight.json), so the steer is applied here,
     from the list of 27 December on;
  5. with --panel-required: the panel on its own is above the market's 1/odds, with no way round it (the owner's
     steer of 10 December 2026). Rule 2's other route, all six views, is then closed: the six are
     close to one opinion, because all of them rest on the same word history (docs/review-2026-12-21.md).
Selections that share an accepted wording are picked once, at the higher value. Every selection that meets rule 1
is written, with `picked` = 1 or 0 and the rule it fails, so the list can be checked against what was left out.
`min_odds` is the lowest price at which rule 1 (and rule 4, with --own-view) still passes: below it, do not bet.

Writes predictions/2026/picks_<DATE>.csv and a run record. An existing pick file is never overwritten (it is a
pre-registration) unless --force is given. Prices change, so a rerun on later prices gives that day's list,
under a new date.
"""
from __future__ import annotations

import argparse
import csv
import shlex
import sys
from pathlib import Path

import forecast as v1   # scripts/forecast.py: panel weight

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
FOUR = ("v1", "v2", "v1_panel", "v2_panel")


def min_odds(views: dict[str, float], feats: dict[str, float], names: tuple[str, ...] = FOUR) -> float | None:
    for hundredths in range(101, int(betting.MAX_ODDS * 100) + 1):
        if all(betting.should_bet(views[v], hundredths / 100, feats) for v in names):
            return hundredths / 100
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("date")
    ap.add_argument("--books", nargs="+", required=True)
    ap.add_argument("--edge")
    ap.add_argument("--own-view", action="store_true")
    ap.add_argument("--panel-required", action="store_true")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()
    started_from = provenance.git_state()
    edge = (Path(args.edge).resolve() if args.edge
            else sorted((ROOT / "data/forecasts/2026/edge").glob("edge_*.csv"))[-1])
    out = ROOT / f"predictions/2026/picks_{args.date}.csv"
    if out.exists() and not args.force:
        sys.exit(f"{out} exists: a pick file is a pre-registration and is not overwritten (use --force)")

    best: dict[frozenset, tuple[str, float, str, str]] = {}
    for (book, forms), (date, odds, printed) in betting.latest_prices(2026).items():
        if book not in args.books:
            continue
        if forms not in best or odds > best[forms][1] or (
                odds == best[forms][1] and args.books.index(book) < args.books.index(best[forms][0])):
            best[forms] = (book, odds, printed, date)

    lines = []
    for r in csv.DictReader(edge.open(encoding="utf-8")):
        forms = frozenset(bt.accepted_forms(r["selection"]))
        if forms not in best:
            continue
        book, odds, printed, date = best[forms]
        feats = {"never_said": float(r["never_said"]), "opening_said": float(r["direct_signal"])}
        panel = float(r["p_panel"]) if r["p_panel"] else None
        views = {"v1": float(r["p_v1"]), "v2": float(r["p_v2"])}
        views["v1_panel"], views["v2_panel"] = v1.combine(views["v1"], panel), v1.combine(views["v2"], panel)
        if not all(betting.should_bet(views[v], odds, feats) for v in FOUR):
            continue
        x13 = float(r["p_v2_change"]) if r.get("p_v2_change") else None
        change = float(r["p_change_of_monarch"]) if r["p_change_of_monarch"] else None
        all_six = all(p is not None and betting.should_bet(p, odds, feats) for p in (x13, change))
        panel_above = panel is not None and panel > 1 / odds
        blended = min(betting.blended(views["v1_panel"], odds), betting.blended(views["v2_panel"], odds))
        value_low = betting.blended(float(r["p_low_v2"]), odds) * odds
        own_view = x13 is not None and betting.should_bet(x13, odds, feats)
        fails = (["panel below market"] if args.panel_required and not panel_above else
                 [] if panel_above or all_six else ["panel below market and not all six views"]) + \
                ([] if value_low > 1 else ["below break-even at the low end of v2's range"]) + \
                ([] if own_view or not args.own_view else ["fails the view of the King's own speeches"])
        lines.append({
            "selection": printed, "bookmaker": book, "odds": odds, "price_date": date,
            "min_odds": min_odds({**views, "own": x13 if x13 is not None else 0.0}, feats,
                                 FOUR + (("own",) if args.own_view else ())),
            "accepted_forms": " | ".join(" ".join(f) for f in sorted(forms)),
            "said_in_kings_new_year_speeches": r["said_in_kings_new_year_speeches"],
            "said_in_predecessors_last_ten": r["said_in_predecessors_last_ten"],
            "p_market": round(1 / odds, 4), "p_panel": "" if panel is None else round(panel, 4),
            **{f"p_{k}": round(p, 4) for k, p in views.items()},
            "p_v2_change": "" if x13 is None else round(x13, 4),
            "p_change_of_monarch": "" if change is None else round(change, 4),
            "p_blended": round(blended, 4), "value": round(blended * odds, 3), "value_low_v2": round(value_low, 3),
            "panel_above_market": int(panel_above), "all_six_views": int(all_six),
            "group": r["group"], "picked": int(not fails), "not_picked_because": "; ".join(fails)})
    # one pick per accepted wording
    top: dict[str, dict] = {}
    for line in lines:
        if line["picked"] and (line["group"] not in top or line["value"] > top[line["group"]]["value"]):
            top[line["group"]] = line
    for line in lines:
        if line["picked"] and top[line["group"]] is not line:
            line["picked"], line["not_picked_because"] = 0, "same wording picked at a higher value"
        del line["group"]
    lines.sort(key=lambda l: (-l["picked"], -l["value"]))
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(lines[0]))
        w.writeheader()
        w.writerows(lines)
    provenance.write_run_record(out.with_suffix(".run.json"),
                                shlex.join(["scripts/picks.py", args.date, "--books", *args.books,
                                            "--edge", str(edge.relative_to(ROOT))]
                                           + (["--own-view"] if args.own_view else [])
                                           + (["--panel-required"] if args.panel_required else [])),
                                [out], git=started_from)
    picked = [l for l in lines if l["picked"]]
    print(f"{len(picked)} picks of {len(lines)} selections passing the rule on all four views: "
          + ", ".join(f"{l['selection']} ({l['bookmaker']} {l['odds']}, not below {l['min_odds']})" for l in picked))
    return 0


if __name__ == "__main__":
    sys.exit(main())
