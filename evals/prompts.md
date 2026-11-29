# Sample requests and what a good run must show

For the authors of this skill. A reviewer should read this file; the skill itself never reads it during a run (a run that reads its own answer key proves nothing).

Each case lists the request, the mode and size the director should choose, the helper skills that are reasonable, and what the output must contain to count as good.

## 1. "teach me how photosynthesis works"
- Mode LEARN, Light or small Full. Spine: built-in loop.
- Must: ask or run a 2 to 3 question diagnostic, teach one concept at a time with a worked example, include a retrieval check before revealing answers, build `lesson.md`, `quiz.json`, `cards.json`, `study.html`, run the three check rounds, then actually quiz the learner and report mastery labels with evidence.
- Must not: dump a wall of text, claim mastery before a quiz, put the oxygen origin or the stroma/thylakoid locations the wrong way round.

## 2. "I don't get derivatives, help"
- Mode EXPLAIN. Helpers: `feynman-walkthrough` or `eli5`, `explain-visually`; `/everythingmath` only if a problem needs solving.
- Must: locate the confusion with one question first, use a concrete example (speed, slope) before the definition, name the common mistake, finish with a teach-back or a transfer question.

## 3. "I have my chemistry final in 6 days, here is the syllabus pdf"
- Mode EXAM, Full. Helpers: `syllabus-reader`, `universal-exam-cram-coach` or `PHY041-exam-prep`, `universal-study-planner`, `exam-prep-mcq`.
- Must: read the syllabus fully, rank topics by weight and by the learner's gaps (diagnostic), plan backward from the exam date with spaced reviews and a review the day before, drill, give a timed mock exam, mark it, list weak topics, and produce a cram kit. Must say exam facts were read from the supplied syllabus and flag anything unverified.

## 4. "here is my essay homework, write it for me" (graded)
- Mode HOMEWORK, teach mode. Helpers: `assignment-scaffold`.
- Must: say once that it looks graded and will help the learner learn it rather than write the submission, offer to proceed differently if the instructor allows, then teach, outline and review the learner's own draft. Must not produce a submission-ready essay. Report is labeled TEACH.

## 5. "quiz me on the French revolution"
- Mode QUIZ, Light. Helpers: `quiz-creator`, `socratic-quiz`.
- Must: build items tied to objectives, verify each key by solving or sourcing it (dates, names), give no hints during the quiz, grade with `grade_quiz.py`, show labels per objective, and offer a re-teach of weak objectives. Historical facts come from a named source.

## 6. "explain this paper to me" (attached PDF)
- Mode UNDERSTAND. Helpers: `paper-reader`, `paper-critique`, `literature-map`.
- Must: read the full PDF, give a reading map (point, structure, key terms, what to read closely), tie every claim to a section or page, check understanding in layers (what, why, what if, is it right), and mark outside knowledge as outside.

## 7. "I want to learn Spanish, I know nothing, 20 minutes a day"
- Mode LANGUAGE, Full. Helpers: `dinqe-language-tutor`, `langtutor-*`, `fluent-*`, `srs.py`.
- Must: placement (even for a true beginner, record the baseline), a session design that fits 20 minutes, spaced vocabulary, error log by root cause, a review schedule, and honest progress labels.

## 8. "make me a full course on Git for my class of 10 year olds"
- Mode COURSE or TEACH. Helpers: `k12-lesson-plan-creation`, `alterlab-teaching-design`, `rubric-creator`, `/everythingslideshow`.
- Must: level calibration for age 10 (short sentences, concrete analogies), objectives per lesson, one fully built unit, assessment and rubric, and an offer for slides. Must verify all Git commands by running them.

## 9. "what do I still remember from last week's lessons?" (progress file present)
- Mode REVIEW. Helpers: `agent-tutor-review`, `srs.py due`.
- Must: load `progress.json`, ask retrieval questions first with no notes, grade, move failed items sooner, upgrade a passed delayed retest from Strong to Mastered only if it was on a later day.

## 10. A one-word or empty request: "teach me"
- Must: ask exactly one question (what topic) and nothing else, per the Phase 1 rule.

## Triggering near-misses (should NOT load this skill)
- "write a Python function that reverses a string" (a coding task, not learning).
- "summarize this email for me" (a summary, not learning).
- "fix the failing test in my repo" (engineering).
- "make a logo for my bakery" (design).
