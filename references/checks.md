# Checks: ledger, schemas, the teacher's read, independent grading

Contents: Learning Ledger · Concept Map · quiz.json schema · cards.json schema · progress.json · CHECKS.md template · Round 1 checklist · Round 2 protocol and ten-point teacher's test · Issue format and severity · Round 3 blind learner and expert reviewer · Rubric · Mastery labels

## Learning Ledger (`ledger.md`)

Written in Phase 1, before anything is taught. It is the contract. Phase 7 grades the finished kit against it.

```markdown
# Ledger: <topic or job name>
Learner request (verbatim): "<their words>"

| ID | Kind | Requirement | Status | Evidence |
|----|------|-------------|--------|----------|
| L1 | Asked | Understand how photosynthesis works well enough to explain it | OPEN | |
| L2 | Asked | Be quizzed on it before Friday's test | OPEN | |
| L3 | Implied | Every fact verified or flagged | OPEN | |
| L4 | Implied | Every quiz answer key re-derived independently | OPEN | |
| L5 | Implied | Level fits the diagnostic result | OPEN | |
| L6 | Implied | Every objective is taught and tested | OPEN | |
| L7 | Implied | The learner was actually assessed; mastery labels have evidence | OPEN | |
| L8 | Implied | A review schedule exists | OPEN | |
```

Status is `OPEN` until Phase 7, then `PASS`, `FAIL`, `BLOCKED` (needs something only the learner can supply, such as a quiz they have not taken), `N/A` (cannot apply; give the reason) or `WITHHELD` (held back on purpose, for example a graded essay under the integrity rule). The report names every line that is not PASS. Evidence names a file, quiz result or step. `ledger_check.py` exits non-zero while anything is `OPEN` or `FAIL`. Write requirements so they can be checked.

## Concept Map (`map.md`)

```markdown
| ID | Concept | Prerequisites | Objective (measurable) | Source status |
|----|---------|---------------|------------------------|---------------|
| K1 | Light reactions | none | O1: describe where and why light reactions happen | verified |
| K2 | Calvin cycle | K1 | O2: explain how CO2 becomes sugar | verified |
```

## `quiz.json` schema

```json
{
  "title": "Photosynthesis basics",
  "level": "high school",
  "time_limit_minutes": 20,
  "objectives": [{"id": "O1", "text": "Describe the light reactions"}],
  "items": [
    {"id": "Q1", "objective": "O1", "type": "mcq", "difficulty": 1,
     "prompt": "Where do the light reactions occur?",
     "options": ["Stroma", "Thylakoid membrane", "Cell wall", "Nucleus"],
     "answer": 1,
     "explanation": "They occur in the thylakoid membrane, where chlorophyll captures light. The stroma hosts the Calvin cycle."},
    {"id": "Q2", "objective": "O1", "type": "short", "difficulty": 2,
     "prompt": "Name the gas released in the light reactions.",
     "answer": "oxygen", "accept": ["oxygen", "o2"],
     "explanation": "Water is split and oxygen is released."}
  ]
}
```

`explain` items need a `rubric`; an optional `answer` is shown as the model answer after the learner self-marks. Item types: `mcq` (`options`, `answer` = index), `multi` (`answer` = list of indexes), `tf` (`answer` = true or false), `numeric` (`answer` = number, optional `tolerance`, `unit`), `short` (`answer`, optional `accept` list), `explain` (open answer graded by you; give `rubric`: a list of points). Every item needs `id`, `objective`, `type`, `prompt`, `explanation`. `difficulty` is 1 to 3. For `explain` items grading is judged: pass a `judgments` file to `grade_quiz.py` (see its help).

## `cards.json` schema

```json
{"deck": "Photosynthesis", "cards": [
  {"id": "C1", "front": "Where do the light reactions happen?", "back": "Thylakoid membrane", "objective": "O1", "tags": ["bio"]},
  {"id": "C2", "front": "The Calvin cycle takes place in the {{c1::stroma}}.", "back": "stroma", "cloze": true, "objective": "O2"}
]}
```

One fact or idea per card. Prefer a question on the front. No cards that need the lesson open to make sense.

## `progress.json`

Written and read by `grade_quiz.py` and `srs.py`. Holds per-objective results by date, mastery labels, card boxes and review dates. Do not hand-edit except to fix a clear mistake.

## `sources.md`

One row per source actually opened:

```markdown
| ID | Source (title, URL or file) | Opened | Supports | Reliability |
|----|-----------------------------|--------|----------|-------------|
| S1 | Official syllabus, board site | 2026-12-01 | topics and weights | primary |
| S2 | Encyclopedia article | 2026-12-01 | dates in section 2 | tertiary, check against a textbook |
```

When only a tertiary source is available, or two sources disagree, say so in the lesson ("sources differ on 1882 and 1894; check your textbook") and log the item as `accepted` with a `Reason:` line, or `[TODO-SOURCE]` if it matters for the learner's goal.

## CHECKS.md template

```markdown
# CHECKS
Date: ...  Topic: ...  Mode: ...  Spine: ...

## Round 1 Technical
lesson_lint: <n FAIL, n WARN> -> fixed / explained
quiz_check: ...
cards_check: ...
study page build/check: ...

## Round 2 The teacher's read
Units reviewed: N of N. Issues: F FATAL, M MAJOR, m MINOR, n NIT. Fixed: ... Blocked: ...
Answer keys re-derived: N of N, mismatches: ...
issue_register --gate: PASS

## Round 3 Independent
Blind learner score: x/y. Wrong answers traced to: lesson gap / bad question / wrong key.
Expert reviewer scores: accuracy 5, clarity 4, level fit 4, active learning 4, coverage 5, assessment 4, engagement 4, accessibility 4. Strongest objection: ...
Fixes after scoring: ...

## Phase 7 Learner examination
Mastery quiz: <score by objective> -> labels. Repair loops: ... Delayed retest: scheduled <date> / done.

## Closing gate
Ledger: L1 PASS ... (ledger_check: DONE)
```

