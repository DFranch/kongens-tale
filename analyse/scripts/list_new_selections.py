"""List the priced selections of a price snapshot that the models have no word tags or properties for yet.

Usage: PYTHONPATH=src python scripts/list_new_selections.py DATE
Reads every price file (betting.real_prices) and writes
  data/processed/word_lists/added_2026.json       every priced 2026 selection not in the stand-in vocabulary
                                                  (data/processed/selections_2026.csv); these are forecast but
                                                  not trained on (scripts/forecast_added.py, the edge table)
  data/processed/word_lists/selections_<DATE>.json those of them not already typed and rated from an earlier
                                                  year's list: id, selection, accepted_forms. These are the
                                                  items given to the taggers (docs/agent-briefs/tag-selections.md,
                                                  rate-word-properties.md)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale import betting
from kongens_tale import experiments as ex

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    date = sys.argv[1]
    known = {frozenset(bt.accepted_forms(s)) for s in bt.selections_from_2026_lists()}
    types, props = bt.word_types(), ex.word_properties()
    prices = betting.real_prices(2026)
    added = sorted((v["selection"] for f, v in prices.items() if f not in known), key=str.lower)
    (ROOT / "data/processed/word_lists/added_2026.json").write_text(
        json.dumps(added, ensure_ascii=False, indent=1), encoding="utf-8")
    new = [s for s in added if not (frozenset(bt.accepted_forms(s)) in types and frozenset(bt.accepted_forms(s)) in props)]
    items = [{"id": i, "selection": s, "accepted_forms": [" ".join(f) for f in bt.accepted_forms(s)]}
             for i, s in enumerate(new)]
    out = ROOT / f"data/processed/word_lists/selections_{date}.json"
    out.write_text(json.dumps(items, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)} selections -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
