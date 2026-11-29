# Recipes: step sequences per mode

Start from the matching recipe after Phase 2, then adjust. Every recipe still ends with the three check rounds on the material (Phase 6), the learner examination (Phase 7) and the report. Skill names are in `catalog.md`; script names are in `scripts/`.

Contents: LEARN · EXPLAIN · UNDERSTAND · PRACTICE · QUIZ · EXAM · REVIEW · HOMEWORK · COURSE · LANGUAGE · CODE · TEACH · Combining modes

## LEARN (a topic from zero or from their level)

1. Phase 1 Brief and Ledger. Find the goal and deadline; read any material they have.
2. Diagnostic (2 to 5 questions) to place them; patch a missing prerequisite first.
3. Concept map (`map.md`): 4 to 12 concepts, prerequisites, objectives. Show titles; ask which depth if Full.
4. For each concept run the Phase 4 cycle: prime, explain, worked example, faded practice, retrieval check, repair, teach-back.
5. After every 2 or 3 concepts: a mixed checkpoint quiz (interleaving). Re-teach gaps differently.
6. Build `lesson.md`, `quiz.json`, `cards.json`, `study.html`.
7. Mastery quiz (Round C), repair loop, review schedule (`srs.py schedule`).
8. Spine options: `agent-tutor` for a persistent vault, `TakeOff-Team-tutor` for a researched mini-course, `socratic-tutor` for a skill map and final assessment, `duthaho-learn` for a pass rubric per unit.

## EXPLAIN (one concept, "I don't get it")

1. Ask one question to locate the confusion ("Which part stops making sense?"), or have them say what they think it means. A wrong model is more useful than a blank.
2. Explain from their nearest correct idea. Plain sentence, one analogy (bounded), one tiny example. Add a picture or table if the idea is structural (`explain-visually`, `mindmap`).
3. If still stuck, change the angle, not the volume: a different analogy, a smaller step, a concrete numeric case, or `feynman-walkthrough`.
4. Teach-back: "Say it back in your own words" or a one-line transfer problem.
5. Light job: Round 3 is you answering the check question cold; report in 5 to 8 lines. Offer to turn it into flashcards or a short quiz.

## UNDERSTAND (supplied material: paper, chapter, slides, lecture, codebase)

1. Read it fully first; for a PDF use the PDF skill, for a video use a transcript.
2. Output a reading map: the one-sentence point, the structure, key terms, what to read closely and what to skim (`paper-reader`, `lecture-to-study-guide`, `learn-from-materials`, `deep-reading`).
3. Check understanding in layers: what does it say (recall), why (explain), what if (transfer), is it right (critique: `paper-critique`).
4. For a codebase: `understand-anything:understand` to map it, `codebase-study-guide` to teach it in order, then questions on how a request flows through it.
5. Ground every claim in the source with a pointer (page, section or file). Do not add facts the material does not support without marking them as outside knowledge.
6. Compare several sources with `literature-map`. A paper to be written goes to `/everythingpaper`.

## PRACTICE (exercises and problems)

1. Pick the skill and level; generate problems from easy to hard, with at least one transfer item. Interleave once the basics are in.
2. One problem at a time. Wait for the attempt. On a stall use the hint ladder; on an error name the misconception and try a fresh similar problem.
3. Track attempts, hints used and time in `progress.json`. A solved-with-three-hints problem is `Shaky`, not solved.
4. Math problems with proofs or heavy computation: solve and verify privately with `/everythingmath` and teach with the result.
5. Finish with a short no-help set to see what stuck.

## QUIZ (test me)

1. Decide the purpose: diagnostic, checkpoint, mastery or exam practice. It sets length and difficulty.
2. Build `quiz.json` (schema in `checks.md`) from objectives, not from a random page. Verify every key by solving.
3. Run it with no hints; optional confidence ratings. Grade with `grade_quiz.py`.
4. Show results by objective with labels and the explanation for each miss. Offer a re-teach and a retest on the weak objectives.
5. Skills: `quiz-creator`, `exam-prep-mcq`, `kirilxd-tutor-quiz`, `socratic-quiz`, `quiz-me`, `retrieval-practice-generator`.

## EXAM (prepare for a real exam)

