# Status

**State:** Complete and locally committed. Not pushed or published.

**Last verified:** 2026-11-26

## What was built

- A 16-chapter Markdown manual in `docs/`, about 23,000 words, for shift workers preparing for electrical, plumbing, HVAC, and CDL licensing exams.
- A generated static site in `site/` with 25 HTML pages: a home page, 16 chapter pages, a 404 page, a printables index, and six printable trackers.
- A standard-library Python build script (`tools/build_site.py`) with a small Markdown converter, front-matter parsing, a table of contents, previous/next navigation, and link rewriting.
- A project checker (`tools/check_site.py`) that validates required files, the exact license line, README usage, content size, chapter metadata, generated pages, internal links, assets, workflow files, and obvious secret patterns.
- An 18-test unit suite (`tests/test_project.py`) covering content, build output, link rewriting, single-heading structure, deterministic rebuilds, printables, and the checker.
- Six printable HTML trackers in `printables/`: eight-week tracker, daily session log, error log, code-lookup drill sheet, weekly review, and exam-day checklist. Checkbox state is stored only in the browser's local storage.
- A print stylesheet, a responsive site stylesheet with a dark-mode preference, a mobile navigation toggle, and a chapter filter on the home page.
- An MIT license with the exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`, and an `idea.md` demand check with a BUILD verdict.

## How to run it

Requirements: Python 3.10 or newer. No third-party packages.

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

Open <http://localhost:8000> after `make serve`. The site is plain HTML, CSS, and JavaScript. Read the Markdown directly in `docs/` if you prefer.

To rebuild from scratch:

```bash
make clean
make verify
```

## Verification performed

| Check | Result |
| --- | --- |
| `python3 tools/build_site.py` | Passed: 16 chapters and 6 printables built into `site/` |
| `python3 -m unittest discover -s tests -v` | Passed: 18 tests |
| `python3 tools/check_site.py` | Passed: 25 HTML pages, 16 docs, 23,056 words, 0 incomplete-content markers, 0 link errors, 0 asset errors, 0 anchor errors |
| Deterministic rebuild | Passed: two clean builds produced identical file hashes |
| `node --check assets/app.js` | Passed |
| `node --check assets/printables.js` | Passed |
| HTML structure scan | Passed: all generated pages and printables had balanced tags |
| HTTP smoke test | Passed: home, chapter, checklist, printable, CSS, JS, and printables index all returned 200 |
| Workflow files | None present |
| Secret-pattern scan | No obvious key or private-key patterns found |
| Git | Local repository only; no remote configured; no push |

## Known limits

- This is educational study material, not official code, legal advice, medical advice, or a guarantee that you will pass. The adopted code, state amendments, exam bulletin, manufacturer instructions, and AHJ are the authority.
- Trade content is written to teach study habits and lookup methods. It does not reproduce code text, and it deliberately avoids hard-coding values that vary by edition or jurisdiction. Verify every rule in your own book.
- The official-source links are to well-known organizations, not to every state board. Editions, URLs, fees, and rules change. Confirm them before buying a book or scheduling an exam.
- The external links were not network-tested in this environment. The checker skips external URLs so the build works offline.
- There is no headless-browser accessibility audit or real screen-reader test. The site uses semantic HTML, a skip link, visible focus styles, and reduced-motion support, but automated checks are not a substitute for testing with real assistive technology.
- There is no CI configuration and no deployment configuration. The generated `site/` is ready for any static host.
- The site has no analytics, accounts, external fonts, third-party scripts, or trackers.
- The printable checkbox state is stored per page in local storage. Clearing browser data resets it. The pages do not save written text.
- The CDL chapter is an overview. CDL rules, endorsements, medical requirements, and hours-of-service limits vary by state and change over time. Use your current state manual.

## Project layout

```text
docs/          Markdown source for 16 chapters
assets/        Site CSS, site JS, print CSS, printable JS
printables/    Six printable HTML trackers
tools/         Build script and project checker
tests/         Unit tests
site/          Generated static site, committed
README.md      Usage, contents, and project overview
STATUS.md      This file
idea.md        Demand check and build decision
LICENSE        MIT
```

## Next step for a maintainer

Before publishing, spot-check the official-source links, test the site with at least one real screen reader and one mobile device, and verify the code editions and exam rules for the states you plan to serve. Update the "Last verified" date here and in `docs/15-official-sources.md` after any review.
