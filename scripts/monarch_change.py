"""After a change of monarch, how much do the new monarch's own few speeches tell, against the predecessor's record?

Usage: PYTHONPATH=src python scripts/monarch_change.py

The only change of monarch in the development years is 1972 (Frederik IX to Margrethe II). For her
speeches of 1973-1981 (a year without a stored text is skipped) each selection gets three simple predictions of "said this year":
  predecessor   share of Frederik IX's last ten speeches that had the word
  own           share of her own speeches so far that had it
  all           share of the last ten speeches, whoever gave them
each smoothed toward the average rate. A blend  w * own + (1 - w) * predecessor  is then scored for
every w, to see which weight would have been best at each speech number.
Writes results/monarch_change.csv.
"""
from __future__ import annotations

import csv
import math
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent
CHANGE = 1972
LAST = 1981
WEIGHTS = [i / 10 for i in range(11)]
SMOOTH = 1.0   # one imaginary speech at the average rate


def log_loss(pairs):
    return -sum(math.log(min(max(p, 1e-4), 1 - 1e-4) if y else 1 - min(max(p, 1e-4), 1 - 1e-4)) for p, y in pairs) / len(pairs)


def main() -> int:
    started_from = provenance.git_state()
    corpus = bt.load_corpus(LAST, 1947)
    history = bt.History(corpus, bt.selections_from_2026_lists())
    before = [y for y in corpus.years if y < CHANGE][-10:]
    table = []
    for year in [y for y in corpus.years if CHANGE < y <= LAST]:
        own_years = [y for y in corpus.years if CHANGE <= y < year]
        last10 = [y for y in corpus.years if y < year][-10:]
        prior = sum(history.said(s, y) for s in history.selections for y in last10) / (len(last10) * len(history.selections))

        def rate(sel, years):
            return (sum(history.said(sel, y) for y in years) + SMOOTH * prior) / (len(years) + SMOOTH)

        data = [(rate(s, before), rate(s, own_years), rate(s, last10), history.said(s, year)) for s in history.selections]
        scores = {w: log_loss([(w * own + (1 - w) * pred, y) for pred, own, _, y in data]) for w in WEIGHTS}
        best = min(scores, key=scores.get)
        table.append([year, len(own_years) + 1, len(data), sum(y for *_, y in data),
                      f"{scores[0.0]:.4f}", f"{scores[1.0]:.4f}", f"{log_loss([(a, y) for _, _, a, y in data]):.4f}",
                      f"{best:.1f}", f"{scores[best]:.4f}"])
    out = ROOT / "results/monarch_change.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["year", "speech_number", "selections", "said", "log_loss_predecessor_only", "log_loss_own_only",
                    "log_loss_last_ten_speeches", "best_weight_on_own", "log_loss_best_blend"])
        w.writerows(table)
    provenance.write_run_record(out.with_suffix(".run.json"), "scripts/monarch_change.py", [out], git=started_from)
    for line in table:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
