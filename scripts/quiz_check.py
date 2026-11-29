#!/usr/bin/env python3
"""Validate a quiz.json (also exam.json). Standard library only.

  quiz_check.py quiz.json

FAIL: bad schema, duplicate IDs, unknown objective, key not among the options, missing explanation,
an objective with no item. WARN: lopsided answer positions, longest-option-is-right pattern,
near-duplicate prompts, "all/none of the above", very short explanations, no difficulty spread.
Exit 1 on any FAIL. A pass means the file is well formed, not that the keys are right: solve each item yourself.
"""
import difflib
import json
import sys

TYPES = ("mcq", "multi", "tf", "numeric", "short", "explain")


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(sys.argv) == 2 else 2
    try:
        q = json.load(open(sys.argv[1], encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("FAIL cannot read JSON: %s" % exc)
        return 1
    fails, warns = [], []
    F = fails.append
    W = warns.append
    if not isinstance(q, dict):
        print("FAIL top level must be an object")
        return 1
    objs = q.get("objectives")
    items = q.get("items")
    if not isinstance(objs, list) or not objs:
        F("objectives: a non-empty list is required")
        objs = []
    if not isinstance(items, list) or not items:
        F("items: a non-empty list is required")
        items = []
    oids = set()
    for o in objs:
        if not isinstance(o, dict) or not o.get("id") or not o.get("text"):
            F("objective needs id and text: %r" % (o,))
            continue
        if o["id"] in oids:
            F("duplicate objective id %s" % o["id"])
        oids.add(o["id"])
    seen = set()
    tested = set()
    positions = []
    longest_right = 0
    mcq_n = 0
    prompts = []
    diffs = set()
    for it in items:
        if not isinstance(it, dict):
            F("item is not an object: %r" % (it,))
            continue
        iid = it.get("id", "?")
        if iid in seen:
            F("%s: duplicate id" % iid)
        seen.add(iid)
        for k in ("id", "objective", "type", "prompt", "explanation"):
            if not it.get(k) and it.get(k) != 0:
                F("%s: missing %s" % (iid, k))
        t = it.get("type")
        if t not in TYPES:
            F("%s: type must be one of %s" % (iid, ", ".join(TYPES)))
        obj = it.get("objective")
        if obj and obj not in oids:
            F("%s: unknown objective %s" % (iid, obj))
        if obj:
            tested.add(obj)
        if it.get("difficulty") not in (1, 2, 3):
            W("%s: difficulty should be 1, 2 or 3" % iid)
        else:
            diffs.add(it["difficulty"])
        ex = it.get("explanation") or ""
        if ex and len(ex) < 15:
            W("%s: explanation is very short" % iid)
        p = it.get("prompt") or ""
        prompts.append((iid, p))
        if t in ("mcq", "multi"):
            opts = it.get("options")
            if not isinstance(opts, list) or len(opts) < 3:
                F("%s: needs at least 3 options" % iid)
                continue
            if len(set(str(o).strip().lower() for o in opts)) != len(opts):
                F("%s: duplicate options" % iid)
            ans = it.get("answer")
            if t == "mcq":
                if not isinstance(ans, int) or isinstance(ans, bool) or not 0 <= ans < len(opts):
                    F("%s: answer must be an option index 0..%d" % (iid, len(opts) - 1))
                else:
                    mcq_n += 1
                    positions.append(ans)
                    if len(str(opts[ans])) == max(len(str(o)) for o in opts):
                        longest_right += 1
            else:
                if not isinstance(ans, list) or not ans or any((not isinstance(a, int) or not 0 <= a < len(opts)) for a in ans):
                    F("%s: multi answer must be a non-empty list of option indexes" % iid)
            if any("all of the above" in str(o).lower() or "none of the above" in str(o).lower() for o in opts):
                W("%s: avoid 'all/none of the above'" % iid)
        elif t == "tf":
            if not isinstance(it.get("answer"), bool):
                F("%s: tf answer must be true or false" % iid)
        elif t == "numeric":
            a = it.get("answer")
            if not isinstance(a, (int, float)) or isinstance(a, bool):
                F("%s: numeric answer must be a number" % iid)
        elif t == "short":
            if not it.get("answer") and not it.get("accept"):
                F("%s: short needs answer or accept" % iid)
        elif t == "explain":
            r = it.get("rubric")
            if not isinstance(r, list) or len(r) < 2:
                F("%s: explain needs a rubric list of at least 2 points" % iid)
    for o in sorted(oids - tested):
        F("objective %s has no item" % o)
    if mcq_n >= 6:
        top = max(positions.count(i) for i in set(positions))
        if top >= 4 and top / float(mcq_n) > 0.6:
            W("answer positions are lopsided (%d of %d mcq share one position)" % (top, mcq_n))
        if longest_right >= 4 and longest_right / float(mcq_n) > 0.7:
            W("the longest option is correct in %d of %d mcq items; test-wise learners will guess it" % (longest_right, mcq_n))
    for i in range(len(prompts)):
        for j in range(i + 1, len(prompts)):
            if difflib.SequenceMatcher(None, prompts[i][1].lower(), prompts[j][1].lower()).ratio() > 0.9:
                W("%s and %s look like near-duplicates" % (prompts[i][0], prompts[j][0]))
    if len(items) >= 6 and len(diffs) < 2:
        W("no difficulty spread: use easy, medium and hard items")
    for m in fails:
        print("FAIL " + m)
    for m in warns:
        print("WARN " + m)
    print("quiz_check: %d items, %d objectives, %d FAIL, %d WARN" % (len(items), len(objs), len(fails), len(warns)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
