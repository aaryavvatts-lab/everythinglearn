#!/usr/bin/env python3
"""Number every unit of a lesson for the teacher's read. Standard library only.

  lesson_review.py lesson.md --out qc/review/
  lesson_review.py lesson.md --out qc/review/ --tick P001-P004,P007 --note "checked facts against sources"

A unit is a paragraph, a list item, a table row or a fenced code block. Headings are not units; they
give each unit its section. Writes OUT/units.md (every unit with its ID) and OUT/issues.md (your issue
blocks plus a Coverage checklist). Re-running keeps ticks for units whose text did not change and
un-ticks the ones that did. Read every unit, then tick it with a note. Gate with issue_register.py.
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


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--out", required=True)
    ap.add_argument("--tick", help="IDs or ranges to mark reviewed, e.g. P001-P004,P009, or the word all (only after you really read every unit)")
    ap.add_argument("--note", help="what you checked (required with --tick, 8+ characters)")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    issues_path = os.path.join(a.out, "issues.md")
    existing = open(issues_path, encoding="utf-8").read() if os.path.exists(issues_path) else ""
    head, _, cov_old = existing.partition("\n## Coverage\n")
    if not head.strip():
        head = "# Issues\n\nOne block per issue, header line exactly: `## M001 | MAJOR | open`\n"
    old = {}
    for ln in cov_old.split("\n"):
        m = COV_RE.match(ln)
        if m:
            old[m.group(2)] = (m.group(1), m.group(3), m.group(4))

    if a.tick:
        if not a.note or len(a.note.strip()) < 8:
            print("--tick needs --note with at least 8 characters saying what you checked")
            return 2
        text = open(a.file, encoding="utf-8").read()
        units = split_units(text)
        ids = set("P%03d" % n for n in range(1, len(units) + 1)) if a.tick.strip().lower() == "all" else parse_ids(a.tick)
        new = {}
        for n, (sec, body) in enumerate(units, 1):
            pid = "P%03d" % n
            hh = h(body)
            prev = old.get(pid)
            if pid in ids:
                new[pid] = ("x", hh, " " + body[:60].replace("\n", " ") + " :: " + a.note.strip())
            elif prev and prev[1] == hh:
                new[pid] = prev
            else:
                new[pid] = (" ", hh, " " + body[:60].replace("\n", " "))
        unknown = ids - set(new)
        if unknown:
            u = sorted(unknown)
            print("unknown units (this lesson has %d): %s%s" % (len(units), ", ".join(u[:8]), " ..." if len(u) > 8 else ""))
            return 2
        write(issues_path, head, units, new)
        done = sum(1 for v in new.values() if v[0] == "x")
        print("ticked %d; %d of %d units reviewed" % (len(ids), done, len(new)))
        return 0

    text = open(a.file, encoding="utf-8").read()
    units = split_units(text)
    new = {}
    kept = 0
    for n, (sec, body) in enumerate(units, 1):
        pid = "P%03d" % n
        hh = h(body)
        prev = old.get(pid)
        if prev and prev[1] == hh and prev[0] == "x":
            new[pid] = prev
            kept += 1
        else:
            new[pid] = (" ", hh, " " + body[:60].replace("\n", " "))
    with open(os.path.join(a.out, "units.md"), "w", encoding="utf-8") as fh:
        fh.write("# Units of %s\n\nRead every unit in order. Section in brackets.\n\n" % os.path.basename(a.file))
        for n, (sec, body) in enumerate(units, 1):
            fh.write("### P%03d [%s]\n%s\n\n" % (n, sec, body))
    write(issues_path, head, units, new)
    print("%d units written to %s; %d ticks kept, %d to read" % (len(units), a.out, kept, len(units) - kept))
    return 0


def write(path, head, units, cov):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(head.rstrip() + "\n\n## Coverage\n")
        for n in range(1, len(units) + 1):
            pid = "P%03d" % n
            box, hh, rest = cov[pid]
            fh.write("- [%s] %s (%s)%s\n" % (box, pid, hh, rest))


if __name__ == "__main__":
    sys.exit(main())