1. **Get the facts:** board, paper structure, marking scheme, weights, date, allowed materials (live source, date noted). Read the syllabus and any past papers (`syllabus-reader`, `sppu-pyq-index`).
2. **Map and rank:** topics by weight and by the learner's gaps (diagnostic against the syllabus). Plan backward from the exam date (`srs.py schedule --exam-date`, `universal-study-planner`, `btgaskin-study-plan`).
3. **Teach the gaps** (LEARN cycle), highest-weight gaps first. Short daily sessions, retrieval first.
4. **Drill:** past-paper style questions by topic, then mixed sets; timed in the last third (`universal-exam-paper-generator`, `k2f-exam-paper`, `exam-prep-mcq`).
5. **Mock exam** under real conditions (`exam.json`, timer mode in `study.html`). Mark it with the real scheme (`universal-essay-grader` for essays). Analyze errors by cause (knowledge, method, careless, timing).
6. **Cram kit** for the last days: formula sheet, cheat sheet if allowed, one-page summaries, a last-minute plan (`universal-last-minute-crammer`, `universal-formula-sheet-generator`). Sleep and a rest day count.
7. Honest report: predicted weak topics and what to do in the remaining time. No grade predictions presented as fact.
8. Spine options: `universal-exam-cram-coach` (problem-by-problem, from the learner's own course files), `PHY041-exam-prep` (past-paper frequency analysis).
9. `cie-econ-essay` and `cie-econ-ppt` run only when the learner types the `cie:` prefix.

## REVIEW (spaced review and retention)

1. Load `progress.json` and run `srs.py due` for today's items.
2. Retrieval first: ask the questions, no notes. Grade with `srs.py grade` or `grade_quiz.py`.
3. Items that fail come back sooner; items that pass move out. A passed delayed retest on a later day upgrades `Strong` to `Mastered`.
4. Close with a new transfer question mixing two earlier topics. Report what has decayed.
5. Skills: `agent-tutor-review`, `kirilxd-tutor-review`, `fluent-review`, `recall`, `memento-flashcards`, `anki-flashcards`.

## HOMEWORK (graded or submitted work) = teach mode

1. One line: "This looks graded; I'll help you learn it and check your own attempt, not hand you the answer. If your instructor allows full help, tell me." Respect the answer.
2. Restate the task in plain words and name the concepts it needs.
3. Teach those concepts with your own parallel examples (never the actual numbers or text).
4. Ask for their attempt. Review it with hints from the ladder up to a worked step on a similar problem.
5. Check the finished attempt for errors and reasoning gaps without rewriting it. Essays: structure and evidence feedback, not prose (`assignment-scaffold`).
6. Label the run `TEACH` in the report and say what was withheld. Skip the solution-based checks (there is no submittable solution); still run Round 1 and 2 on the teaching material.

**Where the line is for a graded task:**
- Allowed: explaining the concepts; background facts (names, dates, definitions) a learner needs to understand the topic; parallel worked examples on a different topic; blank scaffolds (claim, evidence, explain, link) with no content filled in; feedback on the learner's own draft (accuracy, structure, reasoning gaps) without rewriting it.
- Withheld: a thesis or topic sentences for their prompt, any paragraph prose, an argument or ranking that is the conclusion of their task, a map that pairs specific evidence with their specific claims, a finished solution.
- Quiz items test understanding of the concepts ("what is an alliance, and what did it commit a country to?"), never the task's own conclusion ("which cause was most important?").
- A helper that writes text (for example `assignment-scaffold` asking for a locked thesis) is used for its structure only; the thesis stays the learner's.
- The Ledger line for the task itself is `WITHHELD`, with the reason; the report says so.

## COURSE (a full curriculum or study plan)

1. Audience, level, outcomes, time, constraints (`curriculum-designer`, `course-material-creator`, `alterlab-teaching-design`, `backwards-design-unit-planner`).
2. Backward design: start from the final assessment and the evidence of learning, then the lessons that lead there.
3. Scope and sequence by prerequisites with pacing; each unit has objectives, a lesson, practice, a quiz and a review point.
4. Build the kit for the first unit fully (lesson, quiz, cards, page) and the outline for the rest; offer to continue unit by unit.
5. Rubrics for projects and essays (`rubric-creator`, `criterion-referenced-rubric-generator`).
6. Verify facts and answer keys for everything you ship. Slides go to `/everythingslideshow`, videos to `/everythingvideo`.

## LANGUAGE

1. Placement test (`langtutor-assessor`, `dinqe-language-tutor`) at a CEFR level or the exam's own scale.
2. Each session: one high-yield structure, new vocabulary with examples, a dialogue or writing task, corrections limited to what matters at their level, a log of errors by root cause.
3. Spaced vocabulary (`fluent-vocab`, `langtutor-vocab`, `srs.py`), listening and speaking with `text-to-speech` and `speech-to-text` if available.
4. Exam languages: IELTS (`ielts`, `ielts-writing`, `ielts-speaking`, `ielts-reading`), TOEFL (`toefl`), German exams (`deutsch-loop`), Japanese (`japanese-tutor`).
5. Check pronunciations, idioms and grammar facts against a reliable source; do not invent usage.

## CODE (programming, algorithms, tools, codebases)

1. Find what they can run today; teach with small runnable examples; have them predict output before running.
2. Problem solving in stages: understand, spot the pattern, plan, then code last (`dsa-tutor`, `algo-sensei`, `leetcode-teacher`). Hints before solutions.
3. Shell, containers, Claude Code: `bash-instructor`, `dockerk8s-*`, `claude-code-tutor` (hands-on with verification).
4. Always run code samples you show. Report what ran.
5. An unfamiliar codebase: `understand-anything:*`, `codebase-study-guide`, `learn-codebase`, `codebase-to-course`.

## TEACH (the user teaches others)

1. Audience, curriculum standard, time, needs (differentiation, EAL, SEND, UDL).
2. Lesson plan with objectives, timed stages, checks for understanding and differentiated tasks (`k12-lesson-plan-creation`, `lesson-plan`, `three-part-lesson-designer`, `udl-lesson-auditor`).
3. Assessment, rubric and marking guide (`rubric-creator`, `quiz-and-assessment-design`, `assessment-validity-checker`). Slides via `/everythingslideshow`.
4. Check alignment: every objective is taught and assessed; every question tests an objective.
5. The Education Agent Skills in catalog group 9 cover specific classroom needs; load the one that fits.

## Combining modes

Chain modes by what the learner needs next. A typical full exam journey is EXAM then LEARN (gaps) then PRACTICE then QUIZ then EXAM mock then REVIEW. Keep one Brief and one Ledger for the whole job and update them as the goal moves.
