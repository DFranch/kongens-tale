"""What would the fixed betting rule have earned on a past speech, at the prices really offered?

Usage: PYTHONPATH=src python scripts/simulate_year.py [YEAR]      (default 2025)

Each view is trained on speeches before YEAR only and applied to that year's real lists:
  v1, v2 ...       the frozen model versions (models/*.json)
  change           the change-of-monarch reference (only in the first years after a change; fitted on 1972)
  all views        selections where every view above passes the rule
  everything       a bet on every priced selection
The rule is the one fixed in docs/locked-run-protocol.md, unchanged. One unit is staked per bet; a word offered
in two spellings is bet once. Count-style entries filed among the word bets ("Tak: Over 4,5") are taken out and
shown separately with the count model.

Prices: the best price across all bookmakers with a collected list, and each bookmaker alone.
Writes data/forecasts/simulations/<YEAR>/bets.csv, summary.csv and report.txt with a run record.

For years from 2020 this is a look at years already seen (docs/experiments.md): nothing is tuned on it, and
the word-property taggers of v2 know those speeches.
"""
from __future__ import annotations

import contextlib
import csv
import io
import json
import re
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import counts as ct
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
COUNT_STYLE = re.compile(r"^(?P<word>.+?):\s*(?P<side>Over|Under)\s+(?P<line>\d+,\d)$", re.IGNORECASE)
MIN_LIST = 30   # a bookmaker is shown alone if it priced at least this many selections


def groups(forms_list: list[frozenset]) -> dict[frozenset, int]:
    """Selections that share an accepted wording get the same group number."""
    group_of: dict[frozenset, int] = {}
    seen: dict[tuple, int] = {}
    for forms in forms_list:
        hit = sorted({seen[f] for f in forms if f in seen})
        gid = hit[0] if hit else len(group_of)
        for other, g in list(group_of.items()):
            if g in hit[1:]:
                group_of[other] = gid
        for f in list(seen):
            if seen[f] in hit[1:]:
                seen[f] = gid
        group_of[forms] = gid
        seen.update({f: gid for f in forms})
    return group_of


