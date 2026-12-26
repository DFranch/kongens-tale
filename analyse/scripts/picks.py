"""The pre-registered pick list: which selections to bet, at which price, before the speech. No stakes.

Usage: PYTHONPATH=src python scripts/picks.py DATE --books BOOK [BOOK ...] [--edge EDGE_CSV] [--own-view] [--panel-required]
                                               [--moves-since DATE] [--force]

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
`min_odds` is the lowest price at which every rule in force still passes: below it, do not bet. (Until 26 December 2026
it tested rule 1 and rule 4 only, so it was too low for most picks.)
`odds_before` is the same bookmaker's price in its collection before this one, or with --moves-since its last one up to
that date (empty if it had none); `odds_move` is the ratio between the two; `passes_at_odds_before` = 0 marks a selection
that passes only because the price went up. These three only report (PLAN.md, section 10 step 6: a sharp move against us
is a warning). They never change `picked`.

Writes predictions/2026/picks_<DATE>.csv and a run record. An existing pick file is never overwritten (it is a
pre-registration) unless --force is given. Prices change, so a rerun on later prices gives that day's list,
under a new date.
"""
from __future__ import annotations

import argparse
import csv
import json
import shlex
import sys
from pathlib import Path

import forecast as v1   # scripts/forecast.py: panel weight

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
FOUR = ("v1", "v2", "v1_panel", "v2_panel")


def failures(views: dict[str, float | None], odds: float, feats: dict[str, float],
             own_view: bool = False, panel_required: bool = False) -> list[str]:
    """The rules a selection fails at a price; empty when it is a pick. Rule 1 failing is reported alone.

    views: v1, v2, v1_panel, v2_panel, panel, low_v2 (10th percentile), x13 and change (the last two and the panel may be None)."""
    def passes(p: float | None) -> bool:
        return p is not None and betting.should_bet(p, odds, feats)

    if not all(passes(views[v]) for v in FOUR):
        return ["fails the betting rule"]
    panel_above = views["panel"] is not None and views["panel"] > 1 / odds
    fails = []
    if panel_required and not panel_above:
        fails.append("panel below market")
    elif not panel_above and not (passes(views["x13"]) and passes(views["change"])):
        fails.append("panel below market and not all six views")
    if betting.blended(views["low_v2"], odds) * odds <= 1:
        fails.append("below break-even at the low end of v2's range")
    if own_view and not passes(views["x13"]):
        fails.append("fails the view of the King's own speeches")
    return fails


def min_odds(views: dict[str, float | None], feats: dict[str, float],
             own_view: bool = False, panel_required: bool = False) -> float | None:
    """The lowest price at which the selection is still a pick."""
    for hundredths in range(101, int(betting.MAX_ODDS * 100) + 1):
        if not failures(views, hundredths / 100, feats, own_view, panel_required):
            return hundredths / 100
    return None


def price_before(rows: list[dict], book: str, forms: frozenset, date: str, since: str | None = None) -> float | None:
    """The bookmaker's latest price observed before `date` (and not after `since`), if it had one.

    rows: price rows of the collected files in date order, each with its `bookmaker`."""
    found = None
    for o in rows:
        day = o.get("observed_date") or ""
        if (o["bookmaker"] == book and "" < day < date and (since is None or day <= since)
                and (found is None or day >= found[0]) and frozenset(bt.accepted_forms(o["selection"])) == forms):
            found = (day, float(o["odds"]))
    return found[1] if found else None


