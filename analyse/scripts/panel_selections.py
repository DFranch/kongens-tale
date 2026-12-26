"""Write the selection lists handed to the language-model panel.

One file per member, the same selections in a different random order (seeded by the member's
name), with each selection's history. By default the 594 selections of the lists of 7 December; with
--added, the selections priced after them (161 on 20 December) (data/processed/word_lists/added_2026.json). Nothing from prices or from the project's models goes in.
The history is counted on the speech texts with the settlement matcher; year numbers on the lists count as
"the current year" and "the coming year" of each speech, as everywhere else.

Usage: PYTHONPATH=src python scripts/panel_selections.py OUTDIR [--added] [NAMES...]   (default names P1 P2 P3)
Output: OUTDIR/selections_<NAME>.json
"""
from __future__ import annotations

import json
import random
import sys
from pathlib import Path

from kongens_tale import backtest as bt
from kongens_tale.settlement import count_occurrences

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    args = sys.argv[2:]
    out, added = Path(sys.argv[1]), "--added" in args
    names = [a for a in args if a != "--added"] or ["P1", "P2", "P3"]
    speeches = {int(f.stem): bt.tokenize(f.read_text(encoding="utf-8"))
                for f in sorted((ROOT / "data/raw/speeches/text").glob("*.txt"))
                if f.stem.isdigit() and bt.FIRST_YEAR <= int(f.stem) <= 2025}
    own = {y: speeches[y] for y in (2024, 2025)}

    def relative(sel: str, year: int) -> str:
        """A year number on the 2026 list, read as the same year relative to the speech of `year`."""
        return str(int(sel) - 2026 + year) if sel.isdigit() and len(sel) == 4 else sel
    selections = sorted(bt.added_selections() if added else bt.selections_from_2026_lists(), key=str.lower)
    items = []
    for i, sel in enumerate(selections):
        forms = bt.accepted_forms(sel)
        said = [y for y in sorted(speeches) if count_occurrences(relative(sel, y), speeches[y])]
        last10 = [y for y in sorted(speeches)[-10:] if y in said]
        items.append({
            "id": i, "selection": sel, "accepted_forms": [" ".join(f) for f in forms],
            "said_in_speeches_1972_2025": f"{len(said)} of {len(speeches)}",
            "said_in_last_10": len(last10),
            "years_said_last10": " ".join(map(str, last10)),
            "king_2024": {"said": int(2024 in said), "count": count_occurrences(relative(sel, 2024), own[2024])},
            "king_2025": {"said": int(2025 in said), "count": count_occurrences(relative(sel, 2025), own[2025])},
        })
    out.mkdir(parents=True, exist_ok=True)
    for name in names:
        order = items[:]
        random.Random(name).shuffle(order)
        (out / f"selections_{name}.json").write_text(json.dumps(order, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{len(items)} selections, {len(names)} lists in {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
