#!/usr/bin/env bash
# Regression tests: seed known-bad inputs and require each checker to catch them, and known-good
# inputs and require each to pass. Run: bash tests/run_tests.sh
here="$(cd "$(dirname "$0")/.." && pwd)"
S="$here/scripts"; EX="$here/examples/photosynthesis"
T="$(mktemp -d)"; trap 'rm -rf "$T"' EXIT
pass=0; fail=0
ok()   { pass=$((pass+1)); printf '  ok   %s\n' "$1"; }
bad()  { fail=$((fail+1)); printf '  FAIL %s\n' "$1"; }
expect() { # expect <exit code> <name> <cmd...>
  want="$1"; name="$2"; shift 2
  out="$("$@" 2>&1)"; got=$?
  if [ "$got" = "$want" ]; then ok "$name"; else bad "$name (exit $got, wanted $want)"; echo "$out" | head -5 | sed 's/^/       /'; fi
}
py() { python3 -I "$@"; }

echo "good inputs pass"
expect 0 "lesson_lint on sample"       py "$S/lesson_lint.py" "$EX/lesson.md" --quiz "$EX/quiz.json" --level 9
expect 0 "quiz_check on sample"        py "$S/quiz_check.py" "$EX/quiz.json"
expect 0 "quiz_check on exam sample"   py "$S/quiz_check.py" "$EX/exam.json"
expect 0 "cards_check on sample"       py "$S/cards_check.py" "$EX/cards.json" --anki "$T/c.tsv"
expect 0 "study page builds and checks" py "$S/build_study_page.py" "$EX" --check
expect 0 "study page writes a file"    py "$S/build_study_page.py" "$EX" --out "$T/s.html"
[ "$(head -1 "$T/c.tsv")" = "#separator:tab" ] && ok "anki export header" || bad "anki export header"
expect 0 "check_skills runs"           bash "$S/check_skills.sh" --missing --tools

echo "seeded quiz failures are caught"
mk() { python3 - "$1" "$2" <<'PY'
import json,sys,copy
q=json.load(open(sys.argv[1])); kind=sys.argv[2]
it=q["items"]
if kind=="oob": it[0]["answer"]=9
elif kind=="noexp": del it[0]["explanation"]
elif kind=="dup": it[1]["id"]=it[0]["id"]
elif kind=="untested": q["objectives"].append({"id":"O9","text":"never tested"})
elif kind=="badobj": it[0]["objective"]="O77"
elif kind=="tf": it[5]["answer"]="no"
elif kind=="rubric": it[6]["rubric"]=["one"]
elif kind=="opts": it[0]["options"]=["a","a","b","c"]
json.dump(q,open(sys.argv[1]+"."+kind,"w"))
PY
}
for k in oob noexp dup untested badobj tf rubric opts; do cp "$EX/quiz.json" "$T/q.json"; mk "$T/q.json" $k; expect 1 "quiz $k" py "$S/quiz_check.py" "$T/q.json.$k"; done
echo '{"title":"x"' > "$T/broken.json"; expect 1 "quiz invalid JSON" py "$S/quiz_check.py" "$T/broken.json"

echo "seeded lesson failures are caught"
printf '# T\n\nSome text without structure.\n' > "$T/l1.md";            expect 1 "lesson no objectives/example/recap" py "$S/lesson_lint.py" "$T/l1.md"
sed 's/Check: the answer/Check [TODO-SOURCE: verify]: the answer/' "$EX/lesson.md" > "$T/l2.md"; expect 1 "lesson with TODO-SOURCE" py "$S/lesson_lint.py" "$T/l2.md"
sed 's/- O4: .*$/- O4: Something the quiz never tests./; ' "$EX/lesson.md" | sed 's/O4/O5/' > "$T/l3.md"; expect 1 "objective not tested by quiz" py "$S/lesson_lint.py" "$T/l3.md" --quiz "$EX/quiz.json"
expect 1 "reading level far from target" py "$S/lesson_lint.py" "$EX/lesson.md" --level 1
printf '%s\n' '# T' '## Objectives' '- O1: x' '## Worked example' 'TBD' '## Recap' '- r' > "$T/l4.md"; expect 1 "placeholder TBD" py "$S/lesson_lint.py" "$T/l4.md"

echo "seeded card failures are caught"
python3 - "$EX/cards.json" "$T" <<'PY'
import json,sys
c=json.load(open(sys.argv[1])); T=sys.argv[2]
d=json.loads(json.dumps(c)); d["cards"][1]["front"]=d["cards"][0]["front"]; json.dump(d,open(T+"/cd.json","w"))
d=json.loads(json.dumps(c)); d["cards"][3]["front"]="The Calvin cycle is in the {{c1::stroma."; json.dump(d,open(T+"/cb.json","w"))
d=json.loads(json.dumps(c)); d["cards"][0]["back"]=""; json.dump(d,open(T+"/ce.json","w"))
PY
expect 1 "duplicate card front" py "$S/cards_check.py" "$T/cd.json"
expect 1 "broken cloze"         py "$S/cards_check.py" "$T/cb.json"
expect 1 "empty back"           py "$S/cards_check.py" "$T/ce.json"

