#!/usr/bin/env python3
"""Lint a lesson.md. Standard library only.

  lesson_lint.py lesson.md [--quiz quiz.json] [--level 10] [--max-words 1800]

FAIL: no title, no objectives (O1, O2 ...), no worked example, no recap, leftover [TODO-SOURCE] or
placeholders, an objective the quiz never tests, reading level more than 6 grades ABOVE --level.
A low reading grade is never a failure (code-heavy or short-sentence lessons score low); it only warns when
it is more than 6 grades below the target, in case the lesson is too simple.
WARN: no common-mistakes or practice section, long sentences or paragraphs, too many words,
quiz objectives the lesson does not state. It checks form, not truth: the teacher's read checks facts.
"""
import argparse
import json
import re
import sys


def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def prose_only(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"^(\s*(?:[-*+]|\d+[.)])\s+.*?)(?<![.!?:])\s*$", r"\1.", text, flags=re.M)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"\$\$.*?\$\$", " ", text, flags=re.S)
    text = re.sub(r"\$[^$\n]+\$", " ", text)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*#+\s.*$", " ", text, flags=re.M)
    text = re.sub(r"^\s*\|.*\|\s*$", " ", text, flags=re.M)
    text = re.sub(r"[*_>#-]", " ", text)
    return text


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file")
    ap.add_argument("--quiz")
    ap.add_argument("--level", type=float, help="the MAXIMUM reading grade you want (from the Brief); only text that is too hard is flagged")
    ap.add_argument("--max-words", type=int, default=1800)
    a = ap.parse_args()
    try:
        text = open(a.file, encoding="utf-8").read()
    except OSError as exc:
        print("FAIL cannot read %s: %s" % (a.file, exc))
        return 1
    fails, warns = [], []
    if not re.search(r"^#\s+\S", text, re.M):
        fails.append("no title (a line starting with '# ')")
    heads = [h.lower() for h in re.findall(r"^#{2,3}\s+(.+)$", text, re.M)]

    def has(*keys):
        return any(any(k in h for k in keys) for h in heads)

    objs = re.findall(r"\bO(\d+)\s*[:.)-]", text)
    ostated = sorted(set("O" + n for n in objs), key=lambda s: int(s[1:]))
    if not has("objective", "learning goal", "you will be able"):
        fails.append("no Objectives section")
    if not ostated:
        fails.append("no objectives written as O1:, O2: ...")
    if not has("worked example", "example"):
        fails.append("no worked example section")
    if not has("recap", "summary", "key takeaways", "takeaway"):
        fails.append("no recap or summary section")
    if not has("common mistake", "misconception", "pitfall", "watch out"):
        warns.append("no common-mistakes section; name the typical wrong turns")
    if not has("try it", "practice", "check yourself", "your turn", "exercise"):
        warns.append("no practice section; passive text teaches less")
    for m in re.finditer(r"\[TODO-SOURCE[^\]]*\]", text):
        fails.append("unverified fact marker left in: " + m.group(0)[:70])
    for pat, name in ((r"\bTBD\b", "TBD"), (r"lorem ipsum", "lorem ipsum"), (r"\[citation needed\]", "[citation needed]"), (r"\bXXX\b", "XXX"), (r"\bTODO\b(?!-SOURCE)", "TODO")):
        if re.search(pat, text, re.I if name == "lorem ipsum" else 0):
            fails.append("placeholder text: " + name)
    if re.search(r"\{\{(?!c\d+::)", text):
        fails.append("unresolved {{template}} placeholder")
    prose = prose_only(text)
    words = re.findall(r"[A-Za-z']+", prose)
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", prose) if len(re.findall(r"[A-Za-z']+", s)) >= 3]
    nwords = len(words)
    grade = None
    if nwords >= 60 and sentences:
        syl = sum(syllables(w) for w in words)
        grade = 0.39 * (nwords / float(len(sentences))) + 11.8 * (syl / float(nwords)) - 15.59
        print("reading level: grade %.1f (%d words, %d sentences)" % (grade, nwords, len(sentences)))
        if a.level is not None:
            d = grade - a.level
            if d > 6:
                fails.append("reading level %.1f is far above the maximum %.1f; shorten sentences and define terms" % (grade, a.level))
            elif d > 3:
                warns.append("reading level %.1f is above the target %.1f" % (grade, a.level))
            elif d < -6:
                warns.append("reading level %.1f is far below %.1f; fine for beginners, but check it is not too simple" % (grade, a.level))
    if nwords > a.max_words:
        warns.append("%d words; the limit is %d. Split into sessions or cut" % (nwords, a.max_words))
    long_s = [s for s in sentences if len(s.split()) > 40]
    if long_s:
        warns.append("%d sentence(s) over 40 words, e.g. '%s...'" % (len(long_s), long_s[0][:60].strip()))
    for p in re.split(r"\n\s*\n", re.sub(r"```.*?```", "", text, flags=re.S)):
        if not p.lstrip().startswith(("#", "|", "-", "*", "1", ">")) and len(p.split()) > 150:
            warns.append("a paragraph over 150 words: '%s...'" % p.strip()[:50])
    if a.quiz:
        try:
            q = json.load(open(a.quiz, encoding="utf-8"))
            qo = set(o.get("id") for o in q.get("objectives", []))
            used = set(i.get("objective") for i in q.get("items", []))
            for o in ostated:
                if o not in used:
                    fails.append("objective %s is not tested by any quiz item" % o)
            for o in sorted(qo - set(ostated)):
                warns.append("quiz objective %s is not stated in the lesson" % o)
        except (OSError, ValueError) as exc:
            fails.append("cannot read quiz: %s" % exc)
    for m in fails:
        print("FAIL " + m)
    for m in warns:
        print("WARN " + m)
    print("lesson_lint: %d FAIL, %d WARN" % (len(fails), len(warns)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
