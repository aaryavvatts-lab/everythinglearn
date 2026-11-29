#!/usr/bin/env python3
"""Grade the Learning Ledger. Standard library only.

  ledger_check.py ledger.md

Reads table rows whose first cell is L1, L2, ... and whose Status cell is OPEN, PASS, FAIL, BLOCKED, N/A or WITHHELD.
Exit 1 while anything is OPEN or FAIL. BLOCKED (needs the learner), N/A (cannot apply, say why) and
WITHHELD (held back on purpose, e.g. a graded essay under the integrity rule) are allowed but listed.
"""
import re
import sys


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    try:
        text = open(sys.argv[1], encoding="utf-8").read()
    except OSError as exc:
        print("cannot read %s: %s" % (sys.argv[1], exc))
        return 2
    rows = []
    for line in text.split("\n"):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and re.fullmatch(r"L\d+", cells[0]):
            status = next((c.upper() for c in cells[1:] if c.upper() in ("OPEN", "PASS", "FAIL", "BLOCKED", "N/A", "WITHHELD")), None)
            rows.append((cells[0], status, cells[2]))
    if not rows:
        print("no ledger rows found (expected a table whose first cell is L1, L2, ...)")
        return 2
    tally = {}
    for rid, st, req in rows:
        tally[st] = tally.get(st, 0) + 1
        if st != "PASS":
            print("%-4s %-8s %s" % (rid, st or "NO-STATUS", req[:80]))
    print("ledger: %d requirements; " % len(rows) + ", ".join("%s %s" % (v, k) for k, v in sorted(tally.items(), key=lambda kv: str(kv[0]))))
    if any(r[1] in ("OPEN", "FAIL", None) for r in rows):
        print("LEDGER: NOT DONE")
        return 1
    extra = [k for k in ("BLOCKED", "N/A", "WITHHELD") if tally.get(k)]
    print("LEDGER: DONE" + (" (%s: say so in the report)" % ", ".join(extra) if extra else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
