"""What a result was computed from: input checksums, code version and environment.

Every speech text (New Year's speeches, government speeches, the King's other speeches) carries
the SHA-256 it had when it was fetched, in its manifest. `check_texts` compares the files with those;
`fingerprint` reduces every input the models read to one hash, so two runs can be compared.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import platform
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXT_SOURCES = ("speeches", "government-voice", "kings-voice")
# everything the models and tables read that is stored in the repository
TRACKED_INPUTS = ("data/markets", "data/raw", "data/processed", "src", "scripts", "pyproject.toml")


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_texts() -> dict:
    """Compare every text listed in a manifest with its recorded checksum."""
    out = {"checked": 0, "missing": [], "changed": []}
    for source in TEXT_SOURCES:
        base = ROOT / "data/raw" / source
        for entry in json.loads((base / "manifest.json").read_text(encoding="utf-8")):
            if not entry.get("text_file"):
                continue
            path = base / entry["text_file"]
            name = f"{source}/{entry['text_file']}"
            if not path.is_file():
                out["missing"].append(name)
            elif _sha256(path) != entry["sha256"]:
                out["changed"].append(name)
            else:
                out["checked"] += 1
    return out


def tracked_files() -> list[str]:
    listed = subprocess.run(["git", "ls-files", "-z", *TRACKED_INPUTS], cwd=ROOT, capture_output=True,
                            check=True).stdout.decode("utf-8").split("\0")
    return sorted(f for f in listed if f)


def fingerprint() -> str:
    """One hash over every input: the tracked files as they are on disk, and the manifests' text checksums
    (which `check_texts` ties to the local texts)."""
    h = hashlib.sha256()
    for name in tracked_files():
        path = ROOT / name
        if path.is_file():
            h.update(name.encode("utf-8") + b"\0" + _sha256(path).encode("ascii") + b"\n")
    return h.hexdigest()


def git_state() -> dict:
    def run(*args: str) -> str:
        return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout.decode("utf-8").strip()
    return {"commit": run("rev-parse", "HEAD"), "uncommitted_changes": bool(run("status", "--porcelain"))}


def environment() -> dict:
    import numpy
    return {"python": platform.python_version(), "numpy": numpy.__version__, "platform": platform.platform()}


def run_record(command: str, outputs: list[Path], git: dict | None = None) -> dict:
    """Everything needed to say what produced a set of output files.

    Pass `git` = git_state() taken before the outputs were written; taken afterwards, the new
    output files themselves count as uncommitted changes."""
    texts = check_texts()
    return {
        "command": command,
        "run_at_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "git": git or git_state(),
        "inputs": {"fingerprint": fingerprint(), "texts_checked": texts["checked"],
                   "texts_missing": texts["missing"], "texts_changed": texts["changed"]},
        "environment": environment(),
        "outputs": {str(p.relative_to(ROOT)): _sha256(p) for p in outputs if p.is_file()},
    }


def write_run_record(path: Path, command: str, outputs: list[Path], git: dict | None = None) -> dict:
    """Write the record next to the outputs. If a record already exists for byte-identical outputs it is
    kept, so the record names the first run that produced exactly these files and a re-run changes nothing."""
    record = run_record(command, outputs, git)
    if path.exists():
        earlier = json.loads(path.read_text(encoding="utf-8"))
        if earlier.get("outputs") == record["outputs"]:
            return earlier
    path.write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return record


if __name__ == "__main__":
    json.dump({"texts": check_texts(), "fingerprint": fingerprint(), "git": git_state(),
               "environment": environment()}, sys.stdout, indent=2)
