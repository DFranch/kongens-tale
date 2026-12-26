"""The one-off run on the locked years 2020-2025, as fixed in docs/locked-run-protocol.md.

Usage: PYTHONPATH=src python scripts/run_locked.py --locked     the real run (once)
       PYTHONPATH=src python scripts/run_locked.py --dry-run    same code on development years 2014-2019

Prints the report and writes to data/forecasts/<locked|dry-run>/:
  predictions.csv   every prediction, price and bet
  report.txt        the printed report
  run.json          what produced them: commit, input fingerprint, versions, output checksums

The locked run is refused when there are uncommitted changes or when a speech text differs from its
recorded checksum. Once data/forecasts/locked/run.json exists, --locked no longer overwrites anything:
it recomputes into a temporary folder and reports whether predictions.csv comes out identical.
"""
from __future__ import annotations

import contextlib
import csv
import io
import sys
import tempfile
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
MODELS = ("B0", "B1", "B3", "E1", "E1T", "E4")
FINAL = "E4"


def scores(title: str, rows: list[bt.Row]) -> None:
    if not rows:
        return
    said = sum(r.label for r in rows)
    print(f"\n{title}: {len(rows)} observations, {said} said ({said / len(rows):.1%})")
    print(f"{'model':5s} {'Brier':>7s} {'logloss':>8s} {'slope':>6s}")
    for m in MODELS:
        print(f"{m:5s} {bt.brier(rows, m):7.4f} {bt.log_loss(rows, m):8.4f} {bt.calibration_slope(rows, m):6.2f}")
    for metric in ("brier", "log_loss"):
        line = f"skill of {FINAL} over B3, {metric}: {bt.skill(rows, FINAL, 'B3', metric):.3f}"
        if len({r.year for r in rows}) > 1:
            lo, hi = bt.bootstrap_skill(rows, FINAL, "B3", metric=metric)
            line += f" [{lo:.3f}, {hi:.3f}]"
        print(line)


def segments(label: str, rows: list[bt.Row]) -> None:
    scores(f"{label}, all selections", rows)
    scores(f"{label}, base rate under 20%", [r for r in rows if r.preds["B0"] < 0.2])
    scores(f"{label}, never said before", [r for r in rows if r.feats["never_said"]])


def bets(title: str, priced: list[tuple[bt.Row, float]]) -> list[tuple[bt.Row, float]]:
    """Apply the betting rule; print bets, hits and return per year. `priced` is (row, odds)."""
    print(f"\n{title}")
    print(f"{'year':>5s} {'priced':>7s} {'bets':>5s} {'hits':>5s} {'return per unit':>16s}   flat bet on everything priced")
    placed = [(r, o) for r, o in priced if betting.should_bet(r.preds[FINAL], o, r.feats)]
    years = sorted({r.year for r, _ in priced})
    for year in years + ["all"]:
        mine = [(r, o) for r, o in placed if year == "all" or r.year == year]
        everything = [(r, o) for r, o in priced if year == "all" or r.year == year]
        profit = sum(o * r.label - 1 for r, o in mine)
        flat = sum(o * r.label - 1 for r, o in everything) / len(everything)
        result = f"{profit / len(mine):+16.3f}" if mine else f"{'no bets':>16s}"
        print(f"{year!s:>5s} {len(everything):7d} {len(mine):5d} {sum(r.label for r, _ in mine):5d} {result}   {flat:+.3f}")
    return placed


class Tee(io.TextIOBase):
    """Print and keep a copy, so the report can be saved."""

    def __init__(self, stream):
        self.stream, self.kept = stream, io.StringIO()

    def write(self, text):
        self.kept.write(text)
        return self.stream.write(text)

    def flush(self):
        self.stream.flush()


