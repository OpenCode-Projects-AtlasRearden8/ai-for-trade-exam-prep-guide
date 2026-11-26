# Trade Exam Prep for Shift Workers

A free, beginner-friendly manual for people studying for electrical, plumbing, HVAC, or CDL licensing exams around a real work schedule.

This is not a code book and not a question dump. It is a study system: short sessions you can do while tired, a repeatable way to find answers in the official code book, copy-ready AI quizzing prompts, flashcards, code-lookup drills, and printable trackers. The central rule is simple: **practice with AI, verify with the official source.**

Created by **Asdale Dynamics, LLC** and released under the MIT License.

## Who this is for

- Apprentices, helpers, maintenance techs, and career changers preparing for a trade exam.
- Shift workers on nights, rotations, twelve-hour shifts, or on-call schedules.
- People who want plain-English steps, not a lecture.
- Anyone who has ever asked a chatbot a code question and wondered whether the answer was real.

## Start reading

Read the Markdown chapters in order, or open the generated site after building it.

- **Start here:** [docs/00-start-here.md](docs/00-start-here.md)
- **Build a study routine:** [docs/01-shift-worker-study-system.md](docs/01-shift-worker-study-system.md)
- **Pick a plan:** [docs/02-study-plans.md](docs/02-study-plans.md)
- **Use AI as a quiz partner:** [docs/03-ai-quizzing.md](docs/03-ai-quizzing.md)
- **Verify answers:** [docs/06-verify-answers.md](docs/06-verify-answers.md)
- **Print the trackers:** [printables/8-week-study-tracker.html](printables/8-week-study-tracker.html)
- **Find official sources:** [docs/15-official-sources.md](docs/15-official-sources.md)

The site home page is `site/index.html` after you run the build. It includes the same chapters, a search filter, and links to every printable.

## What is inside

| Chapter | Topic |
| --- | --- |
| 01 | Start here: what this is, the one rule, and a twenty-minute first win |
| 02 | The shift worker study system: ten-minute sessions, energy mapping, weekly review |
| 03 | Study plans: eight-week, twelve-week, and four-week sprint, with trade-specific themes |
| 04 | AI quizzing: prompt templates, privacy rules, and a twenty-minute session |
| 05 | Flashcards: card quality, Leitner box, spaced repetition, and examples |
| 06 | Code-book lookup: index races, table hunts, exceptions, and speed drills |
| 07 | Verifying answers: source hierarchy, citations, error logs, and conflicts |
| 08 | Checklists and trackers: daily, weekly, materials, exam-day, and retake |
| 09 | Electrical: theory, formulas, code navigation, and practice questions |
| 10 | Plumbing: slope, volume, pressure, fixture units, and code navigation |
| 11 | HVAC: heat, airflow, refrigerant cycle, controls, combustion, and safety |
| 12 | CDL: classes, endorsements, pre-trip, air brakes, hours of service, and hazmat |
| 13 | Low energy and accessibility: ADHD, fatigue, anxiety, dyslexia, and accommodations |
| 14 | Exam day: logistics, timing, question strategy, and panic plan |
| 15 | Glossary: study, electrical, plumbing, HVAC, CDL, and AI terms |
| 16 | Official sources: codes, boards, federal rules, and edition checks |

The six printables are an eight-week tracker, daily session log, error log, code-lookup drill sheet, weekly review, and exam-day checklist.

## How to read it

You do not have to read every chapter before you start studying.

1. **The fifteen-minute path:** read Start Here, the study system, and the study plans. Pick one plan and start tomorrow with ten minutes.
2. **The eight-week path:** read in order and follow the plan for your trade. Print the trackers and use the weekly review.
3. **The reference path:** jump to the chapter you need. Use the glossary and official sources when a term or citation is unclear.

Each chapter ends with a short checklist. The trade chapters include practice questions with answers and a verification note. The answers are for study; always check the exact rule in your adopted edition.

## Build the site

Requirements: Python 3.10 or newer. No third-party packages. The build is a standard-library Markdown-to-HTML converter, so it works offline.

```bash
python3 tools/build_site.py
python3 -m unittest discover -s tests -v
python3 tools/check_site.py
```

Or use Make:

```bash
make build
make test
make check
make serve
```

`make serve` starts a local server at <http://localhost:8000>. Open that address in a browser. The generated site is plain HTML, CSS, and JavaScript, so it can be hosted on any static host. There is no analytics, no account, no tracking, and no external font or script.

To rebuild from scratch:

```bash
make clean
make verify
```

`make verify` builds the site, runs the unit tests, and checks the generated links and project requirements.

## Project structure

```text
.
├── docs/                  Markdown source for every chapter
├── assets/                Site CSS, site JavaScript, print CSS, printable JavaScript
├── printables/            Printable HTML trackers and checklists
├── tools/
│   ├── build_site.py      Standard-library Markdown-to-HTML build
│   └── check_site.py      Project, content, link, and basic safety checks
├── tests/
│   └── test_project.py    Unit tests for content, build, links, and determinism
├── site/                  Generated static site, safe to publish
├── Makefile
├── README.md
├── STATUS.md
├── idea.md                Demand check and build decision
└── LICENSE
```

Edit `docs/`, `assets/`, or `printables/`, then rebuild. Do not edit `site/` by hand; the next build overwrites it.

## How the pieces fit

- **Markdown is the source.** The chapters live in `docs/` with a small title and summary block at the top.
- **The build is deterministic.** Running it twice produces the same files. The tests check this.
- **Links are source-friendly.** Chapter links use `.md` in the Markdown so they work on GitHub; the build rewrites them to `.html` for the site. Printable links are rewritten for the site path.
- **Printables are standalone.** Each printable page links to the shared print stylesheet and a small local script that remembers checkbox state in your browser. Nothing is sent to a server.
- **The checker is conservative.** It verifies required files, the exact copyright line, README usage, content size, source metadata, generated pages, internal links, assets, and the absence of workflow files or obvious secret patterns.

## Accessibility and privacy

- Every generated page has a skip link, a `main` landmark, real headings, and a logical reading order.
- The site uses system fonts, high-contrast colors, visible focus styles, and a reduced-motion stylesheet.
- The layout is responsive and keyboard-friendly.
- Checklists use native checkboxes. Printable checkbox progress stays in your browser's local storage and can be cleared with the "Clear saved checks" button.
- The print stylesheet removes navigation and keeps tables readable on paper.
- There are no accounts, trackers, analytics, external fonts, third-party scripts, or network calls.
- Do not put personal data, customer information, employer information, or exam registration numbers into a cloud AI tool. See [docs/03-ai-quizzing.md](docs/03-ai-quizzing.md).

## Safety and scope

This manual is educational. It is not official code, legal advice, medical advice, or a guarantee that you will pass. Electrical, plumbing, HVAC, and commercial driving are safety-critical. On the job, follow your employer's procedures, OSHA and FMCSA rules, the adopted code, the manufacturer's instructions, and the authority having jurisdiction. If you are not qualified for a task, stop and ask a qualified person.

Codes, editions, exam vendors, fees, and rules change. The official sources in [docs/15-official-sources.md](docs/15-official-sources.md) are the authority. Verify before you buy a book, schedule an exam, or rely on a citation.

## License and credit

Created by **Asdale Dynamics, LLC**.

Copyright (c) 2026 Asdale Dynamics, LLC.

Released under the MIT License. See [LICENSE](LICENSE).
