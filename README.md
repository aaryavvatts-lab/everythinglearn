# everythinglearn

**One command to learn, understand, study, practice or be examined on anything.** A Claude Code skill that acts as your tutor, examiner and course designer. It finds out your real level, picks the best helper skills out of a catalog of about 430 tutor, explainer, Socratic, quiz, flashcard, exam, language and teaching-design skills, teaches in rounds, then **tests you for real** and tells you honestly what has and has not been learned.

```
/everythinglearn teach me how photosynthesis works
/everythinglearn I don't get derivatives
/everythinglearn I have my chemistry final in 6 days, here is the syllabus
/everythinglearn quiz me on the French Revolution
/everythinglearn explain this paper to me (attach the PDF)
/everythinglearn I want to learn Spanish from zero, 20 minutes a day
/everythinglearn make flashcards from my lecture notes
/everythinglearn build me a full course on Git for 10 year olds
```

You do not have to type the command. Saying "teach me", "explain", "I don't get it", "quiz me" or "help me study" is enough.

## Why it is different

Most "explain X" prompts produce fluent text that leaves you feeling you understand when you do not. This skill is built around the things that make learning real.

- **It finds your level first.** A short, low-stakes diagnostic places you on a concept map. No guessing "beginner".
- **It makes you think.** Retrieval before reveal, a hint ladder instead of handed-over answers, and teach-back (you explain it in your own words).
- **It teaches in rounds.** Explain, worked example, faded practice, retrieval check, repair, quiz, mock exam, then spaced review. The next round is chosen from your results, not from a fixed script.
- **It checks its own lesson three ways.** Scripts catch structure, missing objectives, untested objectives, bad answer keys and unverified facts. A line-by-line teacher's read re-derives every quiz answer. Fresh agents then study the lesson as a blind learner and review it as an expert.
- **It tests the actual learner.** Mastery labels (`Gap`, `Shaky`, `Solid`, `Strong`, `Mastered`) come from quiz and teach-back results. `Mastered` needs a passed retest on a later day. Saying "I get it" never changes a label.
- **It never bluffs facts.** Facts are checked or flagged `[TODO-SOURCE]`, and the lint fails until they are resolved. Answer keys are verified by solving each question independently.
- **It respects academic integrity.** Graded homework switches to teach mode: concepts, hints and feedback on your own attempt, not a submission-ready answer.
- **It builds something you keep.** A study kit (lesson, quiz, flashcards, mock exam, schedule) and a single-file interactive study page that works offline.

## The process

| Phase | What happens |
|---|---|
| 0 Ready check | Which helper skills and tools exist; pick a mode (LEARN, EXPLAIN, UNDERSTAND, PRACTICE, QUIZ, EXAM, REVIEW, HOMEWORK, COURSE, LANGUAGE, CODE, TEACH); Light or Full |
| 1 Understand the learner | Goal, level, time, inputs, integrity check. Writes the **Learner Brief**, the **Learning Ledger** and the **Concept Map** |
| 2 Choose | One spine (the built-in loop or a heavier tutor skill) plus the fewest supporting skills |
| 3 Plan the path | Order concepts by prerequisites, set objectives, budget time, run the diagnostic |
| 4 Teach in rounds | Prime, explain, worked example, faded practice, retrieval check, repair, teach-back, schedule review. Builds the study kit |
| 5 Evidence | Sources recorded, numbers computed, live syllabus and exam rules read |
| 6 Three check rounds | Round 1 scripts, Round 2 teacher's read plus re-derived answer keys, Round 3 blind learner and expert reviewer. Fix everything under 4 of 5 |
| 7 Examine the learner | Mastery quiz and mock exam, honest grading, repair loop, review schedule, closing ledger gate |
| 8 Deliver | The kit and the study page; offers for slides, video, handout, Anki deck |
| 9 Report | What you can now do first, with evidence; what is still shaky; next best step |

## Install

```bash
git clone https://github.com/aaryavvatts-lab/everythinglearn ~/.claude/skills/everythinglearn
```