def main() -> int:
    if len(sys.argv) != 2 or sys.argv[1] not in ("--locked", "--dry-run"):
        print(__doc__)
        return 2
    locked = sys.argv[1] == "--locked"
    target = ROOT / "data/forecasts" / ("locked" if locked else "dry-run")
    verify_only = locked and (target / "run.json").exists()
    started_from = provenance.git_state()
    if locked and not verify_only:
        texts = provenance.check_texts()
        if texts["missing"] or texts["changed"]:
            print("Refused: local texts differ from their recorded checksums (run scripts/verify_inputs.py).")
            return 1
        if started_from["uncommitted_changes"]:
            print("Refused: commit everything first, so the run record names the exact code and data used.")
            return 1
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) if verify_only else target
        out.mkdir(parents=True, exist_ok=True)
        tee = Tee(sys.stdout)
        with contextlib.redirect_stdout(tee):
            run(locked, out)
        if verify_only:
            same = (out / "predictions.csv").read_bytes() == (target / "predictions.csv").read_bytes()
            print(f"\nThe locked run was already made. Recomputed predictions are "
                  f"{'identical to' if same else 'DIFFERENT from'} {target / 'predictions.csv'}.")
            return 0 if same else 1
        (out / "report.txt").write_text(tee.kept.getvalue(), encoding="utf-8")
        provenance.write_run_record(out / "run.json", f"scripts/run_locked.py {sys.argv[1]}",
                                    [out / "predictions.csv", out / "report.txt"], git=started_from)
    return 0


def run(locked: bool, out: Path) -> None:
    years = list(range(2020, 2026)) if locked else list(range(2014, 2020))
    print(f"Test years {years[0]}-{years[-1]} ({'LOCKED RUN' if locked else 'dry run on development years'})")

    # 1. stand-in vocabulary
    rows = bt.walk_forward(years, locked=locked)
    segments("Stand-in vocabulary", rows)
    for year in years:
        scores(f"Stand-in vocabulary, {year}", [r for r in rows if r.year == year])
    generous = [(r, betting.stand_in_odds(r.preds["B3"])) for r in rows]
    realistic = [(r, betting.realistic_odds(r.preds["B3"], r.feats["never_said"])) for r in rows]
    bets("Generous stand-in market (odds = 1 / (1.10 x B3), capped at 500), final model", generous)
    stand_in = bets("Realistic stand-in market (priced like the 2026 lists), final model", realistic)

    # 2. real lists and prices
    real_rows, real_priced = [], []
    for year in years:
        prices = betting.real_prices(year)
        if not prices:
            continue
        # the year's real list, plus the stand-in vocabulary so the models have enough words to learn from
        selections = [p["selection"] for p in prices.values()]
        seen = set(prices)
        for sel in bt.selections_from_2026_lists():
            if sel.isdigit() and 0 <= int(sel) - bt.VOCABULARY_YEAR <= 1:
                sel = str(year + int(sel) - bt.VOCABULARY_YEAR)
            forms = frozenset(bt.accepted_forms(sel))
            if forms not in seen:
                seen.add(forms)
                selections.append(sel)
        year_rows = bt.walk_forward([year], selections=selections, locked=locked, vocabulary_year=year)
        year_rows = [r for r in year_rows if frozenset(bt.accepted_forms(r.selection)) in prices]
        for r in year_rows:
            p = prices[frozenset(bt.accepted_forms(r.selection))]
            r.preds["market"] = min(0.999, 1 / p["odds"])
            real_priced.append((r, p["odds"]))
        real_rows.extend(year_rows)
    if real_rows:
        print("\n\nReal lists: selections that had a published pre-speech price (best price across bookmakers)")
        for label, seg in (("all", real_rows), ("said before", [r for r in real_rows if not r.feats["never_said"]]),
                           ("never said before", [r for r in real_rows if r.feats["never_said"]])):
            if seg:
                said = sum(r.label for r in seg)
                print(f"\nReal lists, {label}: {len(seg)} observations, {said} said ({said / len(seg):.1%})")
                for m in ("market", "B3", "E1T", FINAL):
                    print(f"{m:7s} Brier {bt.brier(seg, m):.4f}  log loss {bt.log_loss(seg, m):.4f}")
        real = bets("Real prices, final model", real_priced)
    else:
        real = []

    with (out / "predictions.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["vocabulary", "year", "selection", "said", "never_said", "odds", "bet",
                    *[f"p_{m}" for m in MODELS]])
        bet_ids = {id(r) for r, _ in stand_in + real}
        for vocabulary, priced in (("stand-in", realistic), ("real", real_priced)):
            for r, o in priced:
                w.writerow([vocabulary, r.year, r.selection, r.label, int(r.feats["never_said"]), f"{o:.2f}",
                            int(id(r) in bet_ids), *[f"{r.preds[m]:.4f}" for m in MODELS]])
    print(f"\nWrote predictions.csv ({sum(1 for _ in open(out / 'predictions.csv')) - 1} rows)")


if __name__ == "__main__":
    sys.exit(main())
