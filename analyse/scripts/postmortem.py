"""After the speech: score every forecast made before it. Written before the speech, on 7 December 2026.

Usage: PYTHONPATH=src python scripts/postmortem.py [YEAR]                     (default 2026)
       PYTHONPATH=src python scripts/postmortem.py YEAR --rehearse TEXT OUT   (any text, any folder: a test of the script)

Needs the published text in data/raw/speeches/text/<YEAR>.txt (with its manifest entry) and refuses to run
without it. Reads only files committed before the speech:
  data/forecasts/<YEAR>/word_probabilities.csv        version 1, the panel, both combined, the baseline
  data/forecasts/<YEAR>-v2/word_probabilities.csv     version 2, alone and combined with the panel
  data/forecasts/<YEAR>/added_selections.csv          the same for the selections priced after the lists
  data/forecasts/<YEAR>/edge/edge_<date>.csv          the latest one: prices and where the rule would bet
  predictions/<YEAR>/picks_<date>.csv                 every registered pick list, at the prices written in it
  data/forecasts/<YEAR>/count_markets.csv, data/forecasts/<YEAR>-v2/combinations.csv
Writes data/forecasts/<YEAR>/postmortem/: scores.csv, selections.csv, report.txt and a run record.
What is compared, and how it is read, is fixed in docs/postmortem-plan.md.
"""
from __future__ import annotations

import contextlib
import csv
import io
import math
import re
import sys
from pathlib import Path

from kongens_tale import provenance
from kongens_tale.settlement import accepted_forms, count_occurrences, tokenize

ROOT = Path(__file__).resolve().parent.parent
SOURCES = ("baseline", "v1", "v2", "panel", "v1+panel", "v2+panel", "market", "change")
SEGMENTS = (("all", lambda r: True),
            ("said in at most one of the last ten speeches", lambda r: r["said_in_last_10"] <= 1),
            ("never said before", lambda r: r["never_said"] == 1))
COUNT = re.compile(r"^(?P<word>.+?) nævnes (?P<side>over|under) (?P<line>\d+,\d) gange$")
COMBINATION = re.compile(r"^(?P<words>.+?) nævnes alle i Nytårstalen$")


