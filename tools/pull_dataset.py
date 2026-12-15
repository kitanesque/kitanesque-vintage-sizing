#!/usr/bin/env python3
"""Copy a newer dataset version from the Hugging Face dataset repo into this repo.

The monthly snapshot is published to Zenodo, Hugging Face and Kaggle by the shop's own script; this repo used to be updated by
hand and fell behind (the 7 Dec 2026 version reached GitHub only on 15 Dec). Run daily by .github/workflows/refresh-guides.yml:
when Hugging Face's CITATION.cff names a newer version than ours, the version's CSVs go into data/ (older dated CSVs stay, so
every version remains downloadable here) and README.md, CITATION.cff, data_dictionary.md, HOW-TO-CITE.md, CHANGELOG.md are
replaced. Nothing is written unless the whole version checks out. Standard library only.
"""
import json
import os
import re
import sys
import urllib.request

HF = "https://huggingface.co/datasets/kitanesque/kitanesque-vintage-sizing"
API = "https://huggingface.co/api/datasets/kitanesque/kitanesque-vintage-sizing"
DOCS = ("README.md", "CITATION.cff", "data_dictionary.md", "HOW-TO-CITE.md", "CHANGELOG.md")
REQUIRED = ("README.md", "CITATION.cff", "data_dictionary.md")
MIN_TABLES = 6


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "kitanesque-github-mirror"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def version_of(text):
    m = re.search(r'^version:\s*"?(\d{4}-\d{2}-\d{2})"?\s*$', text, re.M)
    return m.group(1) if m else None


def output(name, value):
    out = os.environ.get("GITHUB_OUTPUT")
    if out:
        with open(out, "a") as f:
            f.write("%s=%s\n" % (name, value))


def main():
    here = version_of(open("CITATION.cff", encoding="utf-8").read()) if os.path.isfile("CITATION.cff") else None
    hf_cff = get(HF + "/resolve/main/CITATION.cff").decode("utf-8", "replace")
    v = version_of(hf_cff)
    if not v:
        sys.exit("no version line in the Hugging Face CITATION.cff - nothing written")
    if here and v <= here:
        print("GitHub already has version %s (Hugging Face: %s) - nothing to do" % (here, v))
        return
    tree = json.loads(get(API + "/tree/main/data"))
    csvs = sorted(f["path"] for f in tree if f.get("type") == "file" and f["path"].endswith("-%s.csv" % v))
    if len(csvs) < MIN_TABLES:
        sys.exit("only %d CSV files for version %s on Hugging Face - nothing written" % (len(csvs), v))
    files = {}
    for p in csvs:
        b = get(HF + "/resolve/main/" + p)
        head = b[:300].decode("utf-8", "replace")
        if len(b) < 200 or head.startswith("version https://git-lfs") or "," not in head.split("\n", 1)[0]:
            sys.exit("%s does not look like a CSV table - nothing written" % p)
        files[p] = b
    names = {f["path"] for f in json.loads(get(API + "/tree/main")) if f.get("type") == "file"}
    for d in DOCS:
        if d not in names:
            if d in REQUIRED:
                sys.exit("%s is missing on Hugging Face - nothing written" % d)
            print("%s is not on Hugging Face - the copy here is left as it is" % d)
            continue
        b = get(HF + "/resolve/main/" + d)
        if len(b) < 300:
            sys.exit("%s on Hugging Face is only %d bytes - nothing written" % (d, len(b)))
        if d in ("README.md", "CITATION.cff") and v not in b.decode("utf-8", "replace"):
            sys.exit("%s on Hugging Face does not name version %s - nothing written" % (d, v))
        files[d] = b
    os.makedirs("data", exist_ok=True)
    for p, b in files.items():
        with open(p, "wb") as f:
            f.write(b)
    rows = sum(max(b.count(b"\n") - 1, 0) for p, b in files.items() if p.startswith("data/"))
    print("version %s copied from Hugging Face: %d tables (~%d rows) + %d documents (was %s)"
          % (v, len(csvs), rows, len(files) - len(csvs), here or "none"))
    output("version", v)


if __name__ == "__main__":
    main()
