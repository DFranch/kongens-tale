"""Where the fixed betting rule would bet at the prices collected so far. Not a bet list.

Usage: PYTHONPATH=src python scripts/edge_table.py [YEAR]      (default 2026)

For every selection with a collected pre-speech price it puts the best price across bookmakers next to
each frozen model version (models/*.json) and applies the rule of docs/locked-run-protocol.md unchanged:
blend model and market half and half in log-odds, bet when blended probability x odds is above 1.15,
never above odds 50, and a never-said word only with a direct signal.

Writes data/forecasts/<YEAR>/edge/edge_<date of the latest price collection>.csv, one row per selection:
  value_<version>          blended probability x odds, with the model alone (the rule as it was tested)
  passes_<version>         1 if the rule would bet
  value_<version>_panel, passes_<version>_panel    the same with the language-model panel mixed in (untested)
  group                    selections that share an accepted wording (the same word offered in two spellings);
  best_in_group            1 for the one with the highest value_v1 in its group. Bet a group once at most.
Prices move and lists change until the speech; the table is a reading aid for the day the prices were collected.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import forecast as v1   # scripts/forecast.py: panel file and panel weight

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent


def collection_date(year: int) -> str:
    """Latest collection date among the market files that hold prices for the year."""
    dates = []
    for path in sorted((ROOT / "data/markets").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("bookmakers") or [data]:
            if any(o.get("speech_year") == year for o in book.get("odds", [])):
                dates.append(book.get("collected_at") or data.get("collected_at") or "")
    return max(dates)[:10]


def main() -> int:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    started_from = provenance.git_state()
    prices = betting.real_prices(year)
    versions = {p.stem: json.loads(p.read_text(encoding="utf-8")) for p in sorted((ROOT / "models").glob("v*.json"))}
    # the same selections as the forecasts, so the probabilities are the ones in the forecast files
    count_markets, combos = v1.other_markets(year)
    listed = bt.selections_from_2026_lists()
    extra = sorted({c["word"] for c in count_markets} | {w for c in combos for w in c["words"]})
    known = {frozenset(bt.accepted_forms(s)) for s in listed}
    selections = listed + [w for w in extra if frozenset(bt.accepted_forms(w)) not in known]
    panel = v1.load_panel(ROOT / f"data/forecasts/{year}")
    rows = {name: {frozenset(bt.accepted_forms(r.selection)): r for r in ex.forecast(model["spec"], year, selections)}
            for name, model in versions.items()}

    # selections that share an accepted wording form one group
    group_of: dict[frozenset, int] = {}
    seen: dict[tuple, int] = {}
    for forms in sorted(prices, key=lambda f: prices[f]["selection"]):
        hit = sorted({seen[f] for f in forms if f in seen})
        gid = hit[0] if hit else len(set(group_of.values()))
        for other, g in list(group_of.items()):
            if g in hit[1:]:
                group_of[other] = gid
        for f in list(seen):
            if seen[f] in hit[1:]:
                seen[f] = gid
        group_of[forms] = gid
        seen.update({f: gid for f in forms})

    table = []
    for forms, price in prices.items():
        if forms not in rows["v1"]:
            continue
        first = rows["v1"][forms]
        odds = price["odds"]
        line = {"selection": price["selection"], "bookmaker": price["bookmaker"], "odds": odds,
                "bookmakers_with_price": price["n_books"], "never_said": int(first.feats["never_said"]),
                "direct_signal": int(betting.has_direct_signal(first.feats)),
                "p_market": round(1 / odds, 4), "p_panel": "" if forms not in panel else round(panel[forms], 4),
                "group": group_of[forms]}
        for name in versions:
            r = rows[name][forms]
            with_panel = v1.combine(r.preds["p"], panel.get(forms))
            line.update({f"p_{name}": round(r.preds["p"], 4),
                         f"value_{name}": round(betting.blended(r.preds["p"], odds) * odds, 3),
                         f"passes_{name}": int(betting.should_bet(r.preds["p"], odds, r.feats)),
                         f"value_{name}_panel": round(betting.blended(with_panel, odds) * odds, 3),
                         f"passes_{name}_panel": int(betting.should_bet(with_panel, odds, r.feats))})
        table.append(line)
    best = {}
    for line in table:
        if line["group"] not in best or line["value_v1"] > best[line["group"]]["value_v1"]:
            best[line["group"]] = line
    for line in table:
        line["best_in_group"] = int(best[line["group"]] is line)
    table.sort(key=lambda l: (-max(l[f"value_{name}"] for name in versions), l["selection"]))

    out = ROOT / f"data/forecasts/{year}/edge/edge_{collection_date(year)}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    provenance.write_run_record(out.with_suffix(".run.json"), f"scripts/edge_table.py {year}", [out], git=started_from)
    for name in versions:
        passing = [l for l in table if l[f"passes_{name}"] and l["best_in_group"]]
        print(f"{name}: the rule passes for {len(passing)} of {len(table)} priced selections: "
              + ", ".join(f"{l['selection']} ({l['odds']})" for l in passing))
    return 0


if __name__ == "__main__":
    sys.exit(main())
