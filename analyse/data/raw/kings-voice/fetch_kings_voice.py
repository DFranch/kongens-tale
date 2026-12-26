#!/usr/bin/env python3
"""Rebuild the "King's voice" speech texts from the URLs in manifest.json.

For every manifest entry the script downloads the page (kongehuset.dk or
dansketaler.dk), extracts the speech body, writes text/<id>.txt (UTF-8, one
blank line between paragraphs) and compares the SHA-256 of the result with the
value stored in the manifest.

Usage:
    python3 fetch_kings_voice.py                    # rebuild text/ and verify
    python3 fetch_kings_voice.py --outdir /some/dir  # write texts elsewhere
    python3 fetch_kings_voice.py --cache cache/pages # reuse/keep raw HTML
    python3 fetch_kings_voice.py --update-manifest   # store sha256/n_words

Only the speech body is kept. Dropped: the site boilerplate line "(Det talte
ord gælder)" / "(Check against delivery)" and cross-link labels such as
"Læs H.M. Dronningens tale". Nothing else is changed.
"""
import argparse
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from html.parser import HTMLParser

USER_AGENT = "Mozilla/5.0 (compatible; speech-corpus-research/1.0)"
PAUSE_SECONDS = 1.5
BOILERPLATE = re.compile(
    r"^\(?\s*(det talte ord gælder|check against delivery|the spoken word applies)\s*\)?\.?$",
    re.IGNORECASE,
)
# Link labels the site places inside the text ("Læs H.M. Dronningens tale").
SITE_LINK = re.compile(r"^Læs H\.M\. (Kongens|Dronningens) .{0,90}$")
BLOCK_TAGS = {"p", "h1", "h2", "h3", "h4", "h5", "h6", "li", "div", "blockquote", "tr"}


class BlockExtractor(HTMLParser):
    """Collect text blocks inside elements whose class matches `container_class`."""

    def __init__(self, container_class):
        super().__init__(convert_charrefs=True)
        self.container_class = container_class
        self.depth = 0          # nesting depth inside a matching container
        self.blocks = []
        self.current = []

    def _flush(self):
        text = "".join(self.current)
        self.current = []
        lines = [re.sub(r"[ \t  ​]+", " ", ln).strip() for ln in text.split("\n")]
        lines = [ln for ln in lines if ln]
        if lines:
            self.blocks.append("\n".join(lines))

    def handle_starttag(self, tag, attrs):
        if self.depth:
            if tag not in ("br", "img", "hr", "input", "meta", "link"):
                self.depth += 1
            if tag == "br":
                self.current.append("\n")
            elif tag in BLOCK_TAGS:
                self._flush()
            return
        classes = (dict(attrs).get("class") or "").split()
        if self.container_class in classes:
            self.depth = 1

    def handle_startendtag(self, tag, attrs):
        if self.depth and tag == "br":
            self.current.append("\n")

    def handle_endtag(self, tag):
        if not self.depth:
            return
        if tag in BLOCK_TAGS:
            self._flush()
        if tag not in ("br", "img", "hr", "input", "meta", "link"):
            self.depth -= 1
            if self.depth == 0:
                self._flush()

    def handle_data(self, data):
        if self.depth:
            self.current.append(data.replace("\n", " "))


def extract_speech(url, page_html):
    host = urllib.parse.urlparse(url).netloc
    if "kongehuset.dk" in host:
        container = "rich-text__container__content"
    elif "dansketaler.dk" in host:
        container = "speech-article-content"
    else:
        raise ValueError("unknown source: " + url)
    parser = BlockExtractor(container)
    parser.feed(page_html)
    parser.close()
    blocks = []
    for block in parser.blocks:
        lines = [ln for ln in block.split("\n") if not (BOILERPLATE.match(ln) or SITE_LINK.match(ln))]
        if lines:
            blocks.append("\n".join(lines))
    return "\n\n".join(blocks) + "\n"


def quote_url(url):
    return urllib.parse.quote(url, safe=":/?=&%#+,;@!$'()*~-._")


def fetch(url, cache_dir):
    cache_file = None
    if cache_dir:
        cache_file = os.path.join(cache_dir, hashlib.sha1(url.encode()).hexdigest()[:16] + ".html")
        if os.path.exists(cache_file):
            with open(cache_file, encoding="utf-8") as fh:
                return fh.read(), False
    request = urllib.request.Request(quote_url(url), headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=60) as response:
        body = response.read().decode("utf-8", errors="replace")
    if cache_file:
        os.makedirs(cache_dir, exist_ok=True)
        with open(cache_file, "w", encoding="utf-8") as fh:
            fh.write(body)
    return body, True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    here = os.path.dirname(os.path.abspath(__file__))
    ap.add_argument("--manifest", default=os.path.join(here, "manifest.json"))
    ap.add_argument("--outdir", default=here, help="directory that receives text/<id>.txt")
    ap.add_argument("--cache", default=None, help="optional directory for raw HTML")
    ap.add_argument("--update-manifest", action="store_true")
    args = ap.parse_args()

    with open(args.manifest, encoding="utf-8") as fh:
        manifest = json.load(fh)

    ok = mismatched = failed = 0
    for entry in manifest:
        try:
            page, from_network = fetch(entry["url"], args.cache)
        except Exception as exc:  # network errors are reported, not fatal
            print("FAIL  %s  %s" % (entry["id"], exc))
            failed += 1
            continue
        text = extract_speech(entry["url"], page)
        out_path = os.path.join(args.outdir, entry["text_file"])
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        n_words = len(re.findall(r"\w+(?:[-'’]\w+)*", text))
        if args.update_manifest:
            entry["sha256"], entry["n_words"] = digest, n_words
            ok += 1
        elif digest == entry.get("sha256"):
            ok += 1
        else:
            mismatched += 1
            print("DIFF  %s" % entry["id"])
        if from_network:
            time.sleep(PAUSE_SECONDS)

    if args.update_manifest:
        with open(args.manifest, "w", encoding="utf-8") as fh:
            json.dump(manifest, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
    print("entries=%d ok=%d mismatched=%d failed=%d" % (len(manifest), ok, mismatched, failed))
    return 1 if (mismatched or failed) else 0


if __name__ == "__main__":
    sys.exit(main())