## Round 1 checklist

- Every objective has at least one quiz item; every quiz item points at an objective that exists.
- No `[TODO-SOURCE]`, placeholder text or lorem in the lesson, quiz or cards.
- Reading level near the target; no paragraph longer than about 120 words.
- Quiz keys are valid indexes or values; no duplicate IDs; explanations present.
- Answer positions are not lopsided; no two near-identical items.
- Cards are one idea each, no duplicates, cloze syntax valid.
- The study page builds, parses, and makes no external requests.
- Code samples shown to the learner actually run.

## Round 2 protocol: the teacher's read

1. `python3 -I scripts/lesson_review.py lesson.md --out qc/review/` numbers every paragraph, bullet and table row (P001 ...) and writes `qc/review/issues.md` with a Coverage list.
2. Read each unit in order and run the ten-point test below. Tick units read with `--tick P001-P004 --note "..."`. The gate rejects ticks without a note and unticked units.
3. Re-derive every quiz answer from scratch without looking at the key.
4. Log, fix in severity order, re-run Round 1, re-run `lesson_review.py` (changed units un-tick), then the gate.

### The ten-point teacher's test

1. **Correct.** Is every statement true? Was it checked against a source or by computation?
2. **Level.** Right difficulty for this learner? Any step too large or too small?
3. **Terms.** Is each term defined before use and used consistently?
4. **Misconceptions.** Could a reasonable learner take away something false? Is the common misconception named and addressed?
5. **Example.** Does the example truly show the idea, and is its answer checked?
6. **Analogy.** Flagged as an analogy, with where it breaks?
7. **Gaps.** Is a prerequisite or a step missing that the learner needs?
8. **Ambiguity.** Could a question or sentence be read two ways?
9. **Fairness and inclusion.** Culturally narrow examples, gendered defaults, assumptions about resources or ability?
10. **Need.** Does the learner need this paragraph for the objective? Cut or move it if not.

## Issue format and severity

One block per issue in `issues.md`:

```markdown
## M003 | MAJOR | open
Location: P014 (and Q4)
Quote: "Plants take in oxygen and release carbon dioxide."
Problem: Reversed. Photosynthesis takes in carbon dioxide and releases oxygen.
Fix: Swap the gases; recheck the diagram label.
```

Severity: `FATAL` (a central claim or a quiz key is wrong, would teach a falsehood), `MAJOR` (a gap, an unfair or ambiguous question, a misleading simplification), `MINOR` (a fixable slip that does not mislead), `NIT` (style, typo). Status: `open`, `fixed`, `blocked` (needs a fact only the learner can supply), `accepted` (a known limitation that the lesson states openly, with a `Reason:` line, for example "single source, check your textbook"), `out-of-scope` (with a `Reason:` line).

## Round 3: independent minds

Both agents are fresh. Give each exactly what is listed and nothing else.

### Blind learner prompt

> (Create the key-free quiz with `scripts/quiz_blind.py`.) You are a learner at this level: <level>. Study the lesson below, then answer the quiz as best you can using only what the lesson taught you plus ordinary background knowledge for that level. For each question give your answer and a confidence (sure, unsure, guess). Afterwards list anything in the lesson that confused you or that you needed but did not find. Lesson: <lesson.md>. Quiz (no answers): <questions only>.

Compare to the key. Each wrong answer: a lesson gap, a bad question or a wrong key. Record which, and fix it.

### Expert reviewer prompt

> You are a subject expert who is also an experienced teacher. Below are a lesson, a quiz with its key and the target level. Find, before you score: factual errors, misleading simplifications, missing prerequisites, unfair or ambiguous questions and wrong keys. Quote each. Then score 1 to 5: accuracy, clarity, level fit, active learning, coverage of the objectives, assessment quality, engagement, accessibility. Do not praise and do not rewrite the lesson.

### Rubric

| Dimension | 5 | 3 | 1 |
|---|---|---|---|
| Accuracy | every claim true and checked | a loose or unchecked claim | an error that would mislead |
| Clarity | a learner can follow every step | needs rereading | cannot follow |
| Level fit | matches the diagnostic | a bit high or low | wrong level |
| Active learning | retrieval, hints, teach-back throughout | some practice | passive text |
| Coverage | every objective taught and tested | a gap | most missing |
| Assessment quality | keys verified, fair, discriminating | a weak item | wrong or ambiguous |
| Engagement | relevant, concrete, well paced | uneven | dull or confusing |
| Accessibility | chunked, readable, no color-only cues | minor issues | barriers |

Anything under 4 is fixed. A score that can only rise with something you do not have (a fact you cannot verify) is not chased: record it as blocked and lower the confidence in the report.

## Mastery labels (from evidence only)

| Label | Meaning |
|---|---|
| Not assessed | no quiz or teach-back evidence |
| Gap | under 50 percent on that objective |
| Shaky | 50 to 79 percent |
| Solid | 80 to 89 percent |
| Strong | 90 percent or more in one session |
| Mastered | Strong, then a delayed retest on a later day also at 90 percent or more |

Hints used count against an item (an item solved with hints counts as half). Self-reported understanding never changes a label.
