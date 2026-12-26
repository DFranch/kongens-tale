"""Where the fixed betting rule would bet at the prices collected so far. Not a bet list.

Usage: PYTHONPATH=src python scripts/edge_table.py [YEAR]      (default 2026)

For every selection with a collected pre-speech price it puts the best price across bookmakers next to
each frozen model version (models/*.json) and applies the rule of docs/locked-run-protocol.md unchanged:
blend model and market half and half in log-odds, bet when blended probability x odds is above 1.15,
never above odds 50, and a never-said word only with a direct signal.

Writes data/forecasts/<YEAR>/edge/edge_<date of the latest price collection or panel round>.csv, one row per selection:
  value_<version>          blended probability x odds, with the model alone (the rule as it was tested)
  passes_<version>         1 if the rule would bet
  value_<version>_panel, passes_<version>_panel    the same with the language-model panel mixed in (untested)
  p_low_<version>, p_high_<version>, value_low_<version>
                           the version refitted 200 times on past years drawn with replacement (fixed seed):
                           10th and 90th percentile of its probability, and the value at the low end. A wide
                           range means the number rests on a few past years
  said_in_kings_new_year_speeches, said_in_predecessors_last_ten
                           in how many of the present King's own New Year's speeches the selection was said,
                           and in how many of the last ten of his predecessor
  p_change_of_monarch, value_change_of_monarch, passes_change_of_monarch
                           what those two counts alone gave at the one earlier change of monarch (1972), fitted
                           on every word of the third speech after it (results/monarch_change_words.csv). No
                           topics, no word properties: a reference for how fast a new monarch's own habits take
                           over. Empty when the predecessor did not say the selection in the last ten speeches
  group                    selections that share an accepted wording (the same word offered in two spellings);
  best_in_group            1 for the one with the highest value_v1 in its group. Bet a group once at most.
Prices move and lists change until the speech; the table is a reading aid for the day the prices were collected.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np

import forecast as v1   # scripts/forecast.py: panel file and panel weight

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
RESAMPLES = 200


def collection_date(year: int) -> str:
    """Latest collection date among the market files that hold prices for the year."""
    dates = []
    for path in sorted((ROOT / "data/markets").glob("*.json")) + sorted((ROOT / "data/markets/snapshots").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("bookmakers") or [data]:
            if any(o.get("speech_year") == year for o in book.get("odds", [])):
                dates.append(book.get("collected_at") or data.get("collected_at") or "")
    return max(dates)[:10]


def panel_date(year: int) -> str:
    """Date of the latest panel round, so that a new round on unchanged prices does not overwrite the earlier table."""
    return max((p.stem.rsplit("_", 1)[1] for p in (ROOT / f"data/forecasts/{year}/panel").glob("panel_*.csv")), default="")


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
    # selections priced after the stand-in vocabulary was fixed: forecast, never trained on
    taken = {frozenset(bt.accepted_forms(s)) for s in selections}
    added = [s for s in bt.added_selections() if frozenset(bt.accepted_forms(s)) not in taken]
    rows = {name: {frozenset(bt.accepted_forms(r.selection)): r
                   for r in ex.forecast(model["spec"], year, selections, resamples=RESAMPLES, seed=0, added=added)}
            for name, model in versions.items()}
    added_forms = {frozenset(bt.accepted_forms(s)) for s in added}
    corpus = bt.load_corpus(year)
    own_years = [y for y in corpus.years if y >= bt.FIRST_FREDERIK_YEAR]
    before_years = [y for y in corpus.years if y < bt.FIRST_FREDERIK_YEAR][-10:]
    index = {y: (corpus.tokens(y), bt.index_tokens(corpus.tokens(y))) for y in own_years + before_years}
    relation = ex.change_of_monarch_relation(1972, len(own_years)) if 1 <= len(own_years) <= 4 else None
    # X13 (experiments/X13-change-of-monarch-blend.json): v2 blended with the share relation fitted on 1973-1981
    seventies = bt.load_corpus(1981, 1947)
    share_relation = (ex.share_relation(seventies, 1972, [y for y in seventies.years if 1972 < y <= 1981])
                      if own_years else None)

    def said_in(selection: str, years: list[int]) -> int:
        return sum(bool(bt.fast_count(bt.forms_in_year(selection, y, year), *index[y])) for y in years)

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
                "said_in_kings_new_year_speeches": f"{said_in(price['selection'], own_years)} of {len(own_years)}",
                "said_in_predecessors_last_ten": f"{said_in(price['selection'], before_years)} of {len(before_years)}",
                "p_market": round(1 / odds, 4), "p_panel": "" if forms not in panel else round(panel[forms], 4),
                "group": group_of[forms], "added_after_lists": int(forms in added_forms)}
        for name in versions:
            r = rows[name][forms]
            with_panel = v1.combine(r.preds["p"], panel.get(forms))
            low, high = (float(v) for v in np.percentile(r.preds["resampled"], [10, 90]))
            line.update({f"p_{name}": round(r.preds["p"], 4), f"p_low_{name}": round(low, 4),
                         f"p_high_{name}": round(high, 4),
                         f"value_low_{name}": round(betting.blended(low, odds) * odds, 3),
                         f"value_{name}": round(betting.blended(r.preds["p"], odds) * odds, 3),
                         f"passes_{name}": int(betting.should_bet(r.preds["p"], odds, r.feats)),
                         f"value_{name}_panel": round(betting.blended(with_panel, odds) * odds, 3),
                         f"passes_{name}_panel": int(betting.should_bet(with_panel, odds, r.feats))})
        earlier = said_in(price["selection"], before_years)
        p_change = relation(earlier, said_in(price["selection"], own_years)) if relation and earlier else None
        line.update({"p_change_of_monarch": "" if p_change is None else round(p_change, 4),
                     "value_change_of_monarch": "" if p_change is None else round(betting.blended(p_change, odds) * odds, 3),
                     "passes_change_of_monarch": "" if p_change is None else int(betting.should_bet(p_change, odds, first.feats))})
        if share_relation and "v2" in rows:
            r2 = rows["v2"][forms]
            p_x13 = (ex.x13_blend(r2.preds["p"], share_relation(earlier / len(before_years),
                                                                said_in(price["selection"], own_years) / len(own_years)))
                     if earlier else r2.preds["p"])
            line.update({"p_v2_change": round(p_x13, 4),
                         "value_v2_change": round(betting.blended(p_x13, odds) * odds, 3),
                         "passes_v2_change": int(betting.should_bet(p_x13, odds, r2.feats))})
        table.append(line)
    best = {}
    for line in table:
        if line["group"] not in best or line["value_v1"] > best[line["group"]]["value_v1"]:
            best[line["group"]] = line
    for line in table:
        line["best_in_group"] = int(best[line["group"]] is line)
    table.sort(key=lambda l: (-max(l[f"value_{name}"] for name in versions), l["selection"]))

    out = ROOT / f"data/forecasts/{year}/edge/edge_{max(collection_date(year), panel_date(year))}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(table[0]))
        w.writeheader()
        w.writerows(table)
    provenance.write_run_record(out.with_suffix(".run.json"), f"scripts/edge_table.py {year}", [out], git=started_from)
    for name in versions:
        passing = [l for l in table if l[f"passes_{name}"] and l["best_in_group"]]
        firm = [l for l in passing if l[f"value_low_{name}"] > betting.EDGE]
        print(f"{name}: the rule passes for {len(passing)} of {len(table)} priced selections; "
              f"{len(firm)} still pass at the low end of the range: "
              + ", ".join(f"{l['selection']} ({l['odds']}; King's own speeches {l['said_in_kings_new_year_speeches']})"
                          for l in firm))
    if table and "passes_v2_change" in table[0]:
        passing = [l for l in table if l["passes_v2_change"] and l["best_in_group"]]
        print(f"v2 + change of monarch (X13): the rule passes for {len(passing)}: "
              + ", ".join(f"{l['selection']} ({l['odds']})" for l in passing))
    agreed = [l for l in table if l["best_in_group"] and all(l[f"passes_{name}"] for name in versions)
              and l["passes_change_of_monarch"] == 1]
    print("Pass for every version and for the change-of-monarch reference: "
          + (", ".join(f"{l['selection']} ({l['odds']}; with panel: "
                       f"{'passes' if all(l[f'passes_{n}_panel'] for n in versions) else 'does not pass'})" for l in agreed) or "none"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