echo "grading and mastery"
cp "$EX/answers.sample.json" "$T/a.json"
out="$(py "$S/grade_quiz.py" "$EX/quiz.json" "$T/a.json" --judgments "$EX/judgments.sample.json" --progress "$T/p.json" --date 2026-12-01)"
echo "$out" | grep -q "O1    Strong" && ok "day-1 100% is Strong, not Mastered" || bad "day-1 label"
out="$(py "$S/grade_quiz.py" "$EX/quiz.json" "$T/a.json" --judgments "$EX/judgments.sample.json" --progress "$T/p.json" --date 2026-12-03)"
echo "$out" | grep -q "O1    Mastered" && ok "delayed retest upgrades to Mastered" || bad "mastered upgrade"
echo "$out" | grep -q "O3    Solid" && ok "partial explain credit gives Solid" || bad "explain credit"
echo '{"Q1":0,"Q2":"x","Q3":0,"Q4":0,"Q5":[1],"Q6":true,"Q8":1,"Q9":1}' > "$T/w.json"
out="$(py "$S/grade_quiz.py" "$EX/quiz.json" "$T/w.json")"
echo "$out" | grep -q "re-teach and retest: O1, O2" && ok "all wrong -> Gap objectives flagged" || bad "gap flag"
echo "$out" | grep -q "UNGRADED" && ok "unmatched short answer and unjudged explain are UNGRADED" || bad "ungraded"
echo '{"Q1":1,"Q3":2}' > "$T/h1.json"; echo '{"Q1":1}' > "$T/h2.json"
out="$(py "$S/grade_quiz.py" "$EX/quiz.json" "$T/h1.json" --hints "$T/h2.json")"
echo "$out" | grep -q "Q1     O1    0.50 (hints)" && ok "hints halve credit" || bad "hint credit"
echo '{"Q1":1' > "$T/badans.json"; expect 2 "grade_quiz rejects broken answers file" py "$S/grade_quiz.py" "$EX/quiz.json" "$T/badans.json"

echo "spaced repetition"
out="$(py "$S/srs.py" schedule --start 2026-12-01 --exam-date 2026-12-20)"
echo "$out" | grep -q "2026-12-19" && ok "review the day before the exam" || bad "eve review"
echo "$out" | grep -qv "2026-12-2[1-9]" && ok "no review after the exam" || bad "after exam"
expect 1 "schedule exam before start" py "$S/srs.py" schedule --start 2026-12-10 --exam-date 2026-12-05 || true
py "$S/srs.py" init "$EX/cards.json" "$T/s.json" --start 2026-12-01 >/dev/null
py "$S/srs.py" grade "$T/s.json" C1 good --date 2026-12-01 | grep -q "interval 1" && ok "first good review -> 1 day" || bad "sm2 1"
py "$S/srs.py" grade "$T/s.json" C1 good --date 2026-12-02 | grep -q "interval 6" && ok "second good review -> 6 days" || bad "sm2 6"
py "$S/srs.py" grade "$T/s.json" C1 again --date 2026-12-08 | grep -q "interval 1" && ok "lapse resets to 1 day" || bad "sm2 lapse"

echo "review gate and ledger"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv" >/dev/null
expect 1 "gate fails with unread units" py "$S/issue_register.py" "$T/rv/issues.md" --gate
expect 2 "tick needs a real note"       py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv" --tick all --note "ok"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv" --tick all --note "read every unit and verified facts" >/dev/null
expect 0 "gate passes after full read"  py "$S/issue_register.py" "$T/rv/issues.md" --gate
cp "$T/rv/issues.md" "$T/open.md"; printf '\n## M001 | MAJOR | open\nLocation: P003\n' >> "$T/open.md"
expect 1 "gate fails on open MAJOR"     py "$S/issue_register.py" "$T/open.md" --gate
cp "$EX/lesson.md" "$T/edit.md"; sed -i.bak 's/Almost every food chain/Nearly every food chain/' "$T/edit.md"
py "$S/lesson_review.py" "$T/edit.md" --out "$T/rv" >/dev/null
expect 1 "edited unit is un-ticked"     py "$S/issue_register.py" "$T/rv/issues.md" --gate
printf '| ID | Kind | Requirement | Status | Evidence |\n|--|--|--|--|--|\n| L1 | Asked | a | OPEN | |\n' > "$T/led.md"
expect 1 "ledger OPEN is not done"      py "$S/ledger_check.py" "$T/led.md"
printf '| ID | Kind | Requirement | Status | Evidence |\n|--|--|--|--|--|\n| L1 | Asked | a | PASS | x |\n| L2 | Implied | b | BLOCKED | need data |\n' > "$T/led2.md"
expect 0 "ledger PASS/BLOCKED is done"  py "$S/ledger_check.py" "$T/led2.md"