def collected_rows(year: int) -> list[dict]:
    """Every word price collected for the year, one row per collection."""
    rows = []
    for path in sorted(betting.MARKETS.glob("*.json")) + sorted((betting.MARKETS / "snapshots").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("bookmakers") or [data]:
            rows += [{**o, "bookmaker": book["bookmaker"]} for o in book.get("odds", [])
                     if o.get("speech_year") == year and o.get("market", "word_said") == "word_said" and o.get("odds")]
    return rows


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("date")
    ap.add_argument("--books", nargs="+", required=True)
    ap.add_argument("--edge")
    ap.add_argument("--own-view", action="store_true")
    ap.add_argument("--panel-required", action="store_true")
    ap.add_argument("--moves-since", metavar="DATE",
                    help="compare prices with the last collection up to this date, so a jump is not forgotten a day later")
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

    collected = collected_rows(2026)
    unknown = dict(best)
    lines = []
    for r in csv.DictReader(edge.open(encoding="utf-8")):
        forms = frozenset(bt.accepted_forms(r["selection"]))
        if forms not in best:
            continue
        book, odds, printed, date = best[forms]
        unknown.pop(forms, None)
        feats = {"never_said": float(r["never_said"]), "opening_said": float(r["direct_signal"])}
        panel = float(r["p_panel"]) if r["p_panel"] else None
        x13 = float(r["p_v2_change"]) if r.get("p_v2_change") else None
        change = float(r["p_change_of_monarch"]) if r["p_change_of_monarch"] else None
        views = {"v1": float(r["p_v1"]), "v2": float(r["p_v2"]), "panel": panel, "low_v2": float(r["p_low_v2"]),
                 "x13": x13, "change": change}
        views["v1_panel"], views["v2_panel"] = v1.combine(views["v1"], panel), v1.combine(views["v2"], panel)
        fails = failures(views, odds, feats, args.own_view, args.panel_required)
        if fails == ["fails the betting rule"]:
            continue
        all_six = all(p is not None and betting.should_bet(p, odds, feats) for p in (x13, change))
        blended = min(betting.blended(views["v1_panel"], odds), betting.blended(views["v2_panel"], odds))
        value_low = betting.blended(views["low_v2"], odds) * odds
        before = price_before(collected, book, forms, date, args.moves_since)
        lines.append({
            "selection": printed, "bookmaker": book, "odds": odds, "price_date": date,
            "min_odds": min_odds(views, feats, args.own_view, args.panel_required),
            "odds_before": "" if before is None else before,
            "odds_move": "" if before is None else round(odds / before, 2),
            "passes_at_odds_before": "" if before is None else
            int(not failures(views, before, feats, args.own_view, args.panel_required)),
            "accepted_forms": " | ".join(" ".join(f) for f in sorted(forms)),
            "said_in_kings_new_year_speeches": r["said_in_kings_new_year_speeches"],
            "said_in_predecessors_last_ten": r["said_in_predecessors_last_ten"],
            "p_market": round(1 / odds, 4), "p_panel": "" if panel is None else round(panel, 4),
            **{f"p_{k}": round(views[k], 4) for k in FOUR},
            "p_v2_change": "" if x13 is None else round(x13, 4),
            "p_change_of_monarch": "" if change is None else round(change, 4),
            "p_blended": round(blended, 4), "value": round(blended * odds, 3), "value_low_v2": round(value_low, 3),
            "panel_above_market": int(panel is not None and panel > 1 / odds), "all_six_views": int(all_six),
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
                                           + (["--panel-required"] if args.panel_required else [])
                                           + (["--moves-since", args.moves_since] if args.moves_since else [])),
                                [out], git=started_from)
    picked = [l for l in lines if l["picked"]]
    print(f"{len(picked)} picks of {len(lines)} selections passing the rule on all four views: "
          + ", ".join(f"{l['selection']} ({l['bookmaker']} {l['odds']}, not below {l['min_odds']})" for l in picked))
    for l in picked:
        if l["passes_at_odds_before"] == 0:
            print(f"WARNING: {l['selection']} is picked only because {l['bookmaker']} went from {l['odds_before']} to "
                  f"{l['odds']} (x{l['odds_move']}). PLAN.md section 10 step 6: a sharp move against us is a warning")
    if unknown:
        print("Priced but without a forecast, so not considered: "
              + ", ".join(sorted(f"{printed} ({book} {odds})" for book, odds, printed, _ in unknown.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
