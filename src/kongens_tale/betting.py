"""The betting rule fixed in docs/locked-run-protocol.md, and the prices it is applied to."""
from __future__ import annotations

import json
import math
from pathlib import Path

from .settlement import accepted_forms

MARKETS = Path(__file__).resolve().parents[2] / "data/markets"
BLEND = 0.5        # weight of the model against the market, in log-odds
EDGE = 1.15        # bet when blended probability x odds is above this
MAX_ODDS = 50.0
STAND_IN_MARGIN = 1.10
STAND_IN_CAP = 500.0
# logit(1 / odds) = a + b * logit(B3) + c * never_said, fitted on the 821 prices of the 2026 lists
# (scripts/fit_price_curve.py). Little margin on favourites, a very large one on long shots.
PRICE_CURVE = (0.54, 0.61, -0.43)
DIRECT_SIGNALS = ("opening_said", "pm_said", "wiki_said", "royal_said", "own_said", "term_hit")


def _logit(p: float) -> float:
    p = min(max(p, 1e-4), 1 - 1e-4)
    return math.log(p / (1 - p))


def blended(p_model: float, odds: float) -> float:
    """Halfway between the model and the market's 1/odds (margin left in), in log-odds."""
    z = BLEND * _logit(p_model) + (1 - BLEND) * _logit(1 / odds)
    return 1 / (1 + math.exp(-z))


def has_direct_signal(feats: dict[str, float]) -> bool:
    return any(feats.get(name, 0.0) > 0 for name in DIRECT_SIGNALS)


def should_bet(p_model: float, odds: float, feats: dict[str, float]) -> bool:
    if odds > MAX_ODDS:
        return False
    if feats["never_said"] and not has_direct_signal(feats):
        return False
    return blended(p_model, odds) * odds > EDGE


def stand_in_odds(p_baseline: float) -> float:
    """A generous synthetic bookmaker: the baseline blend's probability plus a 10% margin."""
    return max(1.01, min(STAND_IN_CAP, 1 / (STAND_IN_MARGIN * p_baseline)))


def realistic_odds(p_baseline: float, never_said: float) -> float:
    """A synthetic bookmaker that prices like the 2026 lists do (see PRICE_CURVE)."""
    a, b, c = PRICE_CURVE
    implied = 1 / (1 + math.exp(-(a + b * _logit(p_baseline) + c * never_said)))
    return max(1.01, min(STAND_IN_CAP, 1 / implied))


def latest_prices(year: int) -> dict[tuple[str, frozenset], tuple[str, float, str]]:
    """Every bookmaker's latest pre-speech price for a speech year.

    Returns (bookmaker, accepted forms) -> (date observed, odds, selection as printed).
    Rows known to be published after the speech are skipped."""
    latest: dict[tuple[str, frozenset], tuple[str, float, str]] = {}

    def add(bookmaker: str, o: dict) -> None:
        if o.get("speech_year") != year or o.get("market", "word_said") != "word_said" or not o.get("odds"):
            return
        if o.get("published_before_speech") is False:
            return
        key = (bookmaker, frozenset(accepted_forms(o["selection"])))
        date = o.get("observed_date") or o.get("source_published") or ""
        if key not in latest or date >= latest[key][0]:
            latest[key] = (date, float(o["odds"]), o["selection"])

    for path in sorted(MARKETS.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("bookmakers") or [data]:
            for o in book.get("odds", []):
                add(book["bookmaker"], o)
    history = MARKETS / "history/market_history.json"
    if history.exists():
        for o in json.loads(history.read_text(encoding="utf-8"))["odds"]:
            add(o.get("bookmaker") or "unknown", o)
    # dated price snapshots; a bookmaker read in full ("complete") supersedes its older rows for the year
    superseded: dict[str, str] = {}
    for path in sorted((MARKETS / "snapshots").glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        for book in data.get("bookmakers", []):
            rows = [o for o in book.get("odds", []) if o.get("speech_year") == year]
            for o in rows:
                add(book["bookmaker"], o)
            if book.get("complete") and rows:
                date = max(o.get("observed_date") or "" for o in rows)
                superseded[book["bookmaker"]] = max(superseded.get(book["bookmaker"], ""), date)
    return {key: value for key, value in latest.items()
            if key[0] not in superseded or value[0] >= superseded[key[0]]}


def real_prices(year: int, bookmaker: str | None = None) -> dict[frozenset, dict]:
    """Best pre-speech price per selection for a speech year, across bookmakers or at one of them.

    Returns accepted forms -> {"selection", "odds" (best across bookmakers), "bookmaker", "n_books"}.
    Per bookmaker the latest observed price is used; rows known to be published after the speech are skipped."""
    out: dict[frozenset, dict] = {}
    for (book, forms), (_, odds, selection) in sorted(latest_prices(year).items(), key=lambda kv: kv[0][0]):
        if not forms or (bookmaker and book != bookmaker):
            continue
        cur = out.setdefault(forms, {"selection": selection, "odds": odds, "bookmaker": book, "n_books": 0})
        cur["n_books"] += 1
        if odds > cur["odds"]:
            cur.update(odds=odds, bookmaker=book)
    return out
