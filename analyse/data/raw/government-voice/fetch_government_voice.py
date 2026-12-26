#!/usr/bin/env python3
"""Rebuild the government-voice text files from the URLs in manifest.json.

Usage:
    python3 fetch_government_voice.py            # fetch every URL, rewrite text/*.txt
    python3 fetch_government_voice.py --check    # fetch and only compare with existing files
    python3 fetch_government_voice.py --cache DIR  # use/keep raw HTML in DIR (default: cache/raw)

Sources handled:
  * dansketaler.dk  (/tale/<slug>): text in <div class="speech-article-content">
  * stm.dk          (/statsministeren/taler/<slug>/): text in the rich-text body

The extraction never edits wording: HTML is turned into paragraphs
(one paragraph per block element / line break), whitespace is normalised,
and paragraphs are joined with a blank line.
"""
import argparse
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
PAUSE = 1.5


def fetch(url, retries=4):
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "da,en;q=0.5"})
            with urllib.request.urlopen(req, timeout=60) as r:
                data = r.read()
            if data:
                return data.decode("utf-8", errors="replace")
        except Exception as e:  # network hiccups: retry with back-off
            last = e
        time.sleep(PAUSE * (attempt + 2))
    raise RuntimeError(f"could not fetch {url}: {last}")


def block_at(h, start_pat):
    """Return inner HTML of the first <div ...> matching start_pat (balanced div matching)."""
    m = re.search(start_pat, h)
    if not m:
        return None
    i = m.end()
    depth = 1
    for t in re.finditer(r"<(/?)div\b[^>]*>", h[i:]):
        depth += -1 if t.group(1) else 1
        if depth == 0:
            return h[i:i + t.start()]
    return h[i:]


def html_to_paragraphs(fragment):
    s = re.sub(r"<(script|style)\b.*?</\1>", "", fragment, flags=re.S | re.I)
    s = re.sub(r"<br\s*/?>", "\n", s, flags=re.I)
    s = re.sub(r"</(div|p|h[1-6]|li|blockquote|tr)>", "\n", s, flags=re.I)
    s = re.sub(r"<(div|p|h[1-6]|li|blockquote|tr)\b[^>]*>", "\n", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).replace(" ", " ").replace("\r", "")
    paras = []
    for line in s.split("\n"):
        line = re.sub(r"[ \t​]+", " ", line).strip()
        if line:
            paras.append(line)
    return paras


def extract_dansketaler(h):
    inner = block_at(h, r'<div class="speech-article-content"[^>]*>')
    if inner is None:
        return None
    return html_to_paragraphs(inner)


def extract_stm(h):
    # stm.dk speech pages: the speech is in one or more rich-text modules inside <main>
    a = h.find("<main")
    b = h.find("</main>", a)
    main = h[a:b] if a >= 0 and b > a else h
    parts = []
    for m in re.finditer(r'<div class="[^"]*\brich-text\b[^"]*"[^>]*>', main):
        inner = block_at(main[m.start():], r'<div class="[^"]*\brich-text\b[^"]*"[^>]*>')
        if inner:
            parts.extend(html_to_paragraphs(inner))
    return parts or None


def extract(url, h):
    if "dansketaler.dk" in url:
        return extract_dansketaler(h)
    if "stm.dk" in url:
        return extract_stm(h)
    raise ValueError("no extractor for " + url)


def text_of(url, h):
    paras = extract(url, h)
    if not paras:
        return None
    return "\n\n".join(paras) + "\n"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", default=os.path.join(HERE, "manifest.json"))
    ap.add_argument("--cache", default=os.path.join(HERE, "cache", "raw"))
    ap.add_argument("--check", action="store_true", help="do not write, only compare")
    ap.add_argument("--offline", action="store_true", help="use cached HTML only")
    args = ap.parse_args()
    os.makedirs(args.cache, exist_ok=True)
    entries = json.load(open(args.manifest, encoding="utf-8"))
    same = diff = fail = 0
    last_host_time = {}
    for e in entries:
        url = e["url"]
        key = re.sub(r"[^A-Za-z0-9]+", "_", url.split("//", 1)[-1]).strip("_")[:150] + ".html"
        cpath = os.path.join(args.cache, key)
        if os.path.exists(cpath) and os.path.getsize(cpath) > 0:
            h = open(cpath, encoding="utf-8").read()
        elif args.offline:
            print("MISSING CACHE", e["id"]); fail += 1; continue
        else:
            host = url.split("/")[2]
            wait = PAUSE - (time.time() - last_host_time.get(host, 0))
            if wait > 0:
                time.sleep(wait)
            try:
                h = fetch(url)
            except Exception as ex:
                print("FETCH FAIL", e["id"], ex); fail += 1; continue
            finally:
                last_host_time[host] = time.time()
            open(cpath, "w", encoding="utf-8").write(h)
        txt = text_of(url, h)
        if txt is None:
            print("NO TEXT", e["id"]); fail += 1; continue
        sha = hashlib.sha256(txt.encode("utf-8")).hexdigest()
        out = os.path.join(HERE, e["text_file"])
        if sha == e.get("sha256"):
            same += 1
        else:
            diff += 1
            print("DIFFERS", e["id"], sha[:12], "manifest:", (e.get("sha256") or "")[:12])
        if not args.check:
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "w", encoding="utf-8").write(txt)
    print(f"identical={same} differing={diff} failed={fail} total={len(entries)}")
    return 0 if (diff == 0 and fail == 0) else 1


if __name__ == "__main__":
    sys.exit(main())