echo "study page safety"
python3 - "$S/build_study_page.py" "$T" <<'PY'
import runpy,sys,re
m=runpy.run_path(sys.argv[1],run_name="lib")
kit=m["build"](sys.argv[1].rsplit("/scripts",1)[0]+"/examples/photosynthesis")
page=m["render"](kit)
assert not m["check"](page), "clean page must pass"
for bad in ('<script src="http://x/y.js"></script>','<link rel="stylesheet" href="https://x/y.css">',"<script>fetch('https://x')</script>"):
    assert m["check"](page.replace("</body>",bad+"</body>")), "must catch: "+bad
# hostile lesson content is escaped
kit["lesson_html"]=m["md_to_html"]("# T\n\n<script>alert(1)</script> [x](javascript:alert(1)) **b**")
assert "<script>alert" not in kit["lesson_html"], "script tag must be escaped"
assert 'href="javascript' not in kit["lesson_html"], "javascript: links must not become hrefs"
print("ok")
PY
[ $? = 0 ] && ok "page check catches external requests; hostile markdown is escaped" || bad "page safety"

echo "trial-found bugs stay fixed"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv2" >/dev/null
printf '\n## M001 | MAJOR | fixed\nLocation: P003\n\n## M002 | MINOR | accepted\nLocation: P004\nReason: single source\n' >> "$T/rv2/issues.md"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv2" --tick P001-P005 --note "read these five and verified facts" >/dev/null
[ "$(grep -c '^## M00' "$T/rv2/issues.md")" = "2" ] && ok "issue blocks survive a tick run" || bad "issue blocks were deleted"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv3" >/dev/null
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv3" --tick all --note "read everything and checked facts" >/dev/null
sed 's/^## Why it matters$/## Why it matters\nAn inserted paragraph that was not in the original lesson at all.\n/' "$EX/lesson.md" > "$T/ins.md"
py "$S/lesson_review.py" "$T/ins.md" --out "$T/rv3" | grep -q "1 to read" && ok "insert leaves exactly 1 unit to read" || bad "insert un-ticked other units"
expect 0 "a low reading grade is not a failure" py "$S/lesson_lint.py" "$EX/lesson.md" --quiz "$EX/quiz.json" --level 12
out="$(py "$S/grade_quiz.py" "$EX/quiz.json" "$EX/answers.sample.json" --dry-run)"
echo "$out" | grep -q "DRY RUN" && ok "dry-run is labeled" || bad "dry-run banner"
expect 2 "dry-run refuses --progress" py "$S/grade_quiz.py" "$EX/quiz.json" "$EX/answers.sample.json" --dry-run --progress "$T/nope.json"
[ ! -e "$T/nope.json" ] && ok "dry-run wrote nothing" || bad "dry-run wrote a file"
py "$S/quiz_blind.py" "$EX/quiz.json" --out "$T/blind.md" >/dev/null
if grep -qiE 'explanation|rubric|splits? water|stroma\.' "$T/blind.md"; then bad "blind quiz leaks answers"; else ok "blind quiz has no explanations or keys"; fi
grep -q "Which pair are the INPUTS" "$T/blind.md" && ok "blind quiz keeps the questions" || bad "blind quiz missing questions"
printf '| ID | Kind | Requirement | Status | Evidence |\n|--|--|--|--|--|\n| L1 | Asked | write the essay | WITHHELD | integrity rule |\n| L2 | Implied | level fits | N/A | learner absent |\n| L3 | Implied | facts verified | PASS | sources.md |\n' > "$T/led3.md"
expect 0 "ledger WITHHELD and N/A are done" py "$S/ledger_check.py" "$T/led3.md"
py "$S/lesson_review.py" "$EX/lesson.md" --out "$T/rv3" >/dev/null
cp "$T/rv3/issues.md" "$T/acc.md"; printf '\n## M009 | MAJOR | accepted\nReason: single source\n' >> "$T/acc.md"
py "$S/issue_register.py" "$T/acc.md" --gate | grep -q "GATE: PASS" && ok "accepted MAJOR does not block the gate" || bad "accepted status"
printf '# T\n\n## Objectives\n- O1: one\n\n## Worked example\n- the first thing here\n- the second thing here\n- the third thing here\n- the fourth thing here\n- the fifth thing here\n- the sixth thing here\n- the seventh thing here\n- the eighth thing here\n- the ninth thing here\n- the tenth thing here\n- the eleventh thing here\n\n## Recap\n- r\n' > "$T/bul.md"
py "$S/lesson_lint.py" "$T/bul.md" | grep -q "over 40 words" && bad "bullets merged into one long sentence" || ok "bullets are not merged into one sentence"

echo
echo "passed $pass, failed $fail"
[ "$fail" = 0 ]
