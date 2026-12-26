#!/usr/bin/env python3
"""Re-download Statistics Denmark table FORV1 (Consumer confidence indicator, F1) to consumer_confidence.csv.

Request: POST https://api.statbank.dk/v1/data
  {"table": "FORV1", "format": "BULK", "lang": "en",
   "variables": [{"code": "INDIKATOR", "values": ["F1"]}, {"code": "Tid", "values": ["*"]}]}
"""
import csv, io, json, os, urllib.request

URL = "https://api.statbank.dk/v1/data"
BODY = {"table": "FORV1", "format": "BULK", "lang": "en",
        "variables": [{"code": "INDIKATOR", "values": ["F1"]},
                      {"code": "Tid", "values": ["*"]}]}

def main():
    req = urllib.request.Request(URL, data=json.dumps(BODY).encode(),
                                 headers={"Content-Type": "application/json",
                                          "User-Agent": "Mozilla/5.0 (data-collection script)"})
    raw = urllib.request.urlopen(req, timeout=60).read().decode("utf-8-sig")
    rows = list(csv.DictReader(io.StringIO(raw), delimiter=";"))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "consumer_confidence.csv")
    with open(out, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["month", "value"])
        for r in sorted(rows, key=lambda r: r["TID"]):
            t = r["TID"]  # e.g. 1974M10
            v = r["INDHOLD"].strip()
            w.writerow([f"{t[:4]}-{t[5:7]}", v if v not in ("..", "") else ""])
    print(f"wrote {len(rows)} rows to {out}; '..' (not available) written as empty value")

if __name__ == "__main__":
    main()
