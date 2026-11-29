#!/usr/bin/env python3
"""Grade a learner's answers against quiz.json and assign evidence-based mastery labels. Standard library only.

  grade_quiz.py quiz.json answers.json [--judgments j.json] [--hints h.json]
                [--progress progress.json] [--date YYYY-MM-DD] [--json out.json] [--dry-run]

answers.json   {"Q1": 1, "Q2": "oxygen", "Q3": [0, 2], "Q4": true, "Q5": 3.14, "Q6": "free text"}
judgments.json {"Q6": 0.75, "Q2": true}  your own grading for explain items, or for short answers that did not
               match exactly (true / false, or a score from 0 to 1). Unjudged open items are reported as UNGRADED
               and are not counted as wrong; the objective is then marked incomplete.
hints.json     {"Q3": 2} number of hints used. A correct answer that needed hints earns half credit.

--dry-run     test the pipeline with an answers file you made up. Prints a banner, refuses --progress, and
              saves nothing, so invented answers can never be mistaken for the learner's results.

Labels per objective: Gap (<50%), Shaky (50-79), Solid (80-89), Strong (90+). Mastered needs a passing
(90+) result on an EARLIER day in the progress file and another one today. --progress stores the session.
"""
import argparse
import datetime
import json
import re
import sys


def normtext(s):
    s = re.sub(r"[^\w\s.-]", " ", str(s).lower())
    s = re.sub(r"\b(a|an|the)\b", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def label(pct):
    if pct < 50:
        return "Gap"
    if pct < 80:
        return "Shaky"
    if pct < 90:
        return "Solid"
    return "Strong"


def grade_item(it, ans, judg):
    """Return credit 0..1, or None if it needs a judgment."""
    t = it["type"]
    iid = it["id"]
    if iid in judg:
        j = judg[iid]
        return 1.0 if j is True else 0.0 if j is False else max(0.0, min(1.0, float(j)))
    if ans is None:
        return 0.0
    if t == "mcq":
        return 1.0 if ans == it["answer"] else 0.0
    if t == "multi":
        return 1.0 if isinstance(ans, list) and sorted(ans) == sorted(it["answer"]) else 0.0
    if t == "tf":
        return 1.0 if ans is it["answer"] or ans == it["answer"] else 0.0
    if t == "numeric":
        try:
            tol = float(it.get("tolerance", 0))
            return 1.0 if abs(float(ans) - float(it["answer"])) <= tol + 1e-12 else 0.0
        except (TypeError, ValueError):
            return 0.0
    if t == "short":
        pool = [it.get("answer")] + list(it.get("accept") or [])
        if normtext(ans) in [normtext(p) for p in pool if p is not None]:
            return 1.0
        return None
    return None


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("quiz")
    ap.add_argument("answers")
    ap.add_argument("--judgments")
    ap.add_argument("--hints")
    ap.add_argument("--progress")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    ap.add_argument("--json")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    if a.dry_run and a.progress:
        print("error: --dry-run never saves; drop --progress")
        return 2
    if a.dry_run:
        print("*** DRY RUN: invented answers, NOT learner results. Nothing is saved. ***\n")
    try:
        quiz = json.load(open(a.quiz, encoding="utf-8"))
        answers = json.load(open(a.answers, encoding="utf-8"))
        judg = json.load(open(a.judgments, encoding="utf-8")) if a.judgments else {}
        hints = json.load(open(a.hints, encoding="utf-8")) if a.hints else {}
        datetime.date.fromisoformat(a.date)
    except (OSError, ValueError) as exc:
        print("error: %s" % exc)
        return 2
    objs = {o["id"]: {"text": o["text"], "earned": 0.0, "possible": 0.0, "ungraded": 0} for o in quiz["objectives"]}
    ungraded, rows = [], []
    for it in quiz["items"]:
        credit = grade_item(it, answers.get(it["id"]), judg)
        o = objs[it["objective"]]
        if credit is None:
            o["ungraded"] += 1
            ungraded.append(it["id"])
            rows.append((it["id"], it["objective"], "UNGRADED"))
            continue
        used = int(hints.get(it["id"], 0) or 0)
        if used > 0:
            credit *= 0.5
        o["earned"] += credit
        o["possible"] += 1
        rows.append((it["id"], it["objective"], "%.2f%s" % (credit, " (hints)" if used else "")))
    prior = {}
    prog = {"sessions": [], "mastery": {}}
    if a.progress:
        try:
            prog = json.load(open(a.progress, encoding="utf-8"))
        except (OSError, ValueError):
            pass
        prog.setdefault("sessions", [])
        prog.setdefault("mastery", {})
        for s in prog["sessions"]:
            if s.get("date", "9999") < a.date:
                for oid, r in s.get("objectives", {}).items():
                    if r.get("pct", 0) >= 90:
                        prior[oid] = s["date"]
    out, total_e, total_p = {}, 0.0, 0.0
    print("%-6s %-5s %s" % ("item", "obj", "credit"))
    for r in rows:
        print("%-6s %-5s %s" % r)
    print()
    for oid, o in objs.items():
        if o["possible"] == 0:
            lab, pct = "Not assessed", None
        else:
            pct = round(100.0 * o["earned"] / o["possible"], 1)
            lab = label(pct)
            if lab == "Strong" and oid in prior:
                lab = "Mastered"
            total_e += o["earned"]
            total_p += o["possible"]
        note = " (incomplete: %d ungraded)" % o["ungraded"] if o["ungraded"] else ""
        out[oid] = {"earned": o["earned"], "possible": o["possible"], "pct": pct, "label": lab, "ungraded": o["ungraded"]}
        print("%-5s %-14s %s%s  %s" % (oid, lab, ("%.0f%%" % pct) if pct is not None else "n/a", note, o["text"][:60]))
    overall = round(100.0 * total_e / total_p, 1) if total_p else None
    print("\noverall: %s%%  (%d item(s) UNGRADED: %s)" % (overall, len(ungraded), ", ".join(ungraded) or "none"))
    weak = [oid for oid, r in out.items() if r["label"] in ("Gap", "Shaky")]
    if weak:
        print("re-teach and retest: " + ", ".join(weak))
    if any(r["label"] == "Strong" for r in out.values()):
        print("Strong objectives become Mastered only if they pass again on a later day.")
    if a.dry_run:
        print("\n*** DRY RUN: these are not learner results. ***")
    if a.progress:
        prog["sessions"].append({"date": a.date, "quiz": quiz.get("title", ""), "objectives": out, "overall": overall})
        for oid, r in out.items():
            if r["label"] != "Not assessed":
                prog["mastery"][oid] = r["label"]
        with open(a.progress, "w", encoding="utf-8") as fh:
            json.dump(prog, fh, indent=1)
        print("saved session to " + a.progress)
    if a.json:
        json.dump({"overall": overall, "objectives": out, "ungraded": ungraded}, open(a.json, "w"), indent=1)
    return 0


if __name__ == "__main__":
    sys.exit(main())
