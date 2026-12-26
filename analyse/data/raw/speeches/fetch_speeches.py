#!/usr/bin/env python3
"""Rebuild text/<year>.txt for every Danish royal New Year's speech in manifest.json.

For each manifest entry with a text_file, the first URL in "sources" is downloaded,
the speech text is extracted with a site-specific rule, and written as plain UTF-8
(one paragraph per block, paragraphs separated by a blank line).

Usage:
    python3 fetch_speeches.py                 # rebuild into text/
    python3 fetch_speeches.py --out DIR       # rebuild into DIR (e.g. to compare)
    python3 fetch_speeches.py --check         # rebuild into a temp dir and compare sha256

Requires: requests, beautifulsoup4.
"""
import argparse
import hashlib
import json
import pathlib
import re
import sys
import tempfile
import time

import requests
from bs4 import BeautifulSoup

HERE = pathlib.Path(__file__).resolve().parent
USER_AGENT = "Mozilla/5.0 (compatible; speech-corpus-builder/1.0)"
PAUSE_SECONDS = 1.5

# CSS selector of the element that holds the speech text, per site.
CONTAINERS = {
    "dansketaler.dk": "div.speech-article-content",
    "kongehuset.dk": "div.rich-text__container__content",
}
BLOCK_TAGS = {"p", "div", "h1", "h2", "h3", "h4", "h5", "h6", "li", "blockquote"}


def site_of(url):
    for site in CONTAINERS:
        if site in url:
            return site
    raise ValueError(f"No extraction rule for {url}")


def fetch(url, session):
    resp = session.get(url, headers={"User-Agent": USER_AGENT}, timeout=60)
    resp.raise_for_status()
    resp.encoding = "utf-8"
    return resp.text


def clean(text):
    text = text.replace(" ", " ").replace("​", "")
    return re.sub(r"[ \t\r\f\v]+", " ", text).strip()


def extract_paragraphs(html, url):
    """Return the speech as a list of paragraphs."""
    soup = BeautifulSoup(html, "html.parser")
    container = soup.select_one(CONTAINERS[site_of(url)])
    if container is None:
        raise ValueError(f"Speech container not found in {url}")
    for tag in container.find_all(["script", "style", "figure", "figcaption", "sup"]):
        tag.decompose()
    for br in container.find_all("br"):
        br.replace_with("\n")
    # Leaf blocks: block elements that contain no other block elements.
    leaves = [el for el in container.find_all(BLOCK_TAGS)
              if not el.find(BLOCK_TAGS)]
    if not leaves:
        leaves = [container]
    paragraphs = []
    for el in leaves:
        for line in el.get_text().split("\n"):
            line = clean(line)
            # Skip empty lines and section-break ornaments such as "* * *".
            if line and not re.fullmatch(r"[*\s]+", line):
                paragraphs.append(line)
    if site_of(url) == "kongehuset.dk":
        paragraphs = trim_kongehuset(paragraphs)
    return paragraphs


def trim_kongehuset(paragraphs):
    """Drop a leading all-caps page title and the link list after the closing words."""
    if paragraphs and paragraphs[0].isupper() and "NYTÅRSTALE" in paragraphs[0]:
        paragraphs = paragraphs[1:]
    closings = [i for i, p in enumerate(paragraphs) if p.upper().startswith("GUD BEVARE")]
    if closings:
        paragraphs = paragraphs[: closings[-1] + 1]
    return paragraphs


def to_text(paragraphs):
    return "\n\n".join(paragraphs) + "\n"


def sha256(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def rebuild(out_dir, manifest):
    session = requests.Session()
    results = {}
    first = True
    for entry in manifest:
        if not entry.get("text_file"):
            continue
        url = entry["sources"][0]["url"]
        if not first:
            time.sleep(PAUSE_SECONDS)
        first = False
        text = to_text(extract_paragraphs(fetch(url, session), url))
        path = out_dir / entry["text_file"]
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        results[entry["year"]] = sha256(text)
        print(f"{entry['year']}: {len(text.split())} words  {url}")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=pathlib.Path, default=HERE)
    ap.add_argument("--check", action="store_true",
                    help="rebuild into a temp dir and compare with manifest sha256")
    args = ap.parse_args()
    (HERE / "cache").mkdir(exist_ok=True)
    manifest = json.loads((HERE / "manifest.json").read_text(encoding="utf-8"))
    out = pathlib.Path(tempfile.mkdtemp(dir=HERE / "cache")) if args.check else args.out
    hashes = rebuild(out, manifest)
    if args.check:
        bad = [e["year"] for e in manifest
               if e.get("text_file") and hashes.get(e["year"]) != e["sha256"]]
        print(f"checked {len(hashes)} files; mismatches: {bad or 'none'}")
        sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
