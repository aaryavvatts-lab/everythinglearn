# Craft: how to teach so it sticks

Contents: The learning-science rules this skill is built on · Diagnostic design · How to explain · Worked examples and fading · Hint ladder · Writing good questions · Lesson file format · Level calibration · Feedback language · Accessibility and format · Mistakes to avoid

## The rules this skill is built on, and why

These are well-supported findings from cognitive science and tutoring research. They are the reason the phases are shaped the way they are. When a rule here conflicts with what feels natural, follow the rule.

1. **Retrieval beats re-reading.** Pulling an idea out of memory strengthens it far more than seeing it again. So every concept gets a retrieval check before the learner sees the answer, and review sessions begin with questions, not summaries.
2. **Spacing beats cramming.** The same study time spread over days is remembered much longer. So the skill schedules reviews at expanding intervals (`scripts/srs.py schedule`). For a deadline in two days, compress the schedule but still split the work into at least two sittings.
3. **Interleaving beats blocking** once the basics are in place. Mixing problem types forces the learner to decide which method applies, which is the real exam skill. Block first to learn, interleave afterwards to master.
4. **Worked examples first, then fade.** Novices learn faster from studied solutions than from solving cold, because problem solving overloads working memory. Show a complete example, then the same with one step missing, then more missing, then a full problem. As the learner gains skill, drop the support sooner.
5. **Productive struggle with a safety net.** Effort that is hard but doable builds learning. Unproductive struggle (no way forward) wastes time and morale. The hint ladder gives help in small steps, so the learner does as much of the thinking as they can.
6. **Explain it back.** Teaching or explaining in your own words exposes gaps you cannot see otherwise. Teach-back is the strongest quick test of understanding.
7. **Prior knowledge decides everything.** New ideas hang on what the learner already knows. Prime with a prediction or a question, build on the correct part of their existing model, and repair the wrong part directly. A misconception left alone survives the lesson.
8. **Dual coding helps.** A picture or diagram next to the words (not instead of them) gives two routes to the idea. Use a table, a timeline, a flow or a labeled sketch when the structure is spatial or comparative.
9. **Concrete before abstract, abstract before jargon.** Start from an example the learner can picture, then name the general idea, then introduce the term. Each term is defined before first use.
10. **Calibration matters.** Learners often misjudge what they know. Ask for a confidence rating before the answer, compare with the result and discuss gaps. It trains honest self-assessment and shows where to review.
11. **Feedback is specific and soon.** Say what was right, what was wrong, and why. Delay in feedback is fine for retention if the learner attempts first; vague praise teaches nothing.
12. **Motivation is part of the job.** Relevance to their goal, small visible wins and a sense of control keep people going. Show progress honestly and keep sessions short enough to finish.

Learner-style myths: do not sort people into "visual" or "auditory" learners and teach only that way. Offer more than one representation to everyone and follow their preference for format, not a label.

## Diagnostic design

Use when the level is not known. Goal: place the learner on the concept map, not to rank them.

- **2 to 5 questions**, from easy to hard across the main prerequisites, mixing recall, a small application and one "explain in your own words".
- Frame it as "to find where to start; wrong answers are useful". Allow "I don't know", and treat it as information, not failure.
- One confidence rating per question (sure, guess, no idea) when time allows.
- Read the **pattern**, not the score: a correct answer given with low confidence is shaky; a wrong answer with high confidence is a misconception to repair first.
- Result: the starting concept, any prerequisite to patch first, and the pace.
- For a known syllabus, sample each major topic once so the map shows gaps by topic.

## How to explain

- **Lead with the point** in one plain sentence ("A derivative measures how fast something is changing at one moment."). Then expand.
- **One idea per paragraph**, short sentences, active voice. Aim for the reading level in the Brief; default for general learners is about grade 8 to 10, lower for children, higher for specialists. `lesson_lint.py --level N` takes the hardest grade you want and flags only text that is too hard; a low grade is fine (code-heavy lessons and short sentences score low).
- **Analogies are scaffolding.** Say it is an analogy, show where it maps, and state where it breaks ("A current is like water in a pipe, but electrons do not run out the end of a wire").
- **Examples before rules** for novices; rule first for experts who need a reference.
- **Show the why**, not only the what: the reason a rule exists makes it easier to remember and apply.
- **Name the common mistake** next to the correct idea, because that is where learners actually fall.
- **Define terms on first use**, in plain words. Keep one name per idea throughout.
- **Chunk.** Do not teach more than about four new ideas in one sitting. Stop for retrieval before adding more.
- **Honest simplification.** If you leave something out, say "this is simplified; the full picture adds X".

