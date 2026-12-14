"""Forecast for selections priced after the stand-in vocabulary was fixed.

Usage: PYTHONPATH=src python scripts/forecast_added.py [YEAR]     (default 2026)

The selections are listed in data/processed/word_lists/added_2026.json (scripts/list_new_selections.py).
Both frozen versions predict them with the models trained exactly as for the main forecast. The added
selections are not trained on, so no other probability changes. Their word types and word properties come
from the later tag files (word_tags_<DATE>.csv, word_properties_<DATE>.csv), or from an earlier year's list
where they were tagged then. The language-model panel rated them in a round of their own
(panel/panel_added_<DATE>.csv); p_forecast_E4 and p_forecast_v2 combine each version with the panel exactly
as the main forecast does (scripts/forecast.py, panel weight 1/3 in log-odds).
Writes data/forecasts/<YEAR>/added_selections.csv with a run record.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import forecast as v1   # scripts/forecast.py: the same selections and models

from kongens_tale import backtest as bt
from kongens_tale import experiments as ex
from kongens_tale import provenance

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    year = int(sys.argv[1]) if len(sys.argv) > 1 else 2026
    started_from = provenance.git_state()
    added = bt.added_selections()
    count_markets, combos = v1.other_markets(year)
    listed = bt.selections_from_2026_lists()
    extra = sorted({c["word"] for c in count_markets} | {w for c in combos for w in c["words"]})
    known = {frozenset(bt.accepted_forms(s)) for s in listed}
    selections = listed + [w for w in extra if frozenset(bt.accepted_forms(w)) not in known]
    added = [s for s in added if frozenset(bt.accepted_forms(s)) not in
             {frozenset(bt.accepted_forms(x)) for x in selections}]

    first = bt.forecast(year, selections, v1.MODELS, extra=added)[len(selections):]
    second = json.loads((ROOT / "models/v2.json").read_text(encoding="utf-8"))
    later = {r.selection: r for r in ex.forecast(second["spec"], year, selections, added=added)[len(selections):]}
    types, properties = bt.word_types(), ex.word_properties()
    panel = v1.load_panel(ROOT / f"data/forecasts/{year}")
    out = ROOT / f"data/forecasts/{year}/added_selections.csv"
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["selection", "accepted_forms", "never_said", "said_in_last_10", "word_type", "rated",
                    "p_E4", "p_v2", "p_panel", "p_forecast_E4", "p_forecast_v2"])
        for r in sorted(first, key=lambda r: -later[r.selection].preds["p"]):
            forms = frozenset(bt.accepted_forms(r.selection))
            kind = max(types[forms], key=types[forms].get) if forms in types else ""
            p_e4, p_v2, p_panel = r.preds["E4"], later[r.selection].preds["p"], panel.get(forms)
            w.writerow([r.selection, " | ".join(" ".join(f) for f in sorted(forms)), int(r.feats["never_said"]),
                        int(r.feats["said_last10"]), kind, int(forms in properties),
                        f"{p_e4:.4f}", f"{p_v2:.4f}", "" if p_panel is None else f"{p_panel:.4f}",
                        f"{v1.combine(p_e4, p_panel):.4f}", f"{v1.combine(p_v2, p_panel):.4f}"])
    provenance.write_run_record(out.with_suffix(".run.json"), f"scripts/forecast_added.py {year}", [out], git=started_from)
    print(f"Wrote {out}: {len(first)} added selections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