def read(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def scores(rows: list[dict]) -> list[list]:
    """One line per source and segment: selections, said, expected, Brier score, log loss."""
    table = []
    for segment, keep in SEGMENTS:
        for source in SOURCES:
            seg = [r for r in rows if keep(r) and r["p"].get(source) is not None]
            if not seg:
                continue
            ps = [min(max(r["p"][source], 1e-4), 1 - 1e-4) for r in seg]
            ys = [r["said"] for r in seg]
            table.append([segment, source, len(seg), sum(ys), f"{sum(ps):.1f}",
                          f"{sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(seg):.4f}",
                          f"{-sum(math.log(p) if y else math.log(1 - p) for p, y in zip(ps, ys)) / len(seg):.4f}"])
    return table


def panel_rounds(folder: Path, tokens: list[str]) -> list[list]:
    """Every panel round against the text, and the average (in log-odds) of the last two. Main rounds and rounds on
    the selections priced after the lists are kept apart; rounds of one kind are scored on the selections they all rated."""
    table = []
    logit = lambda p: math.log(p / (1 - p))
    for label, pattern in (("listed", "panel_2*.csv"), ("added", "panel_added_*.csv")):
        rounds = {p.stem.rsplit("_", 1)[1]: {frozenset(accepted_forms(r["selection"])): (r["selection"], float(r["p_panel"]))
                                             for r in read(p)} for p in sorted(folder.glob(pattern))}
        if not rounds:
            continue
        common = set.intersection(*(set(r) for r in rounds.values()))
        ps = {date: {f: r[f][1] for f in common} for date, r in rounds.items()}
        if len(ps) > 1:
            a, b = sorted(ps)[-2:]
            ps[f"average of {a} and {b}"] = {f: 1 / (1 + math.exp(-(logit(ps[a][f]) + logit(ps[b][f])) / 2)) for f in common}
        latest = rounds[max(rounds)]
        said = {f: int(count_occurrences(latest[f][0], tokens) > 0) for f in common}
        for name, p in ps.items():
            table.append([label, name, len(common), sum(said.values()), f"{sum(p.values()):.1f}",
                          f"{sum((p[f] - said[f]) ** 2 for f in common) / len(common):.4f}",
                          f"{-sum(math.log(p[f]) if said[f] else math.log(1 - p[f]) for f in common) / len(common):.4f}"])
    return table


def main() -> int:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    rehearsal = "--rehearse" in sys.argv
    started_from = provenance.git_state()
    text = Path(sys.argv[3]) if rehearsal else ROOT / f"data/raw/speeches/text/{year}.txt"
    out = Path(sys.argv[4]) if rehearsal else ROOT / f"data/forecasts/{year}/postmortem"
    if rehearsal and not text.is_file():
        print(f"No file at {text}.")
        return 1
    if not text.exists():
        print(f"No text of the {year} speech yet ({text.relative_to(ROOT)}). Nothing is scored before it is published.")
        return 1
    tokens = tokenize(text.read_text(encoding="utf-8"))
    first = {r["selection"]: r for r in read(ROOT / f"data/forecasts/{year}/word_probabilities.csv")}
    second = {r["selection"]: r for r in read(ROOT / f"data/forecasts/{year}-v2/word_probabilities.csv")}
    edge_file = sorted((ROOT / f"data/forecasts/{year}/edge").glob("edge_*.csv"))[-1]
    edge = {frozenset(accepted_forms(r["selection"])): r for r in read(edge_file)}

    rows = []
    number = lambda v: float(v) if v not in ("", None) else None
    for sel, a in first.items():
        b, e = second[sel], edge.get(frozenset(accepted_forms(sel)))
        rows.append({"selection": sel, "count": count_occurrences(sel, tokens),
                     "said": int(count_occurrences(sel, tokens) > 0),
                     "never_said": int(a["never_said"]), "said_in_last_10": int(a["said_in_last_10"]),
                     "edge": e,
                     "p": {"baseline": float(a["p_B3"]), "v1": float(a["p_E4"]), "v2": float(b["p_v2"]),
                           "panel": number(a["p_panel"]), "v1+panel": float(a["p_forecast"]),
                           "v2+panel": float(b["p_forecast"]),
                           "market": min(0.999, 1 / float(e["odds"])) if e else None,
                           # the change-of-monarch reference: only where the predecessor said the selection
                           "change": number(e.get("p_change_of_monarch")) if e else None},
                     "own": e.get("said_in_kings_new_year_speeches", "") if e else ""})

    # the selections priced after the lists: scored in a segment of their own (the plan's scores are on the listed
    # ones), and part of every betting result
    added = []
    for a in read(ROOT / f"data/forecasts/{year}/added_selections.csv"):
        e = edge.get(frozenset(accepted_forms(a["selection"])))
        n = count_occurrences(a["selection"], tokens)
        added.append({"selection": a["selection"], "count": n, "said": int(n > 0), "never_said": int(a["never_said"]),
                      "said_in_last_10": int(a["said_in_last_10"]), "edge": e,
                      "p": {"baseline": None, "v1": float(a["p_E4"]), "v2": float(a["p_v2"]),
                            "panel": number(a["p_panel"]), "v1+panel": float(a["p_forecast_E4"]),
                            "v2+panel": float(a["p_forecast_v2"]),
                            "market": min(0.999, 1 / float(e["odds"])) if e else None,
                            "change": number(e.get("p_change_of_monarch")) if e else None},
                      "own": e.get("said_in_kings_new_year_speeches", "") if e else ""})

    out.mkdir(parents=True, exist_ok=True)
    table = scores(rows) + [["priced after the lists", *line[1:]] for line in scores(added) if line[0] == "all"]
    with (out / "scores.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["segment", "source", "selections", "said", "expected", "brier", "log_loss"])
        w.writerows(table)
    with (out / "selections.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["selection", "said", "count", "never_said", *[f"p_{s}" for s in SOURCES], "odds", "bookmaker",
                    "passes_v1", "passes_v2", "best_in_group"])
        for r in sorted(rows + added, key=lambda r: (-r["said"], -r["p"]["v1"])):
            e = r["edge"] or {}
            w.writerow([r["selection"], r["said"], r["count"], r["never_said"],
                        *["" if r["p"][s] is None else f"{r['p'][s]:.4f}" for s in SOURCES],
                        e.get("odds", ""), e.get("bookmaker", ""), e.get("passes_v1", ""), e.get("passes_v2", ""),
                        e.get("best_in_group", "")])

    report = io.StringIO()
    with contextlib.redirect_stdout(report):
        print(f"Post-mortem of the {year} forecasts{' (REHEARSAL on another text)' if rehearsal else ''}")
        print(f"Speech text: {len(tokens)} words. Prices and bets from {edge_file.name}.\n")
        print(f"{'segment':46s} {'source':9s} {'n':>4s} {'said':>5s} {'expected':>9s} {'Brier':>7s} {'log loss':>9s}")
        for line in table:
            print(f"{line[0]:46s} {line[1]:9s} {line[2]:4d} {line[3]:5d} {line[4]:>9s} {line[5]:>7s} {line[6]:>9s}")
        print("\nThe panel's rounds against each other (docs/postmortem-plan.md, question 7):")
        for line in panel_rounds(ROOT / f"data/forecasts/{year}/panel", tokens):
            print(f"  {line[0]:7s} {line[1]:39s} {line[2]:4d} {line[3]:5d} {line[4]:>9s} {line[5]:>7s} {line[6]:>9s}")
        print("\nNever-said words that were said:",
              ", ".join(r["selection"] for r in rows + added if r["never_said"] and r["said"]) or "none")
        print("\nBy how often the King had said the selection in his own New Year's speeches "
              "(selections the predecessor said in at least one of the last ten):")
        for own in sorted({r["own"] for r in rows if r["own"]}):
            seg = [r for r in rows if r["own"] == own and r["p"]["change"] is not None]
            if seg:
                print(f"  {own}: {len(seg):3d} selections, {sum(r['said'] for r in seg):3d} said; expected by v1 "
                      f"{sum(r['p']['v1'] for r in seg):.1f}, v2 {sum(r['p']['v2'] for r in seg):.1f}, panel "
                      f"{sum(r['p']['panel'] or 0 for r in seg):.1f}, change-of-monarch reference "
                      f"{sum(r['p']['change'] for r in seg):.1f}")
        print("\nBy whether the word is in the King's other speeches of the year (plan, question 8; selections said in "
              "1-3 of the last ten New Year's speeches):")
        for flag, label in (("1", "in them"), ("0", "not in them")):
            seg = [r for r in rows if first[r["selection"]]["in_kings_other_speeches"] == flag and 1 <= r["said_in_last_10"] <= 3]
            if seg:
                print(f"  {label:12s}: {len(seg):3d} selections, {sum(r['said'] for r in seg):3d} said; expected by "
                      + ", ".join(f"{s} {sum(r['p'][s] or 0 for r in seg):.1f}" for s in ("baseline", "v1", "v2", "panel")))
        priced = [r for r in rows + added if r["edge"] and r["edge"]["best_in_group"] == "1"]
        print(f"\nThe fixed betting rule at the prices of {edge_file.name} (one unit per bet, the same word once):")
        flat = sum(float(r["edge"]["odds"]) * r["said"] - 1 for r in priced) / len(priced)
        print(f"  everything priced: {len(priced)} bets, return per unit {flat:+.3f}")
        for name in ("passes_v1", "passes_v2", "passes_v1_panel", "passes_v2_panel", "passes_change_of_monarch",
                     "passes_v2_change"):
            placed = [r for r in priced if r["edge"][name] == "1"]
            profit = sum(float(r["edge"]["odds"]) * r["said"] - 1 for r in placed)
            print(f"  {name[7:]:17s}: {len(placed)} bets, {sum(r['said'] for r in placed)} won, "
                  f"return per unit {profit / len(placed) if placed else 0:+.3f}")
            for r in sorted(placed, key=lambda r: -float(r["edge"][f"value_{name[7:]}"] or 0)):
                print(f"      {r['selection']:28s} odds {float(r['edge']['odds']):6.2f}  {'said' if r['said'] else 'not said'}")
        for path in sorted((ROOT / f"predictions/{year}").glob("picks_*.csv")):
            picks = [p for p in read(path) if p["picked"] == "1"]
            won = {p["selection"]: count_occurrences(p["selection"], tokens) > 0 for p in picks}
            profit = sum(float(p["odds"]) * won[p["selection"]] - 1 for p in picks)
            print(f"\nRegistered picks, {path.name}: {len(picks)} picks, {sum(won.values())} won, "
                  f"return per unit {profit / len(picks) if picks else 0:+.3f} at the prices written there")
            for p in picks:
                print(f"      {p['selection']:28s} odds {float(p['odds']):6.2f}  {'won' if won[p['selection']] else 'lost'}")
        print("\nCount markets (model probability pulled halfway to 50%):")
        for c in read(ROOT / f"data/forecasts/{year}/count_markets.csv"):
            m = COUNT.match(c["selection"])
            n = count_occurrences(m["word"], tokens)
            line = float(m["line"].replace(",", "."))
            won = n > line if m["side"] == "over" else n < line
            print(f"  {c['selection']:44s} said {n:2d} times  {'won ' if won else 'lost'}  model {c['p_model_shrunk'] or c['note']}")
        print("\nCombinations (estimate between independent and fully tied, with version 2 and the panel):")
        for c in read(ROOT / f"data/forecasts/{year}-v2/combinations.csv"):
            words = [w.strip() for w in COMBINATION.match(c["selection"])["words"].split("&")]
            won = all(count_occurrences(word, tokens) > 0 for word in words)
            print(f"  {c['selection'][:60]:60s} {'won ' if won else 'lost'}  estimate {c['p_estimate']}")
    (out / "report.txt").write_text(report.getvalue(), encoding="utf-8")
    if not rehearsal:
        provenance.write_run_record(out / "run.json", f"scripts/postmortem.py {year}",
                                    [out / "scores.csv", out / "selections.csv", out / "report.txt"], git=started_from)
    print(report.getvalue())
    return 0


if __name__ == "__main__":
    sys.exit(main())