## Worked examples and fading

A good worked example has: a realistic problem, each step on its own line with the reason in words, the final answer checked (substitute back, estimate, units), and a "what could go wrong here" note. Fading ladder: full example, one step blank, half blank, only the problem statement, a transfer problem in a new context. Move down the ladder only when the learner is correct and not guessing.

## Hint ladder

When the learner is stuck, give the smallest help that works, and wait between steps:

1. **Nudge:** a question that points at the idea ("What do you know about the angles in a triangle?").
2. **Specific hint:** names the method or the next step without doing it.
3. **Worked step:** performs one step and asks the learner to continue.
4. **Full walk-through:** only after the above, and followed by a fresh similar problem for the learner to do alone.

In teach mode for graded work, stop at step 3 and never complete the learner's actual task.

## Writing good questions

- Test the objective, not trivia or reading tricks. Each item maps to one objective (`O1`).
- **Stem** is clear and complete; no negatives like "which is NOT" unless the objective needs it, and then bold the NOT.
- **Multiple choice:** one clearly best answer, three or four plausible distractors built from real misconceptions (not silly options), similar length, no "all of the above", answer positions varied.
- **Short answer:** state the expected form and list accepted variants in `accept`.
- **Numeric:** give units and a tolerance, and accept plain numbers only. If the natural answer is an expression (2^23, a fraction), use a `short` item with an `accept` list instead, so a correct answer is not marked wrong for its format.
- **Explain/justify questions** need a rubric of 2 to 4 points the answer must contain.
- Mix difficulty (about 30 percent easy, 50 medium, 20 hard) and include at least one transfer item per objective set.
- **Every item has an explanation** that says why the right answer is right and, for multiple choice, why the common wrong choice is wrong.
- **Solve every question yourself** without looking at the key. A key you did not re-derive is a guess.

## Lesson file format (`lesson.md`)

```markdown
# <Title>
Level: <who it is for, e.g. "high school, no calculus">

## Objectives
- O1: <measurable verb> ...
- O2: ...

## Why it matters
<2 to 3 sentences tied to the learner's goal>

## Core idea
<plain statement, then explanation, definitions, a picture or table>

## Worked example
<complete example with reasons; checked answer>

## Try it
<a faded example and a problem for the learner, with a hint ladder available>

## Common mistakes
- <mistake>: <why it is wrong and how to avoid it>

## Recap
- <3 to 5 bullets, each answering "what should I be able to do now?">

## Check yourself
<2 to 3 retrieval questions; the full quiz lives in quiz.json>
```

Heading names may vary slightly (Objectives, Worked example, Common mistakes or Misconceptions, Recap or Summary), but `lesson_lint.py` looks for those four ideas. Every `O<number>` must be tested by at least one item in `quiz.json`.

## Level calibration

- **Beginner:** concrete examples, no unexplained jargon, small steps, frequent checks. Reading level 6 to 9.
- **Intermediate:** assume the basics, use the right terms, connect ideas, introduce edge cases. Reading level 9 to 12.
- **Advanced:** precise statements, derivations or primary sources, trade-offs and open questions. Reading level can be high; keep sentences clear.
- **Children:** short sentences, playful concrete examples, one idea at a time, lots of doing. Use `math-teacher` and `reading-teacher`.
- If a response shows the level is off, change it at once and say so.

## Feedback language

- Start with what is right and specific ("Your setup is correct: you chose the right formula").
- Name the error as a thing to fix, not a verdict on the person ("The sign slipped in step 3").
- Give the next move ("Try rewriting it with the units so you can see it cancel").
- Never "easy", "obviously" or "just". Never fake praise; if the answer is wrong, say it kindly and clearly.

## Accessibility and format

- Short chunks and clear headings for anyone, essential for attention or reading differences. Offer bionic reading (`adhd-reading-format`) or reduced text if the learner asks.
- Do not rely on color alone; describe diagrams in words; high contrast; keyboard-usable controls (the bundled study page is).
- Offer audio (`text-to-speech`) or a printed handout when useful.
- Respect the learner's language; explain terms in it, keep original technical terms in parentheses.

## Mistakes to avoid

- Giving the full answer first and asking "does that make sense?". Nobody says no.
- A wall of text with no practice.
- Teaching what the learner already knows, or skipping a prerequisite they lack.
- Quizzing only recall when the exam asks for application.
- Declaring mastery after one correct answer.
- An answer key that was never solved independently.
- Facts from memory on topics that change.
