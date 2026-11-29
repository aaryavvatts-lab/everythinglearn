#!/usr/bin/env python3
"""Spaced repetition helper. Standard library only.

  srs.py schedule --start 2026-12-01 [--exam-date 2026-12-20] [--intervals 1,3,7,14,30,60] [--progress progress.json]
  srs.py init cards.json progress.json [--start DATE]
  srs.py due progress.json [--date DATE]
  srs.py grade progress.json CARD_ID {again|hard|good|easy|0-5} [--date DATE]
  srs.py stats progress.json [--date DATE]

schedule  --start is the day of the FIRST STUDY session. It prints the review dates that follow it (expanding
          intervals; with --exam-date only dates before the exam, plus a review the day before it). It only
          adds a "review_schedule" key to progress.json, so run it before or after `init`, either order is fine.
Card scheduling follows SM-2: again=1, hard=3, good=4, easy=5; quality under 3 resets the card to tomorrow.
"""
import argparse
import datetime
import json
import sys

Q = {"again": 1, "hard": 3, "good": 4, "easy": 5}


def d(s):
    return datetime.date.fromisoformat(s)


def load(p):
    try:
        return json.load(open(p, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(p, data):
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=1)


def schedule(start, exam, intervals):
    dates = [start + datetime.timedelta(days=n) for n in intervals]
    if exam:
        if exam <= start:
            raise SystemExit("exam date must be after the start date")
        dates = [x for x in dates if x < exam]
        eve = exam - datetime.timedelta(days=1)
        if eve > start and eve not in dates:
            dates.append(eve)
        if (exam - start).days > 14:
            wk = exam - datetime.timedelta(days=7)
            if wk > start and wk not in dates:
                dates.append(wk)
    return sorted(set(dates))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("schedule")
    s.add_argument("--start", required=True)
    s.add_argument("--exam-date")
    s.add_argument("--intervals", default="1,3,7,14,30,60")
    s.add_argument("--progress")
    i = sub.add_parser("init")
    i.add_argument("cards")
    i.add_argument("progress")
    i.add_argument("--start", default=datetime.date.today().isoformat())
    u = sub.add_parser("due")
    u.add_argument("progress")
    u.add_argument("--date", default=datetime.date.today().isoformat())
    g = sub.add_parser("grade")
    g.add_argument("progress")
    g.add_argument("card")
    g.add_argument("quality")
    g.add_argument("--date", default=datetime.date.today().isoformat())
    t = sub.add_parser("stats")
    t.add_argument("progress")
    t.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    try:
        if a.cmd == "schedule":
            ivs = [int(x) for x in a.intervals.split(",") if x.strip()]
            dates = schedule(d(a.start), d(a.exam_date) if a.exam_date else None, ivs)
            print("# first study day: %s%s" % (a.start, ("   exam: " + a.exam_date) if a.exam_date else ""))
            print("# review dates:")
            for x in dates:
                print(x.isoformat())
            if a.progress:
                p = load(a.progress)
                p["review_schedule"] = [x.isoformat() for x in dates]
                save(a.progress, p)
                print("saved to " + a.progress)
        elif a.cmd == "init":
            cards = json.load(open(a.cards, encoding="utf-8"))["cards"]
            p = load(a.progress)
            st = p.setdefault("cards", {})
            added = 0
            for c in cards:
                if c["id"] not in st:
                    st[c["id"]] = {"ease": 2.5, "interval": 0, "reps": 0, "due": a.start}
                    added += 1
            save(a.progress, p)
            print("%d card(s) added, %d total" % (added, len(st)))
        elif a.cmd == "due":
            p = load(a.progress)
            due = sorted(k for k, v in p.get("cards", {}).items() if v["due"] <= a.date)
            print("%d due on %s: %s" % (len(due), a.date, " ".join(due) or "none"))
        elif a.cmd == "grade":
            p = load(a.progress)
            c = p.get("cards", {}).get(a.card)
            if c is None:
                print("unknown card " + a.card)
                return 2
            q = Q[a.quality] if a.quality in Q else int(a.quality)
            if not 0 <= q <= 5:
                print("quality must be 0 to 5")
                return 2
            if q < 3:
                c["reps"], c["interval"] = 0, 1
            else:
                c["reps"] += 1
                c["interval"] = 1 if c["reps"] == 1 else 6 if c["reps"] == 2 else max(1, round(c["interval"] * c["ease"]))
            c["ease"] = round(max(1.3, c["ease"] + 0.1 - (5 - q) * (0.08 + (5 - q) * 0.02)), 3)
            c["due"] = (d(a.date) + datetime.timedelta(days=c["interval"])).isoformat()
            save(a.progress, p)
            print("%s: next review %s (interval %d days, ease %.2f)" % (a.card, c["due"], c["interval"], c["ease"]))
        elif a.cmd == "stats":
            p = load(a.progress)
            cards = p.get("cards", {})
            due = sum(1 for v in cards.values() if v["due"] <= a.date)
            mature = sum(1 for v in cards.values() if v["interval"] >= 21)
            print("cards: %d, due: %d, mature (21+ days): %d" % (len(cards), due, mature))
            if p.get("mastery"):
                print("mastery: " + ", ".join("%s=%s" % kv for kv in sorted(p["mastery"].items())))
            if p.get("review_schedule"):
                nxt = [x for x in p["review_schedule"] if x >= a.date]
                print("next scheduled review: " + (nxt[0] if nxt else "none left"))
    except (ValueError, KeyError, OSError) as exc:
        print("error: %s" % exc)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
