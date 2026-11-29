#!/usr/bin/env python3
"""Number every unit of a lesson for the teacher's read. Standard library only.

  lesson_review.py lesson.md --out learn/<topic>/qc/review/
  lesson_review.py lesson.md --out learn/<topic>/qc/review/ --tick P001-P004,P007 --note "checked facts against sources"
  lesson_review.py lesson.md --out learn/<topic>/qc/review/ --tick all --note "..."   (final pass, only after you really read every unit)

A unit is a paragraph, a list item, a table row or a fenced code block. Headings are not units; they
give each unit its section. Writes OUT/units.md (every unit with its ID) and OUT/issues.md.

issues.md is yours: write issue blocks (`## M001 | MAJOR | open`) anywhere in it. This script only
rewrites the Coverage checklist and keeps every other line, so issue blocks are never lost.

Ticks follow the TEXT of a unit, not its number: insert a paragraph and the later units keep their ticks
(with their new IDs); edit a unit and only that unit goes back to unread.
"""
import argparse
import hashlib
import os
import re
import sys


def split_units(text):
    units = []
    section = "(top)"
    lines = text.split("\n")
    i = 0
    para = []

    def flush():
        if para:
            units.append((section, " ".join(s.strip() for s in para).strip()))
            del para[:]

    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("```"):
            flush()
            block = [ln]
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                block.append(lines[i])
                i += 1
            block.append("```")
            units.append((section, "\n".join(block)))
        elif re.match(r"^#{1,6}\s", ln):
            flush()
            section = ln.lstrip("#").strip()
        elif not ln.strip():
            flush()
        elif re.match(r"^\s*([-*+]|\d+[.)])\s+", ln):
            flush()
            units.append((section, ln.strip()))
        elif ln.strip().startswith("|"):
            flush()
            if not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", ln):
                units.append((section, ln.strip()))
        else:
            para.append(ln)
        i += 1
    flush()
    return units


def h(s):
    return hashlib.sha1(s.encode("utf-8")).hexdigest()[:8]


COV_RE = re.compile(r"^- \[( |x)\] (P\d+) \(([0-9a-f]{8})\)(.*)$")
DEFAULT_HEAD = "# Issues\n\nOne block per issue, header line exactly: `## M001 | MAJOR | open` (statuses: open, fixed, blocked, accepted, out-of-scope).\n"


def parse_ids(spec):
    out = set()
    for part in spec.split(","):
        part = part.strip()
        m = re.fullmatch(r"P(\d+)-P(\d+)", part)
        if m:
            for n in range(int(m.group(1)), int(m.group(2)) + 1):
                out.add("P%03d" % n)
        elif re.fullmatch(r"P\d+", part):
            out.add("P%03d" % int(part[1:]))
        elif part:
            raise SystemExit("bad id or range: " + part)
    return out


def read_existing(path):
    """Return (kept_text, ticked_pool). kept_text is everything except the Coverage checklist lines."""
    if not os.path.exists(path):
        return DEFAULT_HEAD, {}
    text = open(path, encoding="utf-8").read()
    kept, pool = [], {}
    in_cov = False
    for ln in text.split("\n"):
        if ln.strip() == "## Coverage":
            in_cov = True
            continue
        m = COV_RE.match(ln)
        if m:
            if m.group(1) == "x":
                pool.setdefault(m.group(3), []).append(m.group(4))
            continue
        if in_cov and ln.startswith("## ") :
            in_cov = False
        kept.append(ln)
    body = "\n".join(kept).strip("\n")
    return (body + "\n") if body.strip() else DEFAULT_HEAD, pool


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tick", help="IDs or ranges to mark reviewed, e.g. P001-P004,P009, or the word all")
    ap.add_argument("--note", help="what you checked (required with --tick, 8+ characters)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    issues_path = os.path.join(a.out, "issues.md")
    kept_text, pool = read_existing(issues_path)
    text = open(a.file, encoding="utf-8").read()
    units = split_units(text)

    tick_ids = set()
    if a.tick:
        if not a.note or len(a.note.strip()) < 8:
            print("--tick needs --note with at least 8 characters saying what you checked")
            return 2
        if a.tick.strip().lower() == "all":
            tick_ids = set("P%03d" % n for n in range(1, len(units) + 1))
            print("note: --tick all asserts you read every unit; the gate cannot check that, you are the check")
        else:
            tick_ids = parse_ids(a.tick)
        unknown = tick_ids - set("P%03d" % n for n in range(1, len(units) + 1))
        if unknown:
            u = sorted(unknown)
            print("unknown units (this lesson has %d): %s%s" % (len(units), ", ".join(u[:8]), " ..." if len(u) > 8 else ""))
            return 2

    cov, kept = [], 0
    for n, (sec, body) in enumerate(units, 1):
        pid = "P%03d" % n
        hh = h(body)
        preview = " " + body[:60].replace("\n", " ")
        if pid in tick_ids:
            cov.append("- [x] %s (%s)%s :: %s" % (pid, hh, preview, a.note.strip()))
        elif pool.get(hh):
            rest = pool[hh].pop(0)
            cov.append("- [x] %s (%s)%s" % (pid, hh, rest if " :: " in rest else preview + " :: carried over"))
            kept += 1
        else:
            cov.append("- [ ] %s (%s)%s" % (pid, hh, preview))

    with open(os.path.join(a.out, "units.md"), "w", encoding="utf-8") as fh:
        fh.write("# Units of %s\n\nRead every unit in order. Section in brackets.\n\n" % os.path.basename(a.file))
        for n, (sec, body) in enumerate(units, 1):
            fh.write("### P%03d [%s]\n%s\n\n" % (n, sec, body))
    with open(issues_path, "w", encoding="utf-8") as fh:
        fh.write(kept_text.rstrip("\n") + "\n\n## Coverage\n" + "\n".join(cov) + "\n")
    done = sum(1 for c in cov if c.startswith("- [x]"))
    if a.tick:
        print("ticked %d; %d of %d units reviewed" % (len(tick_ids), done, len(units)))
    else:
        print("%d units written to %s; %d ticks carried over, %d to read" % (len(units), a.out, kept, len(units) - kept))
    return 0


if __name__ == "__main__":
    sys.exit(main())
