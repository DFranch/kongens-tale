"""Check that the local inputs are the ones the results were computed from.

Usage: PYTHONPATH=src python scripts/verify_inputs.py

- every text that is fetched rather than stored (speeches, government speeches, the King's other
  speeches) is compared with the SHA-256 in its manifest;
- the fingerprint of all inputs is printed, to compare with the one in a run record.
Exit code 1 if a text is missing or differs.
"""
from __future__ import annotations

import sys

from kongens_tale import provenance


def main() -> int:
    texts = provenance.check_texts()
    print(f"texts matching their recorded checksum: {texts['checked']}")
    for kind in ("missing", "changed"):
        for name in texts[kind]:
            print(f"  {kind}: {name}")
    if texts["missing"]:
        print("Rebuild missing texts with the fetch scripts in data/raw/*/ (see docs/reproducibility.md).")
    print(f"input fingerprint: {provenance.fingerprint()}")
    state = provenance.git_state()
    print(f"commit: {state['commit']}{' (with uncommitted changes)' if state['uncommitted_changes'] else ''}")
    return 1 if texts["missing"] or texts["changed"] else 0


if __name__ == "__main__":
    sys.exit(main())
