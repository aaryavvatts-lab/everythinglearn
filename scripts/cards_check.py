#!/usr/bin/env python3
"""Validate cards.json and optionally export an Anki-importable file. Standard library only.

  cards_check.py cards.json [--anki cards.tsv]

FAIL: bad schema, duplicate ids or fronts, empty sides, broken cloze. WARN: very long cards,
cards with several facts, a front that is not a question or cloze.
The Anki file is tab-separated: front, back, tags (import with "Fields separated by: Tab", HTML allowed).
"""
import argparse
import json
import re
import sys


def norm(s):
    return re.sub(r"\W+", " ", s.lower()).strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--anki")
    a = ap.parse_args()
    try:
        d = json.load(open(a.file, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("FAIL cannot read JSON: %s" % exc)
        return 1
    cards = d.get("cards") if isinstance(d, dict) else None
    if not isinstance(cards, list) or not cards:
        print("FAIL cards: a non-empty list is required")
        return 1
    fails, warns = [], []
    ids, fronts = set(), {}
    for c in cards:
        if not isinstance(c, dict):
            fails.append("card is not an object: %r" % (c,))
            continue
        cid = c.get("id", "?")
        if cid in ids:
            fails.append("%s: duplicate id" % cid)
        ids.add(cid)
        f, b = (c.get("front") or "").strip(), (c.get("back") or "").strip()
        if not f:
            fails.append("%s: empty front" % cid)
        cloze = bool(re.search(r"\{\{c\d+::", f))
        if c.get("cloze") and not cloze:
            fails.append("%s: marked cloze but front has no {{c1::...}}" % cid)
        if cloze:
            if f.count("{{") != f.count("}}"):
                fails.append("%s: unbalanced cloze braces" % cid)
        elif not b:
            fails.append("%s: empty back" % cid)
        if norm(f) in fronts:
            fails.append("%s: same front as %s" % (cid, fronts[norm(f)]))
        fronts[norm(f)] = cid
        if len(f) > 300 or len(b) > 300:
            warns.append("%s: very long card; split it (one idea per card)" % cid)
        if b.count(";") + b.count("\n") >= 3:
            warns.append("%s: back lists several facts; one fact per card remembers better" % cid)
        if f and not cloze and "?" not in f and len(f.split()) > 3:
            warns.append("%s: front is not a question or cloze; a question prompts retrieval" % cid)
    for m in fails:
        print("FAIL " + m)
    for m in warns:
        print("WARN " + m)
    print("cards_check: %d cards, %d FAIL, %d WARN" % (len(cards), len(fails), len(warns)))
    if fails:
        return 1
    if a.anki:
        with open(a.anki, "w", encoding="utf-8") as fh:
            fh.write("#separator:tab\n#html:true\n#tags column:3\n")
            for c in cards:
                front = c["front"].replace("\t", " ").replace("\n", "<br>")
                back = (c.get("back") or "").replace("\t", " ").replace("\n", "<br>")
                tags = " ".join(t.replace(" ", "_") for t in c.get("tags", []))
                fh.write("%s\t%s\t%s\n" % (front, back, tags))
        print("wrote %s (%d cards)" % (a.anki, len(cards)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
