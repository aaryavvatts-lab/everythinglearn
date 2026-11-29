#!/usr/bin/env python3
"""Export a quiz WITHOUT its answers, for the blind-learner check. Standard library only.

  quiz_blind.py quiz.json [--out blind.md]

Writes the questions (and options, lettered) with no keys, explanations or rubrics, so a fresh agent can
answer them after studying only the lesson. Hand that file, plus lesson.md, to the blind learner.
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quiz")
    ap.add_argument("--out")
    a = ap.parse_args()
    try:
        q = json.load(open(a.quiz, encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print("error: %s" % exc)
        return 2
    out = ["# %s (questions only)" % q.get("title", "Quiz"), ""]
    if q.get("time_limit_minutes"):
        out += ["Time limit: %s minutes" % q["time_limit_minutes"], ""]
    out += ["Answer every question. For choice questions give the letter(s). For each answer add a confidence: sure, unsure or guess.", ""]
    for n, it in enumerate(q.get("items", []), 1):
        out.append("**%d. [%s] %s**" % (n, it.get("id", "?"), it.get("prompt", "")))
        t = it.get("type")
        if t in ("mcq", "multi"):
            if t == "multi":
                out.append("(choose all that apply)")
            for i, o in enumerate(it.get("options", [])):
                out.append("   %s) %s" % (chr(65 + i), o))
        elif t == "tf":
            out.append("   True or False?")
        elif t == "numeric":
            tol = it.get("tolerance", 0)
            unit = (" in %s" % it["unit"]) if it.get("unit") else ""
            out.append("   (give a number%s; %s)" % (unit, ("answers within +/-%s count" % tol) if tol else "give it exactly, as a plain number"))
        out.append("")
    text = "\n".join(out)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
        print("wrote %s (%d questions, no answers)" % (a.out, len(q.get("items", []))))
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
