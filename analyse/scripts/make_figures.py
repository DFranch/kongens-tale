"""Draw the figures of the Danish pages in ../historien/ from the committed results.

Usage: python scripts/make_figures.py

Writes four figures, each in a light and a dark version, to ../historien/figurer/:

- ord-gennem-tiden: in which New Year's speeches since 1972 a word was said;
- bud-2026: the 2026 forecast for a hand-picked sample of words, next to 1 / best odds;
- ramte-det: how often a selection was said against what the model gave it, locked years 2020-2025;
- delekort (light only): the picture for link previews; GitHub needs it as PNG (delekort.png, made from the SVG in a browser).

Reads only committed files and uses no randomness, so the same inputs give the same files.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT.parent / "historien/figurer"
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif"
THEMES = {
    "lys": {"surface": "#ffffff", "ink": "#191919", "ink2": "#666666", "grid": "#e7e7e7", "axis": "#c2c2c2",
            "one": "#257de0", "two": "#f47230", "band": "#f3f3f3"},
    "moerk": {"surface": "#191919", "ink": "#efefef", "ink2": "#9c9c9c", "grid": "#303030", "axis": "#474747",
              "one": "#338ced", "two": "#e76624", "band": "#262626"},
}
WIDTH = 440   # narrow on purpose: most readers see the figures on a phone

# word on the figure -> the exact forms counted (compounds such as "klimaforandringer" are not)
WORDS = [
    ("Grønland", ["grønland"]),
    ("børn", ["børn", "børnene"]),
    ("unge", ["unge"]),
    ("fællesskab", ["fællesskab", "fællesskabet"]),
    ("krig", ["krig", "krigen"]),
    ("fred", ["fred", "freden"]),
    ("frihed", ["frihed", "friheden"]),
    ("arbejdsløshed", ["arbejdsløshed", "arbejdsløsheden"]),
    ("soldater", ["soldater", "soldaterne"]),
    ("terror", ["terror", "terroren", "terrorisme", "terrorismen"]),
    ("klima", ["klima", "klimaet"]),
    ("corona", ["corona", "coronaen", "pandemi", "pandemien"]),
    ("Ukraine", ["ukraine"]),
    ("NATO", ["nato"]),
]
SAMPLE = ["Verden", "Grønland", "Børn", "Dronning Mary", "Sikkerhed", "NATO", "Fællesskab", "Tillid",
          "Ukraine", "Klima", "Kunstig intelligens", "Trump", "Skibidi"]
BINS = [0, .02, .05, .1, .2, .4, .6, .8, 1.01]


def read(name: str) -> list[dict]:
    with (ROOT / name).open(encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


class Svg:
    def __init__(self, width: int, height: int, theme: str, title: str, desc: str):
        self.w, self.h, self.c = width, height, THEMES[theme]
        self.parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" '
                      f'role="img" font-family="{FONT}">', f"<title>{escape(title)}</title>", f"<desc>{escape(desc)}</desc>",
                      f'<rect width="{width}" height="{height}" fill="{self.c["surface"]}"/>']

    def text(self, x, y, s, size=14, ink="ink", anchor="start", weight=400):
        self.parts.append(f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{self.c[ink]}" text-anchor="{anchor}" '
                          f'font-weight="{weight}">{escape(s)}</text>')

    def line(self, x1, y1, x2, y2, ink="grid", width=1, dash=""):
        extra = f' stroke-dasharray="{dash}"' if dash else ""
        self.parts.append(f'<line x1="{x1:g}" y1="{y1:g}" x2="{x2:g}" y2="{y2:g}" stroke="{self.c[ink]}" stroke-width="{width}"{extra}/>')

    def rect(self, x, y, w, h, ink, rx=0):
        self.parts.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{rx}" fill="{self.c[ink]}"/>')

    def dot(self, x, y, r, ink, ring=True):
        stroke = f' stroke="{self.c["surface"]}" stroke-width="2"' if ring else ""
        self.parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{self.c[ink]}"{stroke}/>')

    def save(self, name: str):
        (OUT / f"{name}.svg").write_text("\n".join(self.parts + ["</svg>"]) + "\n", encoding="utf-8")


def years_said() -> tuple[list[int], dict[str, set[int]]]:
    said, years = {}, set()
    for r in read("data/processed/word_counts_by_year.csv"):
        year = int(r["year"])
        if year >= 1972:
            years.add(year)
            said.setdefault(r["word"], set()).add(year)
    return sorted(years), {label: set().union(*(said.get(f, set()) for f in forms)) for label, forms in WORDS}


def timeline(theme: str) -> None:
    years, said = years_said()
    left, right, top, row = 116, 426, 112, 25
    last = years[-1]
    step = (right - left) / (last - 1972)
    x = lambda y: left + (y - 1972) * step
    height = top + row * len(WORDS) + 58
    s = Svg(WIDTH, height, theme, "Ord gennem tiden",
            "Hvilke nytårstaler siden 1972 hvert ord er sagt i. " + " ".join(f"{w}: {len(said[w])} af {len(years)} taler." for w, _ in WORDS))
    s.text(12, 28, "Nogle ord er der altid. Andre kommer og går.", 17, weight=600)
    s.text(12, 50, f"En prik for hver nytårstale, hvor ordet blev sagt, 1972–{last}", 13.5, "ink2")
    bottom = top + row * len(WORDS) - 8
    s.rect(x(2024) - step / 2, top - 14, x(last) - x(2024) + step, bottom - top + 18, "band", 3)
    s.text(x(last) + step / 2, top - 22, "Kong Frederik", 13, "ink2", "end")
    s.text(left - 3, top - 22, "Dronning Margrethe", 13, "ink2")
    for i, (label, _) in enumerate(WORDS):
        y = top + i * row
        s.text(left - 11, y + 5, label, 14.5, anchor="end")
        s.line(left - 3, y, right + 3, y)
        for year in years:
            if year in said[label]:
                s.dot(x(year), y, 2.6, "one", ring=False)
    for year in (1972, 1980, 1990, 2000, 2010, 2020):
        s.text(x(year), bottom + 22, str(year), 13, "ink2", "middle")
    s.text(12, height - 24, "Talen fra 1979 mangler.", 12.5, "ink2")
    s.text(12, height - 8, "Sammensatte ord som “klimaforandringer” tæller ikke med.", 12.5, "ink2")
    s.save(f"ord-gennem-tiden-{theme}")


def price_date() -> str:
    day = max(p.stem.split("_")[1] for p in (ROOT / "data/markets/snapshots").glob("prices_*.json"))
    return f"{int(day[8:])}. december"


def bids() -> list[tuple[str, float, float]]:
    forecast = {r["selection"]: float(r["p_forecast"]) for r in read("data/forecasts/2026/word_probabilities.csv")}
    edge = sorted((ROOT / "data/forecasts/2026/edge").glob("edge_*.csv"))[-1]
    odds = {r["selection"]: float(r["odds"]) for r in read(str(edge.relative_to(ROOT)))}
    unpriced = [w for w in SAMPLE if w not in odds]
    if unpriced:
        raise SystemExit(f"No price under this name in {edge.name}: {', '.join(unpriced)}. "
                         "A bookmaker may have renamed it: change SAMPLE, and the text in ../historien/3-buddet-paa-2026.md.")
    return sorted(((w, forecast[w], 1 / odds[w]) for w in SAMPLE), key=lambda t: -t[1])


def percent(p: float) -> str:
    return "under 1 %" if p < 0.01 else f"{100 * p:.0f} %"


def forecast_figure(theme: str) -> None:
    rows = bids()
    left, right, top, row = 148, 354, 128, 29
    x = lambda p: left + p * (right - left)
    height = top + row * len(rows) + 60
    s = Svg(WIDTH, height, theme, "Et udpluk af buddet på 2026-talen",
            " ".join(f"{w}: buddet {percent(p)}, oddsene {percent(m)}." for w, p, m in rows))
    s.text(12, 28, "Kommer ordet med? Et udpluk af buddet", 17, weight=600)
    s.dot(18, 49, 5.5, "one")
    s.text(29, 54, "Buddet", 13.5, "ink2")
    s.dot(18, 70, 5.5, "two")
    s.text(29, 75, f"De bedste odds lavet om til procent (til {price_date()})", 13.5, "ink2")
    bottom = top + row * len(rows) - 10
    for p in (0, .5, 1):
        s.line(x(p), top - 16, x(p), bottom)
        s.text(x(p), top - 22, f"{100 * p:.0f} %", 13, "ink2", "middle")
    for i, (word, p, m) in enumerate(rows):
        y = top + i * row
        s.text(left - 12, y + 5, word, 14.5, anchor="end")
        s.line(x(min(p, m)), y, x(max(p, m)), y, "axis", 2)
        s.dot(x(m), y, 6, "two")
        s.dot(x(p), y, 6, "one")
        s.text(WIDTH - 12, y + 5, percent(p), 13.5, anchor="end")
    s.text(12, height - 40, "Tallet til højre er buddet. Bookmakerens fortjeneste", 12.5, "ink2")
    s.text(12, height - 24, "ligger i oddsene, så de orange er for langt til højre.", 12.5, "ink2")
    s.text(12, height - 8, "Ordene er valgt med hånden. Det er ikke spilleråd.", 12.5, "ink2")
    s.save(f"bud-2026-{theme}")


def hits() -> list[tuple[int, float, float]]:
    rows = [r for r in read("data/forecasts/locked/predictions.csv") if r["vocabulary"] == "stand-in"]
    out = []
    for low, high in zip(BINS, BINS[1:]):
        inside = [(float(r["p_E4"]), int(r["said"])) for r in rows if low <= float(r["p_E4"]) < high]
        out.append((len(inside), sum(p for p, _ in inside) / len(inside), sum(k for _, k in inside) / len(inside)))
    return out


def calibration(theme: str) -> None:
    points = hits()
    left, right, top, bottom = 60, 330, 106, 376
    x = lambda p: left + p * (right - left)
    y = lambda p: bottom - p * (bottom - top)
    s = Svg(WIDTH, 436, theme, "Passer procenterne?",
            " ".join(f"Modellen sagde {100 * p:.0f} %, det skete {100 * k:.0f} % ({n} bud)." for n, p, k in points))
    s.text(12, 28, "Når modellen sagde 70 procent, skete det så?", 17, weight=600)
    s.text(12, 50, f"{sum(n for n, _, _ in points):,}".replace(",", ".") + " bud på talerne 2020–2025, delt i otte grupper", 13.5, "ink2")
    for p in (0, .25, .5, .75, 1):
        s.line(left, y(p), right, y(p))
        s.text(left - 10, y(p) + 4, f"{100 * p:.0f} %", 13, "ink2", "end")
        s.text(x(p), bottom + 20, f"{100 * p:.0f} %", 13, "ink2", "middle")
    s.line(x(0), y(0), x(1), y(1), "ink2", 1.5, "6 4")
    s.text(x(1) + 10, y(1) + 4, "helt rigtigt", 12.5, "ink2")
    for n, p, k in points:
        s.dot(x(p), y(k), 6.5, "one")
    n, p, k = points[-1]
    s.text(x(p) + 12, y(k) + 4, "For sikker her:", 13)
    s.text(x(p) + 12, y(k) + 21, f"sagde {100 * p:.0f} %,", 13)
    s.text(x(p) + 12, y(k) + 38, f"fik {100 * k:.0f} %", 13)
    s.text((left + right) / 2, bottom + 44, "Det sagde modellen", 13.5, "ink2", "middle")
    s.text(12, top - 20, "Så ofte blev ordet sagt", 13.5, "ink2")
    s.save(f"ramte-det-{theme}")


def share_card() -> None:
    years, said = years_said()
    left, right, top, row = 300, 1220, 318, 54
    step = (right - left) / (years[-1] - 1972)
    s = Svg(1280, 640, "lys", "Hvad siger kongen nytårsaften?", "Billede til deling af repoet")
    s.text(60, 118, "Hvad siger kongen nytårsaften?", 64, weight=700)
    s.text(60, 176, f"{len(years)} nytårstaler, 594 ord og et bud, der er lagt frem før talen", 32, "ink2")
    for i, word in enumerate(("Grønland", "krig", "terror", "corona", "NATO")):
        y = top + i * row
        s.text(left - 32, y + 10, word, 30, anchor="end")
        s.line(left, y, right, y)
        for year in sorted(said[word]):
            s.dot(left + (year - 1972) * step, y, 7.5, "one", ring=False)
    for year in (1972, 1980, 1990, 2000, 2010, 2020):
        s.text(left + (year - 1972) * step, top + 4 * row + 54, str(year), 24, "ink2", "middle")
    s.save("delekort")


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        timeline(theme)
        forecast_figure(theme)
        calibration(theme)
    share_card()
    return 0


if __name__ == "__main__":
    sys.exit(main())
