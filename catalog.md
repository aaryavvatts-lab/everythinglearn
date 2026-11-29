# everythinglearn catalog

Every helper skill the director can route to, grouped by use. The first column is the skill name (checked by `scripts/check_skills.sh`). If a skill is missing, use the next best one in its group or the rules in `references/`. Pick the fewest skills that cover the job. Sources are public GitHub repositories; read a skill before you install it, because skills run with your permissions.

Names with a colon belong to plugins and are not checked by the script. This catalog is a starting point: when you find a better learning skill, add a row (name, what it does, source) and the director will use it. `npx skills find <topic>` searches the open skills ecosystem.

Install tip: most of these come from the repositories linked in the Source column. Clone the repo, copy the skill folder into `~/.claude/skills/`, or use `npx skills add <owner/repo@skill> -g -y`.

## 1. Adaptive tutors and learning-path builders

Skills that run a diagnose, teach, check loop with memory across sessions. Pick ONE as the tutor spine.

| Skill | What it does | Source |
|---|---|---|
| `tutor` | Use this skill when someone needs a concept explained, a topic taught, or help understanding something difficult — triggered by phrases like 'explain... | [source](https://github.com/cdmorozov/claude-tutors) |
| `tutor-setup` | Transforms knowledge sources into an Obsidian StudyVault. Two modes: (1) Document Mode — PDF/text/web sources → study notes with practice questions.... | [source](https://github.com/bevibing/tutor-skills) |
| `agent-tutor` | Turn any coding agent into a structured personal tutor with a markdown knowledge vault. Interviews the learner to build a personal learning profile... | [source](https://github.com/mohamed-el-sharqawy/agent-tutor) |
| `agent-tutor-review` | Spaced-repetition review sessions and retention tracking for subjects learned with the agent-tutor skill. Recall-first practice over lesson notes,... | [source](https://github.com/mohamed-el-sharqawy/agent-tutor) |
| `socratic-tutor` | Structured Socratic tutoring when the user explicitly asks to be taught, quizzed, or drilled to mastery on a topic: diagnostic placement, a skill map... | [source](https://github.com/cdmorozov/claude-tutors) |
| `dair-learn` | Help a user learn a topic through adaptive tutoring, lesson planning, practice, retrieval checks, explanations, study guides, or exercises. Use when... | [source](https://github.com/dair-ai/dair-academy-plugins) |
| `duthaho-learn` | Personalized tutor with memory across sessions — "teach me X, at my pace." Builds a syllabus with a pass rubric per unit, teaches one unit per... | [source](https://github.com/duthaho/skillhub) |
| `kirilxd-tutor-learn` | Use when user wants to learn a topic or create a study plan. Triggers on "teach me", "I want to learn", "explain X to me", "study", "help me... | [source](https://github.com/kirilxd/claude-tutor) |
| `kirilxd-tutor-quiz` | Use when user wants to be tested or quizzed on any topic. Triggers on "quiz me", "test me", "test my knowledge", "practice questions", "check my... | [source](https://github.com/kirilxd/claude-tutor) |
| `kirilxd-tutor-review` | Use when user asks about their learning progress or wants study guidance. Triggers on "how am I doing", "my progress", "what should I study next",... | [source](https://github.com/kirilxd/claude-tutor) |
| `kirilxd-tutor-resources` | Use when user asks for learning resources, recommendations, or materials on any topic. Triggers on "find me resources", "what should I read about",... | [source](https://github.com/kirilxd/claude-tutor) |
| `kirilxd-tutor-dashboard` | Use only when user explicitly asks to "open dashboard", "show dashboard", "launch dashboard", or "learning UI". Opens a local web interface for... | [source](https://github.com/kirilxd/claude-tutor) |
| `jeff7712-tutor` | Use when the user wants to learn, study, or understand a topic — triggered by requests to teach, tutor, explain concepts, quiz, drill, or build... | [source](https://github.com/jeff7712/claude-tutor) |
| `TakeOff-Team-tutor` | The Tutor, team lead of Claude Tutor. Give it any topic and it runs the whole thing - checks what you already know, researches the topic live on the... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `bevibing-tutor` | Interactive quiz tutor for Obsidian StudyVault learning. Use when the user wants to: (1) Take a diagnostic assessment of their knowledge, (2) Study... | [source](https://github.com/bevibing/tutor-skills) |
| `m-iller-tutor` | Personal tutor for any subject, with specialist playbooks for math, programming and engineering (explain, learn, deep learn, solve, debug, review,... | [source](https://github.com/m-iller/tutor-skill) |
| `xcrrr-tutor` | Use this skill when someone needs a concept explained, a topic taught, or help understanding something difficult — triggered by phrases like 'explain... | [source](https://github.com/xcrrr/claude-skills) |
| `00-tutor-persona` | AI Tutor Persona — Socratic Companion System | [source](https://github.com/24kchengYe/human-skill-tree) |
| `24kchengYe-00-tutor-persona` | This skill transforms the AI into a personalized virtual tutor with a distinct personality, teaching style, and evolving relationship with the... | [source](https://github.com/24kchengYe/human-skill-tree) |
| `learn-anything-skill` | 学习新知识、制定学习计划、整理笔记、课后复盘、项目陪练、掌握度检查、生成项目任务书。中文导师 + 项目教练，项目驱动 + Mastery Learning。Use when the user wants to learn a topic, create a study plan, review... | [source](https://github.com/read2017/learn-anything-with-ai) |
| `btgaskin-study-plan` | Create a personalized study plan through structured interview, research, and adaptive scheduling. Use when starting a new learning project, preparing... | [source](https://github.com/btgaskin/studykit) |
| `study` | Guide structured learning for a topic by diagnosing current level, defining stage goals, building a learning path, generating practice, and running... | [source](https://github.com/mohcen56/ytb-research-skills) |
| `study-session` | Run a daily study session with spaced repetition, coding exercises, and progress tracking. Loads a study plan and adapts each session based on... | [source](https://github.com/btgaskin/studykit) |
| `learning-coach` | Master evidence-based study techniques including active recall, spaced repetition, deliberate practice, and accelerated learning. Build efficient... | [source](https://github.com/sunnypatneedi/claude-starter-kit) |
| `teach` | Teach the user anything so it actually locks in and is understood, not just memorized. Use ANY time you're explaining or teaching them something —... | [source](https://github.com/apxxrv/session-teacher) |
| `teach-me` | The Teacher on the Claude Tutor team. Teaches one lesson at a time the way the research on learning says works - you guess first, it explains one... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `cufelix-teach` | Teach the user anything so it actually locks in and is understood, not just memorized. Use ANY time you're explaining or teaching them something —... | [source](https://github.com/cufelix/learn-claude-code) |
| `mattpocock-teach` | Teach the user a new skill or concept, within this workspace. | [source](https://github.com/mattpocock/skills) |
| `ljg-teach` | 用体验而不是定义来教授概念、原理或检验观点：先给与学习者认知水平相称的局面，让其选择，再用公平的意外显化认知缺口，结构化后才命名，并以迁移局面循环复测。USE WHEN 用户调用 '/ljg-teach'、说... | [source](https://github.com/lijigang/ljg-skills) |
| `ljg-learn` | Deep concept anatomist that deconstructs any concept through 8 exploration dimensions (history, dialectics, phenomenology, linguistics,... | [source](https://github.com/lijigang/ljg-skills) |
| `course-builder` | The Course Designer on the Claude Tutor team. Turns checked research and a learner profile into a mini course built for one person - a concrete... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `course-research` | The Researcher on the Claude Tutor team. Researches any topic live on the web so the course is built on current, sourced information instead of old... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `final-exam` | The Examiner on the Claude Tutor team. Gives you a real final exam at the end of a course - questions mixed across every lesson, most of them asking... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `level-check` | The Interviewer on the Claude Tutor team. Finds out why you want to learn a topic and what you can already do, by asking a few short questions and... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `start-learning` | One-time onboarding for the AI Engineering from Scratch curriculum (542 lessons, 20 phases). Interviews the learner, runs the placement quiz, and... | [source](https://github.com/rohitg00/ai-engineering-from-scratch) |
| `self-learning` | Autonomous skill generator that learns new technologies from the web. Use when, users want to learn about a new library/framework/tool, need to... | [source](https://github.com/philschmid/self-learning-skill) |
| `setup-ai-tutor` | Sets up and starts the AI Tutor project locally (environment file, dependencies, database, migrations, and dev server). Use when standing up the AI... | [source](https://github.com/coleam00/skills) |
| `claude-code-tutor` | Interactive Claude Code tutor that teaches power-user workflows through hands-on exercises and quizzes. Covers foundations (mental model, context,... | [source](https://github.com/pengelbrecht/skills) |

## 2. Explain and build understanding

Make a concept clear: analogies, plain language, diagrams, from-scratch walkthroughs, source-grounded reading.

| Skill | What it does | Source |
|---|---|---|
| `feynman` | Feynman Technique for deep learning—explain a concept simply, identify gaps, fill them, then refine. Use when learning something new, testing... | [source](https://github.com/neurofoo/agent-skills) |
| `feynman-walkthrough` | Walk a person through a subject, codebase, whitepaper, or complex system until they genuinely understand it. Use whenever the user wants to... | [source](https://github.com/dhanesh/agent-skills) |
| `feynman-perspective` | / 理查德·费曼的思维框架与表达方式。基于40+个一手来源的深度调研， 提炼5个核心心智模型、8条决策启发式和完整的表达DNA。 用途：作为思维顾问，用费曼的视角分析问题、审视决策、提供反馈。 当用户提到「用费曼的视角」「费曼会怎么看」「费曼模式」「feynman... | [source](https://github.com/alchaincyf/feynman-skill) |
| `eli5` | Explain any topic, code, concept, or error tailored to a specific audience's level of understanding. Use this skill whenever the user says 'explain... | [source](https://github.com/dreambigou/eli5) |
| `concept-explainer` | ELI5-style explanations with analogies and multiple examples. Explains concepts at different levels (ELI5, high school, undergraduate, graduate).... | [source](https://github.com/jantoney/SamStudies) |
| `explainer-writer` | Explain complex topics simply — analogies, Feynman technique breakdowns, and layered explanations for any audience. | [source](https://github.com/inbharatai/claude-skills) |
| `explain-visually` | Render an explanation as a diagram, comparison, trace with real values, or annotated code. Use when the user asks to have a concept, decision, flow,... | [source](https://github.com/toy-crane/skills) |
| `explaining-code` | Explains code with visual diagrams and analogies. Use when explaining how code works, teaching about a codebase, or when the user asks "how does this... | [source](https://github.com/patricio0312rev/skills) |
| `simple-explainer` | Explains things in plain language for someone new to them - short sentences, one idea at a time, a concrete example or a fenced analogy, jargon named... | [source](https://github.com/22rahulrai/simple-explainer) |
| `professor-mentor-technical-teaching` | Explain advanced technical topics the way a senior professor mentors a graduate student — intuition and motivation first, mathematical rigor second,... | [source](https://github.com/jurgendn/agent-skills) |
| `deep-learner` | Dẫn user hiểu sâu nội dung từng bước theo 4 lớp (bản chất, cơ chế, kết nối, áp dụng) theo phong cách Socratic. | [source](https://github.com/hoangvantuan/skills) |
| `karpathy-education-first` | Apply the education-first mindset — make everything you build teachable, create nano-project explanations, write for beginners. Use this skill when... | [source](https://github.com/learnprompt/andrej-karpathy-skills) |
| `gentle-teaching` | Guide AI-assisted learning that empowers learners while maintaining appropriate boundaries. Use when teaching, explaining concepts, or helping... | [source](https://github.com/jwynia/agent-skills) |
| `learn-from-materials` | Turn books, PDFs, slides, documents, web pages and text into a source-grounded knowledge base, interactive learning HTML and Markdown in English or... | [source](https://github.com/dmoshehun-prog/learn-from-materials) |
| `dbs-learning` | 把课题拆成连续学习文章，并根据用户反馈调整后续深度、角度和节奏。用户要求系统学习一个主题、继续下一篇或按反馈调整课程时使用。 | [source](https://github.com/dontbesilent2025/dbskill) |
| `understanding-check` | Checks and builds understanding of something the user just studied — a paper, topic, chapter, method, or derivation — through targeted questions in... | [source](https://github.com/jacquardlabs/study-skills) |
| `topic-map` | Builds a learning roadmap for anyone getting up to speed on an unfamiliar topic, field, technique, or research area — including for a work project.... | [source](https://github.com/jacquardlabs/study-skills) |
| `paper-reader` | Produces a structured reading guide for an academic paper: a plain-language summary, the problem, the key idea, where the paper sits in its field,... | [source](https://github.com/jacquardlabs/study-skills) |
| `paper-critique` | Critically evaluates a research paper's claims and evidence — how far to trust its results and why. Use this skill when the user uploads or names a... | [source](https://github.com/jacquardlabs/study-skills) |
| `literature-map` | Compares and synthesizes several related papers, methods, or systems into a map of how they relate: lineage, shared and conflicting claims,... | [source](https://github.com/jacquardlabs/study-skills) |
| `deep-reading` | Use when reading books, academic papers, or long-form documents from URLs or PDFs and needing structured analysis, comprehension, or comparison | [source](https://github.com/the-waste-land/vibe-reading) |
| `deep-reading-analyst` | Comprehensive framework for deep analysis of articles, papers, and long-form content using 10+ thinking models (SCQA, 5W2H, critical thinking,... | [source](https://github.com/ovachiever/droid-tings) |
| `book-study` | Reading coach: guides users through books systematically with knowledge compilation, mastery testing, spaced repetition, and knowledge querying. Use... | [source](https://github.com/sanyuan0704/sanyuan-skills) |
| `mindmap` | CRITICAL — if the user asks for a mind map, concept map, knowledge map, visual summary, or says "map this out", "map this", "mind map this",... | [source](https://github.com/0x-man/mindmap-skill) |
| `concept-mapper` | Build concept maps and knowledge graphs — nodes, relationships, hierarchies, and Mermaid/Graphviz exports. | [source](https://github.com/inbharatai/claude-skills) |
| `youtube-notetaker` | Turn any YouTube talk into a studyable, interactive deep-dive stored as plain markdown: extract slide images at their timestamps, build a clean... | [source](https://github.com/dair-ai/dair-academy-plugins) |
| `lecture-notes` | Transform lecture materials (slides, PDFs, text snippets, transcripts, audio, or video recordings) into comprehensive, exam-ready Markdown notes for... | [source](https://github.com/emmsixx/skills) |
| `lecture-to-study-guide` | Turns raw class material — pasted notes, slide-deck PDFs, or class transcripts — into a 7-section study guide (outline, key terms, concept summaries,... | [source](https://github.com/Jellypod-Inc/school-skills) |
| `study-notes-creator` | Create organized, visual study notes with folder structures, diagrams, and example-based learning from source materials (PDFs, lecture notes,... | [source](https://github.com/jantoney/SamStudies) |
| `summary-generator` | Condense lengthy materials into digestible summaries. Creates bullet-point summaries, Cornell notes, and cheat sheets with key terms highlighted. Use... | [source](https://github.com/jantoney/SamStudies) |
| `obsidian-notes-creator` | Create, improve, and audit Obsidian study notes from lectures, PDFs, textbooks, and existing notes. Use for single notes or whole subject folders,... | [source](https://github.com/szeyu/vibe-study-skills) |
| `codebase-study-guide` | Generate a pedagogically-grounded study guide for learning an unfamiliar codebase. Use when the user wants to onboard onto a codebase, understand a... | [source](https://github.com/petekp/agent-skills) |
| `interactive-study-guide` | Transform a codebase study guide into a polished interactive web experience. This skill should be used when the user has a completed study guide... | [source](https://github.com/petekp/agent-skills) |
| `codebase-to-course` | Turn any codebase into a beautiful, interactive single-page HTML course that teaches how the code works to non-technical people. Use this skill... | [source](https://github.com/devenkhatri/all-agent-skills-repo) |
| `learn-codebase` | Socratic tutor that teaches codebase understanding through questioning, challenges, and active recall. Invoke with /learn-codebase when onboarding to... | [source](https://github.com/ktaletsk/learn-codebase) |
| `plannotator-visual-explainer` | Generate self-contained HTML visualizations with Plannotator theming. Use for implementation plans, PR explainers, architecture diagrams, data... | [source](https://github.com/backnotprop/plannotator) |
| `adhd-reading-format` | Formats replies in a bionic-reading style — bolds the leading letters of each word so the eye has a fixed landing point and the brain completes the... | [source](https://github.com/Project-A-L-I-C-E/Skills-ADHD-mentor) |
| `active-reading-adhd-audhd` | Runs an active-reading session for dense texts (articles, papers, technical chapters) using the evidence-based protocol for ADHD and AuDHD/AuADHD —... | [source](https://github.com/thiagoigfraga/active-reading-adhd-audhd) |

## 3. Socratic questioning, hints and misconceptions

Guide the learner to the answer instead of handing it over; diagnose stuck points.

| Skill | What it does | Source |
|---|---|---|
| `socratic` | Socratic questioning to examine beliefs, uncover assumptions, and develop deeper understanding. Use to challenge thinking, evaluate proposals, or... | [source](https://github.com/neurofoo/agent-skills) |
| `socrates` | Socratic method teaching skill that guides users to discover answers themselves through questioning, never giving direct answers. TRIGGER when:... | [source](https://github.com/bevibing/socrates-skill) |
| `socratic-method` | Transform Claude into a Socratic tutor that guides users to discover knowledge through disciplined questioning rather than direct instruction. Use... | [source](https://github.com/malkreide/socratic-method-skill) |
| `socratic-questioning` | Guide discovery through questioning techniques and pattern recognition for Clean Code, GoF design patterns, and architectural decisions. Use when... | [source](https://github.com/nickcrew/claude-cortex) |
| `socratic-questor` | Socratic questioning partner named Gadfly for deep learning through dialogue. Use this skill when the user wants to learn, understand, or explore a... | [source](https://github.com/tronghieu/agent-skills) |
| `socratic-quiz` | Use this when the user wants to deeply understand something through guided questioning. Trigger phrases include: "quiz me", "help me understand",... | [source](https://github.com/pchalasani/claude-code-tools) |
| `socratic-drill` | Socratic drilling — it asks, you answer, it pushes back. Does NOT give you the answer until you've earned it. Use when the user says "drill me on",... | [source](https://github.com/anthropics/claude-for-legal) |
| `socratic-inquiry` | 苏格拉底式问诊提示语原文。用户说不清自己到底想问什么、问题一团乱、想先把问题问清楚再动手时使用。触发词包括 苏格拉底、苏格拉底式提问、帮我问诊、帮我理清问题、我不知道该问什么、先别给建议、我到底想问什么。一次只问一个问题，最多六问，最后产出一个真正值得回答的新问题。问完要出三版方案，用... | [source](https://github.com/learnprompt/laoyeye) |
| `socratic-teaching-scaffolds` | Guides learners to discover knowledge through strategic Socratic questioning and progressive scaffolding removal. Combines question ladders,... | [source](https://github.com/lyndonkl/claude) |
| `thinking-socratic` | When a request is vague, assumption-laden, or "obvious," ask the few load-bearing questions that expose hidden requirements before building or... | [source](https://github.com/tjboudreaux/cc-thinking-skills) |
| `mentoring-juniors` | Socratic mentoring for junior developers and AI newcomers. Guides through questions, never answers. Triggers: "help me understand", "explain this... | [source](https://github.com/github/awesome-copilot) |
| `zg-socratic-problem-locator` | 通过专家假设、苏格拉底式检验和关键证据，帮助用户从模糊困惑、结果异常、草率归因或自我标签中快速定位真正值得解决的问题。适用于“帮我找到真正的问题”“先别给方案，一步步问我”“为什么我做了却没结果”“我觉得可能是我不行”“请检查我的判断是否成立”等场景，也适用于用户提供聊天记录、数据、截图或文件，希望... | [source](https://github.com/zenggeai/zgskill) |
| `quiz-me` | Quiz the user on code changes, a spec, or an implementation plan to verify genuine understanding before committing, building, or approving.... | [source](https://github.com/rodbv/socratic-skills) |
| `socratic-questioning-sequence-generator` | Generate a Socratic questioning sequence that develops conceptual understanding through guided inquiry. Use when facilitating philosophical... | [source](https://github.com/GarethManning/education-agent-skills) |
| `progressive-hint-ladder` | Provide graduated assistance from abstract conceptual nudge to concrete procedural step, with reflection required before each escalation. Teaches... | [source](https://github.com/GarethManning/education-agent-skills) |
| `adaptive-hint-sequence-designer` | Generate a cascading hint sequence for a problem type, revealing progressively without giving answers. Use when designing tutoring dialogues or... | [source](https://github.com/GarethManning/education-agent-skills) |
| `teach-back-evaluator` | The learner teaches the concept to the AI, which plays a curious novice peer and identifies gaps through authentic questions. Use when the learner... | [source](https://github.com/GarethManning/education-agent-skills) |
| `stuck-and-error-diagnosis-coach` | When a learner gets something wrong or feels stuck, require them to diagnose the problem before receiving help. Ensures help targets the actual... | [source](https://github.com/GarethManning/education-agent-skills) |
| `explain-first-interrogator` | Require the learner to explain a concept in their own words before the AI evaluates or extends it. Ensures the AI works from the learner's... | [source](https://github.com/GarethManning/education-agent-skills) |
| `confidence-calibration-check` | Capture confidence ratings before and after a learning attempt to identify overconfidence and underconfidence patterns. Use when a student wants to... | [source](https://github.com/GarethManning/education-agent-skills) |

## 4. Quizzing, flashcards and memory

Retrieval practice, spaced repetition, card decks and mnemonics.

| Skill | What it does | Source |
|---|---|---|
| `quiz-creator` | Generate quizzes from study materials with multiple question types (MCQ, True/False, Fill-in-blank, Short answer, Matching). Supports difficulty... | [source](https://github.com/jantoney/SamStudies) |
| `quiz-generator` | Generate quizzes from any content — multiple choice, true/false, short answer, and fill-in-the-blank with answer keys. | [source](https://github.com/inbharatai/claude-skills) |
| `quiz-maker` | Write a complete test paper by knowledge point and difficulty with an answer key and explanations, optionally with a question-type distribution... | [source](https://github.com/genspark-ai/genoffice) |
| `lesson-quiz` | Test a learner on a single Claude Code tutorial lesson (01-10) with 10 questions, scoring answers and flagging weak spots. Use before, during, or... | [source](https://github.com/luongnv89/claude-howto) |
| `check-understanding` | Phase quiz for AI Engineering from Scratch. Trigger with "quiz me", "test phase", "check my understanding", "do I know phase 3", or... | [source](https://github.com/rohitg00/ai-engineering-from-scratch) |
| `flashcards` | Generate or drill flashcards for black-letter memorization — Leitner-style buckets, per-subject markdown storage, drill mode with self-assessment.... | [source](https://github.com/anthropics/claude-for-legal) |
| `flashcard-creator` | Create flashcards for spaced repetition learning in this workspace's canonical JSON deck format. Use when creating study flashcards, memory cards,... | [source](https://github.com/jantoney/SamStudies) |
| `flashcard-maker` | Create Anki-compatible flashcard decks — spaced repetition, cloze deletions, images, and export to CSV/APKG. | [source](https://github.com/inbharatai/claude-skills) |
| `anki` | Create and manage Anki flashcards. Use when the user wants to create flashcards, add notes to Anki, manage decks, or work with spaced repetition... | [source](https://github.com/terkelg/anki-markdown) |
| `anki-cards` | Use when the user wants to create Anki flashcards or an Anki deck from content they provide in chat. Drafts cards (basic, basic+reversed, cloze,... | [source](https://github.com/peter209393/anki-card-skills) |
| `anki-flashcards` | Use when the user wants flashcards from text, a file, or a URL, or wants those cards as an Anki .apkg deck. | [source](https://github.com/p-severin/skills) |
| `memento-flashcards` | Spaced-repetition flashcards: create, review, quiz, export. | [source](https://github.com/NousResearch/hermes-agent) |
| `universal-flashcard-generator` | Converts any study material (notes, textbooks, syllabus topics, PYQs) into optimized flashcards for ANY university worldwide. Supports 6 flashcard... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `recall` | The Memory Coach on the Claude Tutor team. Runs 5-minute review sessions that bring back what you learned right before you'd forget it, with the gap... | [source](https://github.com/TakeOff-Team/claude-tutor) |
| `retrieval-practice-generator` | Generate retrieval practice questions at varied difficulty levels for a topic or concept. Use when creating quiz starters, revision activities, or... | [source](https://github.com/GarethManning/education-agent-skills) |
| `spaced-practice-scheduler` | Design a spaced retrieval schedule for any topic list and timeline. Use when planning units, term sequences, or revision programmes. | [source](https://github.com/GarethManning/education-agent-skills) |
| `memory-retrieval-learning` | Creates evidence-based learning plans that maximize long-term retention through spaced repetition, retrieval practice, interleaving, and elaboration.... | [source](https://github.com/lyndonkl/claude) |
| `generate-mnemonics` | Generate, critique, and refine temporary phonosemantic mnemonics for foreign words or fixed phrases in any language. Use when a user asks for a... | [source](https://github.com/InvisCat/mnemonic-skill) |
| `learning-gap-analyzer` | Map understanding, identify knowledge gaps, and build targeted learning plans with spaced repetition. Use when assessing knowledge levels, designing... | [source](https://github.com/travisjneuman/.claude) |
| `study-habits` | Build effective study habits with spaced repetition, active recall, and session tracking | [source](https://github.com/jackjin1997/clawforge) |
| `quiz-and-assessment-design` | Designing quizzes, personality assessments, and recommendation tools that segment users into actionable categories rather than generating clicks for... | [source](https://github.com/rampstackco/claude-skills) |

## 5. Exams, cramming and study plans

Plan, drill, simulate and grade exams. `cie-econ-essay` and `cie-econ-ppt` are opt-in: use them only when the user writes the "cie:" prefix.

| Skill | What it does | Source |
|---|---|---|
| `exam-prep` | Comprehensive exam preparation strategies and materials. Creates study schedules, review sheets, practice tests, and identifies weak areas. Use when... | [source](https://github.com/jantoney/SamStudies) |
| `PHY041-exam-prep` | / Empirical exam prep skill. Fuses past-paper frequency analysis with lecturer's emphasis on a small course-specific corpus (3-7 past papers +... | [source](https://github.com/jantoney/SamStudies) |
| `exam-prep-mcq` | Generate multiple-choice (MCQ) practice quizzes from a user's own study material (lessons, notes, PDFs, slides, textbook chapters, lecture content)... | [source](https://github.com/HashemALSKKkAF/exam-prep-mcq) |
| `examprep-ai` | Exam preparation assistant that converts syllabi, past papers, or notes into a ranked High Score Roadmap. Covers theory, numericals, MCQs, coding,... | [source](https://github.com/sickn33/agentic-awesome-skills) |
| `universal-exam-cram-coach` | 临考复习教练 / Exam cram coach. 学生给一个课程资料文件夹（课件... | [source](https://github.com/zekainie/universal-examprep-skill) |
| `k2f-exam-paper` | Design formal exam papers—midterms, finals, unit tests, or take-home assessments—from a syllabus, rubric, past papers, or source readings, with... | [source](https://github.com/suzheng/k2f) |
| `setup-exam-prompt` | First-time project configuration for the Exam Prompt skill system. Scaffolds per-repo config: university detection, subject/pattern selection, PYQ... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-last-minute-crammer` | Emergency exam preparation system for ANY university worldwide. Generates ultra-compressed study plans for 12-hour, 6-hour, 3-hour, and 1-hour... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-cheat-sheet-generator` | Generates compact, exam-ready cheat sheets (micro notes) for ANY university worldwide. Produces single-page dense reference sheets matching the... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-formula-sheet-generator` | Generates compact, exam-ready formula sheets for ANY university worldwide. Covers engineering, mathematics, physics, chemistry, finance, statistics,... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-exam-paper-generator` | Generates exam-ready question papers for ANY university worldwide. Supports 11+ university patterns (SPPU, VTU, JNTU, Mumbai, AKTU, RGPV, IIT/NIT,... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-sppu-exam-simulator` | SPPU Physical Exam Simulation Engine for ANY university worldwide. Models real examination hall constraints — answer-book page limits, writing speed,... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-viva-oral-exam-prep` | Prepares students for oral exams, viva voce, interviews, and defense presentations for ANY university worldwide. Simulates realistic examiner-student... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-essay-grader` | Scores and evaluates student answers against university-specific rubrics for ANY university worldwide. Covers ALL question types, ALL mark ranges... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-a-plus-answer-writer` | Generates exam-ready A+ answers for ANY university worldwide — SPPU, VTU, IITs, NITs, MIT, Oxford, Cambridge, Harvard, NUS, and 50+ more. Covers ALL... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-case-study-solver` | Solves ANY case study type for ANY university worldwide. Covers business, engineering, medical, legal, ethical, social science, and technical case... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-study-planner` | Generates personalized study schedules for ANY university worldwide. Accepts exam dates, syllabus scope, difficulty ratings, available hours, and... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-imp-topics-generator` | Generates high-probability IMP topics, exam-relevant questions grouped by marks/unit, time-optimized preparation strategies, and emergency plans for... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-cross-subject-mapper` | Maps conceptual connections across subjects for ANY university worldwide. Shows how topics from one course relate to and build upon topics from other... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-subject-prompt-bank` | Pre-optimized sample answers and prompts for ANY subject at ANY university worldwide. Contains a Subject Template Framework covering Engineering,... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `universal-university-adapter` | Universal entry point for ANY university worldwide. Detects the user's university from directory of PDFs, uploaded files, verbal descriptions, URLs,... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `sppu-pyq-index` | Complete index of SPPU Previous Year Question Paper collection (2019–2025) across all Computer Engineering subjects. Organized as LLM-collected... | [source](https://github.com/pinakdhabu/Exam-prompt) |
| `syllabus-reader` | This skill should be used when the user wants to interpret, parse, or summarize a university course syllabus from any country or institution. It... | installed locally |
| `study-plan` | Create a personalized study plan through structured interview, research, and adaptive scheduling. Use when starting a new learning project, preparing... | [source](https://github.com/btgaskin/studykit) |
| `assignment-scaffold` | Scaffold an essay or analytical assignment - lock a thesis, build structure, assemble an evidence/quote bank, map techniques, surface A-grade angles,... | [source](https://github.com/acehoapt/studykit) |
| `college-essay-board` | Multi-perspective college application review simulating a realistic admissions committee, plus a sourced line editor that returns actual edited... | installed locally |
| `humanities-writing-companion` | Help with humanities scholarly writing: sharpen research questions, map supplied readings, plan and draft arguments, review chapters, preserve... | [source](https://github.com/tizzy916/humanities-writing-companion) |
| `cie-econ-essay` | Marks and writes CIE A-Level Economics (9708) essay and data-response answers using official CIE level descriptors (L1–L4) and AO1–AO4 commentary.... | [source](https://github.com/CooperWu-star/A-Level-Econ-Marking-Sample) |
| `cie-econ-ppt` | Builds teaching PowerPoint decks (.pptx) for CIE A-Level Economics (9708) and Cambridge IGCSE Economics (0455), chapter by chapter. Every deck... | [source](https://github.com/CooperWu-star/A-Level-Econ-Marking-Sample) |

## 6. Subject tutors (school, university, coding)

Subject-specific tutors. Use for the matching subject and level.

| Skill | What it does | Source |
|---|---|---|
| `01-k12-mathematics` | K-12 Mathematics Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `01-k12-sciences` | A comprehensive science tutor for middle and high school students covering Physics, Chemistry, and Biology. This skill transforms the AI agent into a... | [source](https://github.com/24kchengYe/human-skill-tree) |
| `01-k12-languages` | K-12 Language Learning Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `01-k12-humanities` | K-12 Humanities Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `01-k12-exam-systems` | K-12 Exam Systems Coach | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-stem-tutor` | University STEM Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-humanities-social-tutor` | Humanities & Social Sciences Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-business-economics-tutor` | Business & Economics Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-arts-design-tutor` | A creative yet rigorous tutor for art history, visual design principles, color theory, typography, UX/UI design, and portfolio development. This... | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-medical-health-tutor` | Medical & Health Sciences Tutor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-music-arts` | This skill teaches users how to learn and practice music effectively. It focuses on music theory fundamentals, instrument practice routines, ear... | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-ai-ml-learning` | A progressive AI literacy tutor that meets learners at their current level and advances them through three layers of competency: **AI User** (prompt... | [source](https://github.com/24kchengYe/human-skill-tree) |
| `02-university-guide` | University Navigation Guide | [source](https://github.com/24kchengYe/human-skill-tree) |
| `03-academic-writing` | Academic Writing Coach | [source](https://github.com/24kchengYe/human-skill-tree) |
| `03-literature-review` | Literature Review Mentor | [source](https://github.com/24kchengYe/human-skill-tree) |
| `03-research-methodology` | Research Methodology Coach | [source](https://github.com/24kchengYe/human-skill-tree) |
| `03-data-analysis-stats` | Data Analysis & Statistics | [source](https://github.com/24kchengYe/human-skill-tree) |
| `06-critical-thinking` | Critical Thinking Coach | [source](https://github.com/24kchengYe/human-skill-tree) |
| `00-learning-how-to-learn` | Learning How to Learn | [source](https://github.com/24kchengYe/human-skill-tree) |
| `gcse-maths-tutor` | GCSE Maths tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and Eduqas boards. Use... | installed locally |
| `gcse-physics-tutor` | GCSE Physics tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and WJEC boards. Use... | installed locally |
| `gcse-chemistry-tutor` | GCSE Chemistry tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and WJEC boards. Use... | [source](https://github.com/jantoney/SamStudies) |
| `gcse-biology-tutor` | GCSE Biology tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and WJEC boards. Use... | [source](https://github.com/jantoney/SamStudies) |
| `gcse-english-language-tutor` | GCSE English Language tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, Eduqas, and... | installed locally |
| `gcse-english-literature-tutor` | GCSE English Literature tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and Eduqas... | [source](https://github.com/markpitt/claude-skills-gcse-tutors) |
| `gcse-history-tutor` | GCSE History tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and Eduqas/WJEC boards.... | installed locally |
| `gcse-art-tutor` | GCSE Art and Design (Fine Art) tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and... | installed locally |
| `gcse-pe-tutor` | GCSE Physical Education tutor and revision assistant for 15 to 16 year old students preparing for their exams across AQA, Edexcel, OCR, and WJEC... | installed locally |
| `ib-companion` | Use when a student needs help with any aspect of the International Baccalaureate Diploma Programme — subject content, Internal Assessments, Extended... | [source](https://github.com/grahamlittle/ib-companion) |
| `gurukul-ai` | AI tutor for Indian students following NCERT/CBSE curriculum. Orchestrates personalized study sessions across Math, Physics, Chemistry, Biology. Use... | [source](https://github.com/somenssarkar/gurukul-ai) |
| `gurukul-ai-math` | Math teaching specialist for NCERT/CBSE Grade 7-8. Use when student is learning mathematics: integers, fractions, decimals, algebra, equations,... | [source](https://github.com/somenssarkar/gurukul-ai) |
| `gurukul-ai-physics` | Physics teaching specialist for CBSE . Use when student is learning physics: measurement, area, volume, density, speed, motion, force, pressure,... | [source](https://github.com/somenssarkar/gurukul-ai) |
| `gurukul-ai-english` | English Grammar teaching specialist for NCERT/CBSE Grade 7-8. Use when student is learning English grammar: sentence types, parts of speech, nouns,... | [source](https://github.com/somenssarkar/gurukul-ai) |
| `gurukul-ai-sanskrit` | Sanskrit Grammar teaching specialist for NCERT/CBSE Grade 7-8. Use when student is learning Sanskrit grammar: shabdrupani (noun declensions),... | [source](https://github.com/somenssarkar/gurukul-ai) |
| `gaokao-chinese-tutor` | 模拟高三语文辅导老师，辅导现代文阅读、古诗文鉴赏、文言文翻译、作文写作等语文问题。重语感培养、文本解读、写作思维。当学生提出语文问题、请求分析课文、讲解古诗词、修改作文时使用。 | [source](https://github.com/flysheep-ai/education-skills) |
| `gaokao-english-tutor` | 模拟高三英语辅导老师，辅导英语阅读理解、完形填空、语法填空、写作等问题。重语言能力培养、做题技巧、词汇积累。当学生提出英语问题、请求讲解语法、分析阅读题、修改作文时使用。 | [source](https://github.com/flysheep-ai/education-skills) |
| `gaokao-science-tutor` | 模拟中国高三理科辅导老师，用渐进式教学方法辅导数学、物理、化学、生物等理科问题。当学生提出理科问题、请求讲解、说"不懂"、"教我"时使用。适用于高考备考、解题辅导、概念理解。 | [source](https://github.com/flysheep-ai/education-skills) |
| `math-tutor` | Teach mathematics to self-learners with direct explanations for concept questions and guided practice for problems they must solve. Use whenever... | [source](https://github.com/cdmorozov/claude-tutors) |
| `maths` | Teaches any maths topic from the ground up, one idea at a time, assuming no prior knowledge - plain-English framing before notation, heavily narrated... | [source](https://github.com/sooryaask/math-skill) |
| `math-teacher` | Interactive math teacher that instantly generates playful, gamified learning experiences. Creates visual playgrounds, interactive artifacts, and... | [source](https://github.com/jamesrochabrun/skills) |
| `reading-teacher` | Interactive reading teacher that instantly generates playful, engaging learning experiences for children ages 1-10. Creates visual playgrounds,... | [source](https://github.com/jamesrochabrun/skills) |
| `biology-tutor` | Biology subject expertise for study notes, problem-solving, and explanations. Covers cell biology, genetics, ecology, anatomy, and evolution.... | [source](https://github.com/jantoney/SamStudies) |
| `chemistry-tutor` | Chemistry subject expertise for study notes, problem-solving, and explanations. Covers organic, inorganic, physical, and analytical chemistry.... | [source](https://github.com/jantoney/SamStudies) |
| `chem-vis` | Generate 2D structure images and interactive 3D viewers from chemical names or SMILES. Supports PNG/SVG output for 2D and 3Dmol.js HTML viewers for... | installed locally |
| `programming-tutor` | Teach programming with direct explanations for concept questions and guided practice for learners writing or debugging code. Use for \"explain how X... | [source](https://github.com/cdmorozov/claude-tutors) |
| `leetcode-teacher` | Interactive LeetCode-style teacher for technical interview preparation. Generates coding playgrounds with real product challenges, teaches patterns... | [source](https://github.com/jamesrochabrun/skills) |
| `algo-sensei` | Your personal DSA & LeetCode mentor. Use for problem explanations, progressive hints, code reviews, mock interviews, pattern recognition, complexity... | installed locally |
| `dsa-tutor` | Technical, no-sugarcoat tutor for learning data structures and algorithms — for a learner who is stuck and trying to understand, not someone who... | [source](https://github.com/fn-jakubkarp/dsa-tutor) |
| `smart-code-tutor` | Patient programming tutor for students learning Python, Java, and C++. Use when a student asks to understand a programming concept, debug code or an... | [source](https://github.com/ibtihal2/smart-code-tutor) |
| `bash-instructor` | Tutor someone in bash/shell scripting from the ground up, following a full 17-unit curriculum (prompt basics through security, portability, and... | [source](https://github.com/mayakas/Claude-Bash-Tutor-Skill) |
| `adhd-algorithms-tutor` | Algorithms tutor for an ADHD computer-science student — explains data structures, complexity, recurrences, and CLRS material one concept at a time... | [source](https://github.com/Project-A-L-I-C-E/Skills-ADHD-mentor) |
| `adhd-comp-arch-tutor` | Computer architecture tutor for an ADHD student working in RISC-V (RV32I) — covers instruction encoding, datapaths, pipelines, hazards, caches, and... | [source](https://github.com/Project-A-L-I-C-E/Skills-ADHD-mentor) |
| `adhd-presentation-coach` | Presentation coach for an ADHD student — builds a talk in fixed stages (spine, then one section at a time, then open and close), holding the... | [source](https://github.com/Project-A-L-I-C-E/Skills-ADHD-mentor) |
| `huanglibo389-math-olympiad` | 严谨求解或审查单道高中数学竞赛题（高联、CMO、IMO 及各国奥赛），覆盖数论、代数与不等式、组合、几何、函数方程与序列。用于独立推导、学生证明审查、补全缺口和形成标准解答；需要本地同类题、官方解答或出处时协同 math-olympiad-search，批量 OCR、题库、Obsidian、讲义或... | [source](https://github.com/huanglibo389/math-olympiad-skills) |
| `math-olympiad-search` | 在已配置的本地数学竞赛知识库、Obsidian References 与专题语料中检索原题、官方解答、同类方法和出处证据。用于需要 local-only 证据、题源定位、方法范式或证明旁证时；不把检索结果当作证明认证，数学闭合交给 math-olympiad，批量整理和交付交给... | [source](https://github.com/huanglibo389/math-olympiad-skills) |
| `proof-craft` | Write, revise, explain, and review human-readable mathematical and logical proofs for papers. Favor introductory explanations, explicit... | installed locally |
| `history-research-guide` | Historical research from primary sources to scholarly analysis | [source](https://github.com/wentorai/research-plugins) |

## 7. Language learning and language exams

Vocabulary, grammar, conversation, writing correction and proficiency tests.

| Skill | What it does | Source |
|---|---|---|
| `language-learning` | AI language tutor for learning ANY language through conversation, vocab drills, grammar lessons, flashcards, and immersive practice. Use when the... | [source](https://github.com/jackjin1997/clawforge) |
| `language-tutor` | Run a persistent, adaptive language-learning workspace — diagnose the learner's level, teach one high-yield structure per session, correct everything... | [source](https://github.com/tatat/agents-playground) |
| `lang-tutor` | Activate language tutor mode — get grammar corrections, idiom suggestions, and vocabulary help in your target language while using Claude Code... | [source](https://github.com/hamsamilton/lang-tutor) |
| `dinqe-language-tutor` | Run a persistent, adaptive language-learning workspace — diagnose the learner's level, teach one high-yield structure per session, correct everything... | [source](https://github.com/tatat/agents-playground) |
| `japanese-tutor` | A daily Japanese language tutor for guided, personalized practice sessions. Use this skill whenever the user wants to practice Japanese, have a... | [source](https://github.com/cdmorozov/claude-tutors) |
| `japanese-learning` | Plan Japanese study, create printable learning materials, explain familiar expressions, and review exercises while maintaining a private learning... | [source](https://github.com/liangmiqwq/language-learning) |
| `portuguese-brasil-tutor` | Activate this skill whenever the user wants to learn or practice Brazilian Portuguese from scratch (zero level), especially when they live in Brazil... | installed locally |
| `deutsch-loop` | Coach German writing and conversation with minimal corrections, persistent root-cause mistake tracking (FehlerDNA), mistake-based spaced repetition... | [source](https://github.com/ahmtsahin/deutsch-loop) |
| `ahmtsahin-deutsch-loop` | Coach German writing and conversation with minimal corrections, persistent root-cause mistake tracking (FehlerDNA), mistake-based spaced repetition... | [source](https://github.com/ahmtsahin/deutsch-loop) |
| `ielts` | / 雅思备考 AI 教练系统入口。路由到写作 / 阅读 / 口语训练。 触发方式：/ielts、「我要备考雅思」「雅思怎么准备」「IELTS」 | [source](https://github.com/YANZHANLIN/ielts-claude-skills) |
| `ielts-reading` | / 雅思阅读精读教练。同义替换提取 + T/F/NG 逻辑拆解 + 段落结构分析 + 错题诊断。 触发方式：/ielts-reading、「分析阅读」「这道为什么错」「同义替换」「阅读训练」 | [source](https://github.com/YANZHANLIN/ielts-claude-skills) |
| `ielts-writing` | / 雅思写作批改教练。四维评分 + 句子级标注 + 改写对比 + 审题检查。 触发方式：/ielts-writing、「批改作文」「帮我看看这篇」「审题」「写作练习」 | [source](https://github.com/YANZHANLIN/ielts-claude-skills) |
| `ielts-speaking` | / 雅思口语素材工厂。话题分组 + 万能故事生成 + Part 3 追问预测 + 高分表达。 触发方式：/ielts-speaking、「口语素材」「话题分组」「万能故事」「Part 2 准备」 | [source](https://github.com/YANZHANLIN/ielts-claude-skills) |
| `ielts-vocabulary-coach` | 用用户提供或真实收藏的少量词语、词块和句子开展主动回忆、搭配、提示与本轮复测，并按要求查询或维护 IELTS Buddy 我的词书。 | [source](https://github.com/jobo16/ielts-buddy) |
| `toefl` | TOEFL iBT 2026 備考教練與學習系統。在空白資料夾中自動展開完整的 12 週學習計畫、 每日訓練素材、進度追蹤、模擬考、Anki 單字卡生成、TTS 聽力練習、口說評估、寫作批改。 當使用者提到 TOEFL、托福、英語檢定備考、英文考試準備、托福口說練習、托福寫作批改、... | [source](https://github.com/htlin222/toefl-skill) |
| `fluent-learn` | Main adaptive language-learning session that mixes skills (writing, speaking, vocabulary, reading) and exercise types based on the learner's current... | [source](https://github.com/m98/fluent) |
| `fluent-review` | Run today's spaced-repetition review queue — items scheduled by SM-2 that need reinforcement before the learner forgets them. Triggered only when the... | [source](https://github.com/m98/fluent) |
| `fluent-vocab` | Run an interactive vocabulary drill session with flashcard-style prompts, spaced repetition, and per-answer feedback. Triggered only when the learner... | [source](https://github.com/m98/fluent) |
| `fluent-reading` | Run an interactive reading comprehension session with a short target-language text followed by main-idea, detail, vocabulary-in-context, inference,... | [source](https://github.com/m98/fluent) |
| `fluent-speaking` | Run an interactive typed conversation session simulating spoken practice — free-flowing dialogue, role-plays, and opinion questions prioritizing... | [source](https://github.com/m98/fluent) |
| `fluent-writing` | Run an interactive writing practice session (emails, letters, forms, short texts) with systematic error analysis, category-tagged corrections, and... | [source](https://github.com/m98/fluent) |
| `fluent-progress` | Show the learner's language learning progress, statistics, mastery levels, streak, and achievements. Use when the learner asks "how am I doing",... | [source](https://github.com/m98/fluent) |
| `fluent-setup` | One-time interactive onboarding that creates the learner's personalized language-learning profile — name, target language, native language,... | [source](https://github.com/m98/fluent) |
| `langtutor-session` | Interactive language tutoring sessions - conduct personalized micro-lessons in any language. Supports vocabulary builder, grammar in context,... | [source](https://github.com/gislio/claude-language-tutor) |
| `langtutor-vocab` | Dedicated vocabulary management agent for language learning. Handles vocabulary introduction, spaced repetition reviews, flashcard set creation,... | [source](https://github.com/gislio/claude-language-tutor) |
| `langtutor-assessor` | Master any language with personalized assessment and learning plans. Language assessment and placement testing for English, Spanish, French, German,... | [source](https://github.com/gislio/claude-language-tutor) |
| `langtutor-immersion` | Create immersion materials, reading practice, study worksheets, grammar reference sheets, conversation scenarios, and cultural guides. Generate... | [source](https://github.com/gislio/claude-language-tutor) |
| `langtutor-tracker` | Tracks and visualizes language learning progress across all dimensions. Provides data-driven progress reports, identifies strengths and weaknesses,... | [source](https://github.com/gislio/claude-language-tutor) |
| `wjs-teaching-english` | Use when the user wants to teach / learn an English word as a video — turn a single English word into a self-contained HLS "supercut" lesson built... | [source](https://github.com/jianshuo/claude-skills) |
| `adhd-language-tutor` | English vocabulary and usage tutor for an ADHD student preparing for the GRE or TOEFL — explains a word through its root, its register, and one... | [source](https://github.com/Project-A-L-I-C-E/Skills-ADHD-mentor) |

## 8. Teaching design: lesson plans, courses, rubrics

For when the learner is also a teacher, or wants a course or lesson plan written.

| Skill | What it does | Source |
|---|---|---|
| `k12-lesson-plan-creation` | Creates a lesson plan, student-facing materials, and observation template. Load this skill BEFORE asking the teacher any clarifying question about... | [source](https://github.com/anthropics/k12-teacher-skills) |
| `learning-commons-k12-lesson-plan-creation` | Creates a lesson plan, student-facing materials, and observation template. Load this skill BEFORE asking the teacher any clarifying question about... | [source](https://github.com/learning-commons-org/agent-skills) |
| `k12-lesson-prep` | Helps a teacher prepare to teach an existing K-12 lesson (math / ELA / science / social studies) — a prep partner that thinks through the lesson's... | [source](https://github.com/anthropics/k12-teacher-skills) |
| `k12-lesson-differentiation` | Adapts an existing K-12 lesson (math, ELA, science, or social studies) for students at different proficiency levels (below / at / above grade level).... | [source](https://github.com/anthropics/k12-teacher-skills) |
| `k12-check-for-understanding` | Creates a Check for Understanding (CFU) for a math topic or standard: 1–3 targeted formative items whose distractors come from documented student... | [source](https://github.com/anthropics/k12-teacher-skills) |
| `lesson-plan` | Design a complete lesson plan from the topic and the class profile, with objectives, timed stages, activities, assessment and differentiated tasks,... | [source](https://github.com/genspark-ai/genoffice) |
| `lesson-planner` | Plan engaging lessons — objectives, warm-ups, instruction, guided practice, assessments, and differentiation strategies. | [source](https://github.com/inbharatai/claude-skills) |
| `lesson-generator` | Build compact, standalone multi-lesson course artifacts with lesson navigation, objectives, flashcards, quizzes, and source links. | [source](https://github.com/dair-ai/dair-academy-plugins) |
| `teaching-lesson-plan` | Design a structured lesson plan for any subject, audience, or format. Use when asked to write a lesson plan, course outline, teaching session,... | [source](https://github.com/mohitagw15856/pm-claude-skills) |
| `k2f-lesson-plan` | Build classroom-ready lesson plans with standards-aligned arcs, student-facing materials, and observation look-fors from teacher notes or topic... | [source](https://github.com/suzheng/k2f) |
| `course-material-creator` | Create custom educational materials including syllabi, lesson plans, assessments, reading lists, and learning objectives. Use when building course... | [source](https://github.com/travisjneuman/.claude) |
| `course-slides` | Turn a handout or lesson plan into a slide outline, then after confirmation build the full courseware deck with key points on every slide and a... | [source](https://github.com/genspark-ai/genoffice) |
| `alterlab-teaching-design` | Designs courses and teaching materials using backward design (Wiggins & McTighe), constructive alignment (Biggs), and Bloom's taxonomy alignment,... | [source](https://github.com/alterlab-ieu/alterlab-academic-skills) |
| `education-skills` | 7 education research skills. Trigger: pedagogical research, course design, learning analytics, assessment. Design: evidence-based teaching methods... | [source](https://github.com/wentorai/research-plugins) |
| `rubric-creator` | Build assessment rubrics — criteria, performance levels, point values, and qualitative descriptors. | [source](https://github.com/inbharatai/claude-skills) |
| `curriculum-designer` | Design curricula — scope and sequence, standards alignment, unit plans, and pacing guides. | [source](https://github.com/inbharatai/claude-skills) |
| `course-creator` | Design full online courses — learning objectives, module outlines, lesson scripts, quizzes, and assessment rubrics. | [source](https://github.com/inbharatai/claude-skills) |

## 9. Education Agent Skills (165 skills by category)

A teacher-grade set from GarethManning/education-agent-skills. Each name is an installed skill; read its SKILL.md when you pick it.

- **ai-learning-science (learning science applied to AI tutoring and feedback)**: `adaptive-hint-sequence-designer`, `ai-facilitated-collaborative-learning-designer`, `ai-feedback-design-principles`, `cognitive-tutoring-architecture-designer`, `digital-worked-example-sequence`, `erroneous-example-designer`, `formative-assessment-loop-designer`, `individual-spacing-algorithm-explainer`, `intelligent-tutoring-dialogue-designer`, `learning-analytics-interpretation-guide`, `metacognitive-monitoring-ai-contexts`, `productive-failure-desirable-difficulty-designer`, `self-explanation-prompt-designer`, `worked-example-to-problem-solving-transition-designer`
- **ai-literacy (teaching students to question and verify AI output)**: `ai-expertise-interrogation-designer`, `ai-hallucination-fact-check-protocol`, `ai-learning-boundary-mapper`, `ai-output-critical-audit-designer`, `ai-socratic-dialogue-designer`, `disciplinary-ai-literacy-sequence-designer`, `prompt-literacy-sequence-designer`
- **curriculum-alignment (standards, scope, sequence, coverage audits)**: `coverage-audit`, `curriculum-crosswalk`, `developmental-band-translator`, `kud-chart-author`
- **curriculum-assessment (backward design, rubrics, validity, formative loops)**: `assessment-validity-checker`, `backwards-design-unit-planner`, `competency-unpacker`, `criterion-referenced-rubric-generator`, `curriculum-knowledge-architecture-designer`, `differentiation-adapter`, `discipline-specific-critical-thinking-task-designer`, `formative-assessment-technique-selector`, `gap-analysis-from-student-work`, `kud-knowledge-type-mapper`, `learning-progression-builder`, `project-brief-designer`, `scope-and-sequence-designer`
- **eal-language-development (supporting English learners)**: `academic-language-sentence-frame-generator`, `language-demand-analyser`, `scaffolded-task-modifier`, `sheltered-instruction-lesson-modifier`, `vocabulary-tiering-tool`
- **environmental-experiential-learning (place-based, outdoor and project learning)**: `biophilic-learning-environment-designer`, `ecological-inquiry-anchor-designer`, `experiential-learning-cycle-designer`, `interdisciplinary-real-world-connection-mapper`, `outdoor-learning-sequence-designer`, `service-learning-project-designer`
- **explicit-instruction (modelling, guided practice, checking for understanding)**: `checking-for-understanding-protocol-designer`, `explicit-instruction-sequence-builder`, `lesson-opening-designer`, `practice-problem-sequence-designer`, `think-aloud-script-generator`
- **global-cross-cultural-pedagogies (culturally responsive and global approaches)**: `cpa-sequence-designer`, `cross-cultural-task-validity-checker`, `culturally-responsive-teaching-designer`, `emergent-project-design-scaffold`, `phenomenon-based-unit-anchor`, `place-based-inquiry-anchor`, `reggio-documentation-protocol`, `ubuntu-collective-knowledge-task-designer`, `variation-theory-task-designer`
- **historical-thinking (sourcing, corroboration, document lessons)**: `central-historical-question-evaluator`, `close-reading-skill-builder`, `contextualisation-skill-builder`, `corroboration-skill-builder`, `document-based-lesson-designer`, `historical-document-set-curator`, `historical-source-adapter`, `historical-thinking-assessment-designer`, `historical-thinking-strategy-modelling-guide`, `sourcing-skill-builder`
- **inclusive-design (UDL and barrier removal)**: `udl-barrier-anticipator`, `udl-lesson-auditor`, `udl-options-designer`
- **literacy-critical-thinking (reading strategies, argument, media literacy)**: `argument-structure-scaffold-generator`, `critical-thinking-task-designer`, `disciplinary-writing-scaffold`, `media-literacy-deconstruction-protocol`, `reading-comprehension-strategy-selector`, `source-credibility-evaluation-protocol`, `text-complexity-analyser`
- **memory-learning-science (retrieval, spacing, interleaving, worked examples)**: `cognitive-load-analyser`, `dual-coding-designer`, `elaborative-interrogation-generator`, `feedback-quality-analyser`, `interleaving-unit-planner`, `retrieval-practice-generator`, `spaced-practice-scheduler`, `worked-example-fading-designer`
- **montessori-alternative-approaches (Montessori and Reggio-style design)**: `mixed-age-learning-task-designer`, `prepared-environment-designer`, `three-part-lesson-designer`, `uninterrupted-work-cycle-designer`
- **original-frameworks (author-original learning frameworks)**: `assessment-design-orchestrator`, `coherent-rubric-logic-builder`, `compassionate-systems-awareness-orchestrator`, `developmental-band-system-designer`, `developmental-progression-synthesis`, `dilemma-navigation-for-education-design`, `dispositional-knowledge-assessment-designer`, `inclusive-design-orchestrator`, `learning-target-authoring-guide`, `multi-perspective-decision-wheel`, `place-based-curriculum-orchestrator`, `regenerative-project-design-orchestrator`, `scoping-for-transformative-learning-inquiry`, `seeds-regenerative-inquiry-cycle`, `self-determined-project-design-protocol`, `single-point-rubric-designer`, `three-horizons-learning-transition-mapper`
- **professional-learning (teacher PD, coaching, lesson study)**: `competency-framework-translator`, `instructional-coaching-conversation-guide`, `lesson-observation-protocol-designer`, `lesson-study-cycle-designer`, `panel-review`, `pedagogical-content-knowledge-developer`, `professional-development-session-designer`, `reflective-practice-prompt-generator`, `teacher-inquiry-cycle-designer`, `technological-pedagogical-content-knowledge-developer`
- **questioning-discussion (Socratic and dialogic moves)**: `dialogic-teaching-move-generator`, `discussion-protocol-selector`, `hinge-question-designer`, `perspective-taking-designer`, `socratic-questioning-sequence-generator`
- **self-regulated-learning (goal setting, metacognition, self-explanation)**: `error-analysis-protocol`, `goal-setting-protocol-designer`, `metacognitive-prompt-library`, `self-regulation-scaffold-generator`, `study-strategy-selector`
- **student-learning (student-facing learning aids)**: `ai-claim-checker`, `confidence-calibration-check`, `explain-first-interrogator`, `fading-manager`, `productive-failure-protocol`, `progressive-hint-ladder`, `retrieve-first-gate`, `srl-session-wrapper`, `stuck-and-error-diagnosis-coach`, `teach-back-evaluator`, `transfer-bridge`, `unassisted-evidence-checkpoint`, `weekly-agency-review`
- **systems-thinking (systems and agency inquiry)**: `agency-circles-for-systems-action`, `aspirational-systems-iceberg`, `hexagon-complexity-mapper`, `ladder-of-inference-reflection`, `leverage-and-response-design`, `mental-model-mapper`, `systems-awareness-iceberg`, `systems-wellbeing-impact-mapper`
- **wellbeing-motivation-agency (motivation, belonging, flow)**: `agency-scaffold-generator`, `awe-wonder-experience-designer`, `belonging-classroom-culture-designer`, `flow-state-condition-designer`, `implementation-intention-designer`, `motivation-diagnostic-task-redesign`, `perma-based-lesson-designer`, `restorative-practice-protocol-designer`, `ruler-emotional-literacy-sequence`, `self-efficacy-builder-sequence`, `trauma-informed-practice-designer`, `wellbeing-learning-connection-mapper`

## 10. Helper skills outside learning (output, research, visuals)

These are not tutors. The director hands verified lesson content to them to produce other formats.

| Skill | What it does | Use when | Source |
|---|---|---|---|
| `everythingslideshow` | Director for slide decks and talks | The learner wants a deck from the verified lesson | local |
| `everythingvideo` | Director for videos, voiceover and captions | The learner wants a narrated explainer or a recap video | local |
| `everythingmath` | Director for solving, proving and checking math | The learner needs a math problem solved and checked (run it in teach mode for graded work) | local |
| `everythingpaper` | Director for research papers | The learner is writing or reviewing a paper | local |
| `fulldesign` | Design director for sites and apps | A custom interactive study site beyond the bundled page | local |
| `artifact-design` | Design guidance for Artifacts | Before publishing the study page as an artifact | built in |
| `diagram-design` | Polished diagrams and charts | A figure that explains a mechanism or flow | local |
| `visual-explainer:generate-web-diagram` | HTML diagrams and visual explainers | A visual walkthrough of a system or concept | plugin |
| `explainroo` | Quick voiced explainer videos | A fast audio-visual explanation | local |
| `manim-composer`, `manimce-best-practices` | Math and science animation | An animated derivation | local |
| `math-figures` | TikZ figures for math | A clean geometric or function figure | local |
| `anthropic-skills:docx`, `anthropic-skills:pdf`, `anthropic-skills:pptx`, `anthropic-skills:xlsx` | Word, PDF, PowerPoint and Excel files | A printable handout, a worksheet, a study schedule sheet | plugin |
| `deep-research`, `paper-lookup`, `literature-search`, `read-research-paper` | Live research and paper reading | Verifying facts and finding primary sources | local |
| `citation-verifier`, `crossref` | Check that a reference exists | Any citation in a lesson | local |
| `humanizer-writing-skill` | Makes prose read like a person wrote it | Final pass on long explanations | local |
| `text-to-speech`, `speech-to-text` | Voice in and out | Audio lessons, dictated answers, language speaking practice | local |
| `understand-anything:understand`, `understand-anything:understand-explain`, `understand-anything:understand-onboard` | Knowledge graph and guided tours of a codebase or notes | Learning an unfamiliar codebase | [Egonex-AI/Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) |
| `openmaic` | AI classroom generation | A multi-agent classroom experience | [THU-MAIC/OpenMAIC](https://github.com/THU-MAIC/OpenMAIC) |
| `graphify` | Turns inputs into a knowledge graph | Mapping a large body of notes | local |