Start a new Claude Code session, then type `/everythinglearn`.

That is enough to use it: the built-in teaching loop, the checkers and the study page need only Python 3.9+ and the standard library. For the full power, install the helper skills it routes to. [`catalog.md`](catalog.md) lists every one with its source repository, grouped by use. Check what you have:

```bash
bash ~/.claude/skills/everythinglearn/scripts/check_skills.sh --missing --tools
```

The skill says plainly when a helper is missing and uses the next best one. It never installs anything without your yes.

## What is inside

| Path | What it is |
|---|---|
| `SKILL.md` | The director: phases, rules, routing, the check protocol |
| `catalog.md` | The menu: 430+ helper skills in 10 groups, with sources and when to use each |
| `references/craft.md` | The learning science it is built on, diagnostics, how to explain, how to write questions |
| `references/recipes.md` | Step sequences for each mode |
| `references/checks.md` | Ledger, schemas, the teacher's ten-point test, reviewer prompts, rubric, mastery labels |
| `scripts/` | Standard-library checkers and tools (below) |
| `examples/photosynthesis/` | A complete sample kit, including the built `study.html` |
| `tests/run_tests.sh` | Regression tests that seed bad inputs and require the checkers to catch them |
| `evals/prompts.md` | Sample requests and what a good run must show |

## The tools

All plain Python 3 or bash, standard library only. Run them on their own any time.

| Script | What it does |
|---|---|
| `lesson_lint.py` | Objectives, worked example, recap, untested objectives, placeholders, `[TODO-SOURCE]`, reading level |
| `quiz_check.py` | Schema, keys in range, explanations, duplicates, lopsided answer positions, untested objectives |
| `quiz_blind.py` | Exports the quiz without answers for the blind-learner check |
| `cards_check.py` | Flashcard schema, duplicates, cloze syntax, one-idea-per-card; exports an Anki file with `--anki` |
| `lesson_review.py` | Numbers every paragraph (P001...) for the teacher's read; ticks follow the text, so edits un-tick only what changed and issue blocks are never lost |
| `issue_register.py` | Summarises issues and gates on open FATAL or MAJOR issues and unread units |
| `ledger_check.py` | Grades the Learning Ledger |
| `grade_quiz.py` | Grades answers, handles hints and judged answers, assigns mastery labels, saves progress; `--dry-run` tests the pipeline with invented answers safely |
| `srs.py` | Expanding review schedules anchored to an exam date; SM-2 card scheduling |
| `build_study_page.py` | Builds the offline single-file study page; `--check` verifies it makes no network requests |
| `check_skills.sh` | Which catalog skills and tools are installed |

Run the regression tests with `bash tests/run_tests.sh`.

## Honest limits

- It cannot make you learn without effort. The retrieval and practice steps are the point; skipping them skips the benefit.
- Scripts check form, not truth. Whether a fact is right is decided by the teacher's read, sources and independent agents, and a person still decides what to trust for a high-stakes exam.
- Mastery labels come from the quizzes it can give. A short quiz is a sample, not a guarantee.
- The study page shows math as plain text (it loads nothing from the internet). Complex notation is better in a PDF or slides.
- Very recent or fast-changing facts need a live source; if none can be reached, the lesson says so.
- It is not a substitute for a teacher, tutor or clinician when you need one.

## How it was built

The same pattern as the `fulldesign`, `everythingvideo`, `everythingmath` and `everythingpaper` director skills: inventory the best public learning skills, read and vet them, write a catalog of what each is for and when to use it, write a director `SKILL.md` that understands the request, audits the learner, routes, executes and checks, add deterministic scripts for what a model should not eyeball, and test against seeded failures until the scripts catch them.

## Contributing

Found a better learning skill? Add a row to `catalog.md` (name, what it does, source). Found a way the director misleads a learner? Add a seeded failure to `tests/run_tests.sh` and fix the checker. Pull requests welcome.

## License

MIT, see [LICENSE](LICENSE). Helper skills in the catalog are separate projects with their own licenses; read a skill before you install it, because skills run with your permissions.