def main() -> int:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2025
    started_from = provenance.git_state()
    versions = {p.stem: json.loads(p.read_text(encoding="utf-8"))["spec"] for p in sorted((ROOT / "models").glob("v*.json"))}
    best = betting.real_prices(year)
    words = {f: p for f, p in best.items() if not COUNT_STYLE.match(p["selection"])}
    count_style = [p for p in best.values() if COUNT_STYLE.match(p["selection"])]

    # the year's real list plus the stand-in vocabulary, as in the locked run
    selections, seen = [p["selection"] for p in words.values()], set(words)
    for sel in bt.selections_from_2026_lists():
        if sel.isdigit() and 0 <= int(sel) - bt.VOCABULARY_YEAR <= 1:
            sel = str(year + int(sel) - bt.VOCABULARY_YEAR)
        forms = frozenset(bt.accepted_forms(sel))
        if forms not in seen:
            seen.add(forms)
            selections.append(sel)
    rows = {name: {frozenset(bt.accepted_forms(r.selection)): r for r in ex.predict_list(spec, year, selections, look=True)}
            for name, spec in versions.items()}
    views = list(versions)

    # the change-of-monarch reference, while the monarch is new
    corpus = bt.load_corpus(year)
    changes = [c for c in ex.MONARCH_FROM if c <= year and c > 1947]
    change = max(changes) if changes else None
    own_years = [y for y in corpus.years if change and change <= y < year]
    reference = {}
    if change and change > 1972 and 1 <= len(own_years) <= 4:
        relation = ex.change_of_monarch_relation(1972, len(own_years))
        before = [y for y in corpus.years if y < change][-10:]
        index = {y: (corpus.tokens(y), bt.index_tokens(corpus.tokens(y))) for y in own_years + before}
        said_in = lambda sel, years: sum(bool(bt.fast_count(bt.forms_in_year(sel, y, year), *index[y])) for y in years)
        for forms, price in words.items():
            earlier = said_in(price["selection"], before)
            if earlier:
                reference[forms] = relation(earlier, said_in(price["selection"], own_years))
        views.append("change")

    def probability(view: str, forms: frozenset) -> float | None:
        return reference.get(forms) if view == "change" else rows[view][forms].preds["p"]

    group_of = groups(sorted(words, key=lambda f: words[f]["selection"]))
    sources = [("best price across bookmakers", words)]
    books = sorted({b for b, _ in betting.latest_prices(year)})
    for book in books:
        alone = {f: p for f, p in betting.real_prices(year, book).items() if f in words}
        if len(alone) >= MIN_LIST:
            sources.append((book, alone))

    bets, summary = [], []
    report = io.StringIO()
    with contextlib.redirect_stdout(report):
        print(f"Simulation of the fixed betting rule on the {year} speech. One unit per bet.")
        if year >= bt.LOCKED_FROM:
            print("A look at a year already seen: not a test, and nothing is tuned on it.")
        for source, prices in sources:
            first = rows[next(iter(versions))]
            priced = [(f, p) for f, p in prices.items() if f in first]
            said = {f: first[f].label for f, _ in priced}
            print(f"\n== {source}: {len(priced)} priced selections, {sum(said.values())} said ==")
            passes: dict[str, set] = {}
            for view in views:
                chosen: dict[int, tuple[float, frozenset]] = {}
                for forms, price in priced:
                    p = probability(view, forms)
                    if p is None or not betting.should_bet(p, price["odds"], first[forms].feats):
                        continue
                    value = betting.blended(p, price["odds"]) * price["odds"]
                    if group_of[forms] not in chosen or value > chosen[group_of[forms]][0]:
                        chosen[group_of[forms]] = (value, forms)
                passes[view] = {forms for _, forms in chosen.values()}
            passes["all views"] = set.intersection(*[passes[v] for v in views])
            everything: dict[int, frozenset] = {}
            for forms, price in priced:   # every word once, at its best-priced spelling
                if group_of[forms] not in everything or price["odds"] > prices[everything[group_of[forms]]]["odds"]:
                    everything[group_of[forms]] = forms
            passes["everything"] = set(everything.values())
            for view, placed in passes.items():
                won = [f for f in placed if said[f]]
                returned = sum(prices[f]["odds"] for f in won)
                profit = returned - len(placed)
                summary.append([source, view, len(placed), len(won), f"{returned:.2f}", f"{profit:+.2f}",
                                f"{profit / len(placed):+.3f}" if placed else ""])
                print(f"{view:10s} {len(placed):4d} bets, {len(won):3d} won, staked {len(placed):4d}, returned "
                      f"{returned:7.2f}, profit {profit:+7.2f} units"
                      + (f" ({profit / len(placed):+.1%} per unit staked)" if placed else ""))
                if view != "everything":
                    for f in sorted(placed, key=lambda f: (-prices[f]["odds"], prices[f]["selection"])):
                        p = probability(view, f) if view != "all views" else None
                        print(f"      {prices[f]['selection']:28s} {prices[f]['bookmaker']:12s} odds {prices[f]['odds']:6.2f}  "
                              + (f"p {p:.3f}  " if p is not None else "") + ("WON" if said[f] else "lost"))
            for forms, price in priced:
                r = first[forms]
                bets.append([source, price["selection"], price["bookmaker"], price["odds"], r.label,
                             int(r.feats["never_said"]), group_of[forms],
                             *["" if probability(v, forms) is None else f"{probability(v, forms):.4f}" for v in views],
                             *[int(forms in passes[v]) for v in passes if v != "everything"]])
        if count_style:
            print("\n== Count-style entries on the word lists (count model; no fixed rule exists for these) ==")
            lengths = {y: len(corpus.tokens(y)) for y in corpus.years}
            history = bt.History(corpus, [COUNT_STYLE.match(p["selection"])["word"] for p in count_style], year)
            for price in sorted(count_style, key=lambda p: p["selection"]):
                m = COUNT_STYLE.match(price["selection"])
                counts = {y: history.count[m["word"], y] for y in corpus.years}
                line = float(m["line"].replace(",", "."))
                over = ct.prob_over(ct.distribution({y: c for y, c in counts.items() if y < year}, lengths, year), line)
                p = ct.shrink(over if m["side"].lower() == "over" else 1 - over)
                won = counts[year] > line if m["side"].lower() == "over" else counts[year] < line
                print(f"  {price['selection']:30s} odds {price['odds']:5.2f}  model {p:.2f}  value {p * price['odds']:.2f}  "
                      f"said {counts[year]} times: {'WON' if won else 'lost'}")
    out = ROOT / f"data/forecasts/simulations/{year}"
    out.mkdir(parents=True, exist_ok=True)
    (out / "report.txt").write_text(report.getvalue(), encoding="utf-8")
    with (out / "summary.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["prices", "view", "bets", "won", "returned_units", "profit_units", "return_per_unit"])
        w.writerows(summary)
    with (out / "bets.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["prices", "selection", "bookmaker", "odds", "said", "never_said", "group",
                    *[f"p_{v}" for v in views], *[f"bet_{v.replace(' ', '_')}" for v in [*views, "all views"]]])
        w.writerows(bets)
    provenance.write_run_record(out / "run.json", f"scripts/simulate_year.py {year}",
                                [out / "report.txt", out / "summary.csv", out / "bets.csv"], git=started_from)
    print(report.getvalue())
    return 0


if __name__ == "__main__":
    sys.exit(main())
