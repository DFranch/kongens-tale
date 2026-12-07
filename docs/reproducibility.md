# Reproducing the results

What "reproducible" means here, part by part, and how to check it.

## Summary

| Part | Can it be recomputed to the same result? | How it is checked |
|---|---|---|
| Tables, backtest, dry run, locked run, forecast | Yes, byte for byte, from the inputs | `scripts/reproduce.py` recomputes everything and compares with the committed files |
| Texts that are fetched, not stored (308 speeches) | Yes, as long as the publishers leave the pages unchanged | SHA-256 of every text in its manifest; `scripts/verify_inputs.py` |
| Inputs made by language-model agents (year records, speech labels, word tags, event tags, panel answers) | No. A second run gives different output | The output is stored and treated as fixed data; the briefs are in `docs/agent-briefs/` |
| Inputs collected at a point in time (bookmaker prices, royal house news index, Wikipedia as it stood on a date) | No (prices) or yes by revision id (Wikipedia) | Stored with the date observed and the source link |

## From a fresh copy

```
git clone https://github.com/DFranch/kongens-tale && cd kongens-tale
python3.13 -m venv .venv && . .venv/bin/activate
pip install -r requirements.lock

# texts that are not stored in the repository (about 15 minutes, 308 pages)
python data/raw/speeches/fetch_speeches.py
python data/raw/government-voice/fetch_government_voice.py
python data/raw/kings-voice/fetch_kings_voice.py

# recompute everything and compare with what is committed (about 5 minutes)
PYTHONPATH=src python scripts/reproduce.py
```

`reproduce.py` ends with "Reproduced: all steps passed and all result files are identical", or lists what failed or differs. Its steps:

1. local texts match their recorded checksums;
2. unit tests and the dossier validator pass;
3. the word-count, selection and label tables are rebuilt;
4. the development backtest (1990–2019), the dry run (2014–2019) and the 2026 forecast are recomputed;
5. once the locked run has been made, it is recomputed and compared as well.

## Why the numbers come out identical

- No step uses the clock, the network or unseeded randomness. The only random element is the bootstrap for the intervals, which uses a fixed seed.
- The models are fitted by Newton's method in numpy, which involves no randomness; files are read in sorted order; probabilities are written with four decimals.
- `requirements.lock` pins the versions used. Other numpy versions should agree to the printed decimals, but only the pinned ones are known to give identical files.

## Run records

Every result has a record next to it (`run.json`, or `<name>.run.json`):

| Field | Meaning |
|---|---|
| `command` | The script that produced the files |
| `run_at_utc` | When |
| `git.commit`, `git.uncommitted_changes` | The code and data version it ran on |
| `inputs.fingerprint` | One hash over every input file in the repository and every script |
| `inputs.texts_checked`, `texts_missing`, `texts_changed` | State of the fetched texts at that moment |
| `environment` | Python and numpy versions, platform |
| `outputs` | SHA-256 of each result file |

A re-run that produces identical files leaves the record untouched, so the record names the first run that produced exactly those files.

## The locked run (2020–2025)

`scripts/run_locked.py --locked`:

- refuses to run if anything is uncommitted or if a local text differs from its checksum, so its record names an exact commit;
- writes `data/forecasts/locked/predictions.csv`, `report.txt` and `run.json`;
- once `run.json` exists, never overwrites: it recomputes into a temporary folder and reports whether the predictions are identical.

"Run once" in the protocol is about decisions: nothing may be tuned after seeing these years. Recomputing the same code on the same inputs afterwards is welcome and should give the same file.

## The fetched texts

The New Year's speeches, government speeches and the King's other speeches are not stored here because their reuse terms are unclear. Each has its source link and SHA-256 in `data/raw/<source>/manifest.json`, and a fetch script that rebuilds it.

Weak point: if a publisher edits or removes a page, the checksum shows the change but the original text cannot be rebuilt from the web. A private snapshot of the `text/` folders is the remedy; whether and where to keep one is the project owner's decision.

## Inputs made by agents

The year records, the two labellings of every speech, the word and event tags and the panel's answers were written by language-model agents (Opus). They are data, like a hand-labelled dataset:

- the stored output is what every result is computed from; rerunning an agent is not part of reproducing a result;
- every brief is in `docs/agent-briefs/`, so the work can be repeated or audited;
- quality checks are stored with them: two independent passes and their agreement for labels and word tags (`docs/codebook.md`), dated sources and a cutoff validator for year records (`scripts/validate_dossiers.py`);
- the panel's answers are committed with a date before the speech and are never revised afterwards; a new round is a new file.

## What cannot be reproduced

- Bookmaker prices are snapshots. The lists change until the speech; each price has its observation date.
- Web searches behind the year records return different results over time. The records keep the links that were used.
- The comparison with real prices for 2016–2022 rests on fragments found in press articles; the full lists of those years could not be recovered.
