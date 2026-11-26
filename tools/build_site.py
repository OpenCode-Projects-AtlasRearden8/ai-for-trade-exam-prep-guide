#!/usr/bin/env python3
"""Build the static Trade Exam Prep site from the Markdown chapters.

Standard library only. Run from the project root:

    python3 tools/build_site.py

The generated site is written to site/ by default. Pass --out to build
somewhere else, which the test suite uses for a clean-room check.
"""

from __future__ import annotations

import argparse
import html
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
ASSETS_DIR = ROOT / "assets"
PRINTABLES_DIR = ROOT / "printables"
SITE_DIR = ROOT / "site"

SITE_TITLE = "Trade Exam Prep for Shift Workers"
SITE_TAGLINE = "A calm, practical study system for electrical, plumbing, HVAC, and CDL exams."

PRINTABLES = [
    {
        "slug": "8-week-study-tracker",
        "title": "Eight-Week Study Tracker",
        "summary": "One page for eight weeks of sessions, practice tests, and next steps.",
    },
    {
        "slug": "daily-session-log",
        "title": "Daily Session Log",
        "summary": "A two-week log for ten-minute sessions, retrieval scores, and energy notes.",
    },
    {
        "slug": "error-log",
        "title": "Error Log",
        "summary": "Record each missed question, the verified answer, the citation, and the reason.",
    },
    {
        "slug": "code-lookup-drill",
        "title": "Code-Lookup Drill Sheet",
        "summary": "Ten timed lookups with room for the keyword, citation, and what slowed you down.",
    },
    {
        "slug": "weekly-review",
        "title": "Weekly Review",
        "summary": "A five-minute end-of-week reset that chooses next week's focus.",
    },
    {
        "slug": "exam-day-checklist",
        "title": "Exam-Day Checklist",
        "summary": "Documents, supplies, timing, and a calm plan for the day of the test.",
    },
]


def slugify(text: str) -> str:
    text = text.strip().lower()
    text = re.sub(r"[^a-z0-9\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    text = re.sub(r"-+", "-", text).strip("-")
    return text or "section"


def rewrite_href(href: str) -> str:
    href = html.unescape(href.strip())
    if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", href, re.IGNORECASE):
        return href
    href = re.sub(r"\.md(?=(?:#|$))", ".html", href)
    if href.startswith("../printables/"):
        href = href[len("../") :]
    return href


def inline(text: str) -> str:
    """Render a small, safe subset of inline Markdown."""
    text = html.escape(text, quote=False)
    code_spans: list[str] = []

    def keep_code(match: re.Match[str]) -> str:
        code_spans.append(match.group(1))
        return f"\x00CODE{len(code_spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)

    def link(match: re.Match[str]) -> str:
        label = match.group(1)
        href = rewrite_href(match.group(2))
        return (
            f'<a href="{html.escape(href, quote=True)}">'
            f"{apply_emphasis(label)}</a>"
        )

    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    text = re.sub(
        r"&lt;(https?://[^&\s]+)&gt;",
        lambda m: (
            f'<a href="{html.escape(m.group(1), quote=True)}">'
            f"{html.escape(m.group(1))}</a>"
        ),
        text,
    )
    text = apply_emphasis(text)

    def restore_code(match: re.Match[str]) -> str:
        raw = code_spans[int(match.group(1))]
        return f"<code>{raw}</code>"

    text = re.sub(r"\x00CODE(\d+)\x00", restore_code, text)
    return text


def apply_emphasis(text: str) -> str:
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def parse_table(lines: list[str], start: int) -> tuple[str, int]:
    header = [cell.strip() for cell in lines[start].strip().strip("|").split("|")]
    sep = [cell.strip() for cell in lines[start + 1].strip().strip("|").split("|")]
    aligns: list[str] = []
    for cell in sep:
        if cell.startswith(":") and cell.endswith(":"):
            aligns.append("center")
        elif cell.endswith(":"):
            aligns.append("right")
        elif cell.startswith(":"):
            aligns.append("left")
        else:
            aligns.append("")

    i = start + 2
    rows: list[list[str]] = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        rows.append([cell.strip() for cell in lines[i].strip().strip("|").split("|")])
        i += 1

    def cell_html(tag: str, content: str, index: int) -> str:
        align = aligns[index] if index < len(aligns) else ""
        attr = f' style="text-align: {align}"' if align else ""
        return f"<{tag}{attr}>{inline(content)}</{tag}>"

    out = ['<div class="table-wrap"><table>', "<thead><tr>"]
    for idx, cell in enumerate(header):
        out.append(cell_html("th", cell, idx))
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>")
        for idx, cell in enumerate(row):
            out.append(cell_html("td", cell, idx))
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out), i


def is_block_start(line: str) -> bool:
    stripped = line.lstrip()
    return bool(
        re.match(r"^#{1,6}\s", stripped)
        or stripped.startswith("```")
        or stripped.startswith(">")
        or re.match(r"^([-*+]|\d+\.)\s+", stripped)
        or re.match(r"^(\*{3,}|-{3,}|_{3,})\s*$", stripped)
        or stripped.startswith("|")
    )


def parse_list(lines: list[str], start: int) -> tuple[str, int]:
    ordered = bool(re.match(r"^\s*\d+\.\s+", lines[start]))
    items: list[str] = []
    i = start
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            break
        match = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
        if not match:
            break
        item_text = match.group(3).strip()
        task = ""
        task_match = re.match(r"^\[([ xX])\]\s*(.*)$", item_text)
        if task_match:
            checked = " checked" if task_match.group(1).lower() == "x" else ""
            task = f'<input type="checkbox" disabled{checked}> '
            item_text = task_match.group(2)
        items.append(f"<li>{task}{inline(item_text)}</li>")
        i += 1
    tag = "ol" if ordered else "ul"
    class_attr = ' class="task-list"' if any("[ ]" in line or "[x]" in line.lower() for line in lines[start:i]) else ""
    return f"<{tag}{class_attr}>" + "".join(items) + f"</{tag}>", i


def markdown_to_html(markdown_text: str) -> tuple[str, list[dict[str, object]]]:
    lines = markdown_text.splitlines()
    blocks: list[str] = []
    headings: list[dict[str, object]] = []
    used_ids: dict[str, int] = {}
    i = 0

    def add_heading(level: int, text: str) -> None:
        base = slugify(re.sub(r"[*_`]", "", text))
        count = used_ids.get(base, 0)
        used_ids[base] = count + 1
        heading_id = base if count == 0 else f"{base}-{count + 1}"
        headings.append({"level": level, "text": text, "id": heading_id})
        anchor = (
            f'<a class="heading-anchor" href="#{heading_id}" '
            f'aria-label="Link to this section">#</a>'
        )
        blocks.append(f'<h{level} id="{heading_id}">{inline(text)}{anchor}</h{level}>')

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue

        fence = re.match(r"^```(\w*)\s*$", line.strip())
        if fence:
            lang = fence.group(1)
            i += 1
            code_lines: list[str] = []
            while i < len(lines) and not re.match(r"^```\s*$", lines[i].strip()):
                code_lines.append(lines[i])
                i += 1
            i += 1
            class_attr = f' class="language-{lang}"' if lang else ""
            code = html.escape("\n".join(code_lines))
            blocks.append(f"<pre><code{class_attr}>{code}</code></pre>")
            continue

        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            add_heading(len(heading.group(1)), heading.group(2).strip())
            i += 1
            continue

        if re.match(r"^(\*{3,}|-{3,}|_{3,})\s*$", line.strip()):
            blocks.append("<hr>")
            i += 1
            continue

        if line.strip().startswith("|") and i + 1 < len(lines):
            sep = lines[i + 1].strip()
            if re.match(r"^\|?[\s:|-]+\|?$", sep) and "-" in sep:
                table_html, i = parse_table(lines, i)
                blocks.append(table_html)
                continue

        if line.lstrip().startswith(">"):
            quote_lines: list[str] = []
            while i < len(lines) and lines[i].lstrip().startswith(">"):
                quote_lines.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            quote_text = " ".join(part.strip() for part in quote_lines if part.strip())
            blocks.append(f"<blockquote><p>{inline(quote_text)}</p></blockquote>")
            continue

        if re.match(r"^\s*([-*+]|\d+\.)\s+", line):
            list_html, i = parse_list(lines, i)
            blocks.append(list_html)
            continue

        paragraph: list[str] = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not is_block_start(lines[i]):
            paragraph.append(lines[i].strip())
            i += 1
        blocks.append(f"<p>{inline(' '.join(paragraph))}</p>")

    return "\n".join(blocks), headings


def parse_front_matter(text: str) -> tuple[dict[str, str], str]:
    meta: dict[str, str] = {}
    body = text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            raw = text[4:end]
            for line in raw.splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    meta[key.strip()] = value.strip()
            body = text[end + 5 :]
    return meta, body


def load_chapters() -> list[dict[str, object]]:
    chapters: list[dict[str, object]] = []
    for path in sorted(DOCS_DIR.glob("*.md")):
        meta, body = parse_front_matter(path.read_text(encoding="utf-8"))
        body = body.lstrip()
        body = re.sub(r"^#\s+.*\n", "", body, count=1)
        body_html, headings = markdown_to_html(body)
        title = meta.get("title") or path.stem.replace("-", " ").title()
        summary = meta.get("summary", "")
        chapters.append(
            {
                "slug": path.stem,
                "path": path,
                "title": title,
                "summary": summary,
                "body": body,
                "html": body_html,
                "headings": headings,
            }
        )
    return chapters


def toc_html(headings: list[dict[str, object]]) -> str:
    relevant = [h for h in headings if int(h["level"]) in (2, 3)]
    if not relevant:
        return ""
    items = []
    for heading in relevant:
        css = "toc-h3" if int(heading["level"]) == 3 else "toc-h2"
        items.append(
            f'<li class="{css}"><a href="#{heading["id"]}">'
            f'{html.escape(str(heading["text"]))}</a></li>'
        )
    return '<nav class="toc" aria-label="On this page"><p class="toc-title">On this page</p><ul>' + "".join(items) + "</ul></nav>"


def nav_html(chapters: list[dict[str, object]], current_slug: str) -> str:
    links = []
    for chapter in chapters:
        current = ' aria-current="page"' if chapter["slug"] == current_slug else ""
        links.append(
            f'<li><a href="{chapter["slug"]}.html"{current}>'
            f'{html.escape(str(chapter["title"]))}</a></li>'
        )
    return '<ul class="chapter-list">' + "".join(links) + "</ul>"


def page_shell(
    *,
    title: str,
    description: str,
    body: str,
    chapters: list[dict[str, object]],
    current_slug: str = "",
    prev_chapter: dict[str, object] | None = None,
    next_chapter: dict[str, object] | None = None,
    chapter_label: str = "",
    show_title: bool = True,
    standalone: bool = False,
) -> str:
    pager = ""
    if prev_chapter or next_chapter:
        parts = []
        if prev_chapter:
            parts.append(
                f'<a class="pager-link pager-prev" href="{prev_chapter["slug"]}.html">'
                f'<span class="pager-label">Previous</span>'
                f'<span class="pager-title">{html.escape(str(prev_chapter["title"]))}</span></a>'
            )
        if next_chapter:
            parts.append(
                f'<a class="pager-link pager-next" href="{next_chapter["slug"]}.html">'
                f'<span class="pager-label">Next</span>'
                f'<span class="pager-title">{html.escape(str(next_chapter["title"]))}</span></a>'
            )
        pager = '<nav class="pager" aria-label="Chapter navigation">' + "".join(parts) + "</nav>"

    title_html = ""
    if show_title:
        title_html = f'<h1>{html.escape(title)}</h1>'
        if description:
            title_html += f'<p class="lede">{html.escape(description)}</p>'

    sidebar = ""
    if not standalone:
        sidebar = f"""<aside class="sidebar" aria-label="Chapters">
    <p class="sidebar-title">Chapters</p>
    {nav_html(chapters, current_slug)}
    <p class="sidebar-note"><a href="printables/index.html">Printable trackers</a></p>
  </aside>"""

    layout_class = "wrap content standalone-content" if standalone else "wrap layout"
    article_open = '<article class="prose-wrap">' if standalone else "<article>"
    eyebrow = f'<p class="eyebrow">{html.escape(chapter_label)}</p>' if chapter_label else ""

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | {html.escape(SITE_TITLE)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html">
      <span class="brand-mark" aria-hidden="true">TE</span>
      <span class="brand-text"><strong>{html.escape(SITE_TITLE)}</strong><small>Study around your shift</small></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
    <nav class="site-nav" id="site-nav" aria-label="Main">
      <a href="index.html">Home</a>
      <a href="00-start-here.html">Start here</a>
      <a href="02-study-plans.html">Study plans</a>
      <a href="07-checklists-and-trackers.html">Printables</a>
      <a href="15-official-sources.html">Sources</a>
    </nav>
  </div>
</header>
<div class="{layout_class}">
  {sidebar}
  <main id="main" class="content">
    {article_open}
      {eyebrow}
      {title_html}
      {body}
      {pager}
    </article>
  </main>
</div>
<footer class="site-footer">
  <div class="wrap">
    <p><strong>{html.escape(SITE_TITLE)}</strong> is an educational study aid, not official code or exam advice. Always verify against the adopted code, manual, or handbook for your jurisdiction.</p>
    <p>Created by <strong>Asdale Dynamics, LLC</strong>. Released under the MIT License. <a href="15-official-sources.html">Official sources</a> &middot; <a href="printables/index.html">Printables</a> &middot; <a href="index.html">Home</a></p>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""


def build_chapter_page(
    chapter: dict[str, object],
    index: int,
    chapters: list[dict[str, object]],
) -> str:
    prev_chapter = chapters[index - 1] if index > 0 else None
    next_chapter = chapters[index + 1] if index + 1 < len(chapters) else None
    chapter_label = f"Chapter {index + 1} of {len(chapters)}"
    toc = toc_html(chapter["headings"])
    body = f'{toc}<div class="prose">{chapter["html"]}</div>'
    return page_shell(
        title=str(chapter["title"]),
        description=str(chapter["summary"]),
        body=body,
        chapters=chapters,
        current_slug=str(chapter["slug"]),
        prev_chapter=prev_chapter,
        next_chapter=next_chapter,
        chapter_label=chapter_label,
    )


def build_index(chapters: list[dict[str, object]]) -> str:
    cards = []
    for index, chapter in enumerate(chapters):
        cards.append(
            f"""<article class="chapter-card" data-search="{html.escape((str(chapter['title']) + ' ' + str(chapter['summary'])).lower(), quote=True)}">
  <p class="card-number">Chapter {index + 1}</p>
  <h3><a href="{chapter['slug']}.html">{html.escape(str(chapter['title']))}</a></h3>
  <p>{html.escape(str(chapter['summary']))}</p>
  <a class="card-link" href="{chapter['slug']}.html">Read this chapter</a>
</article>"""
        )

    printable_cards = []
    for item in PRINTABLES:
        printable_cards.append(
            f"""<article class="chapter-card printable-card">
  <p class="card-number">Printable</p>
  <h3><a href="printables/{item['slug']}.html">{html.escape(item['title'])}</a></h3>
  <p>{html.escape(item['summary'])}</p>
  <a class="card-link" href="printables/{item['slug']}.html">Open and print</a>
</article>"""
        )

    body = f"""
<section class="hero">
  <p class="eyebrow">A beginner manual for real schedules</p>
  <h1>Study for your trade exam without pretending you have a perfect week.</h1>
  <p class="hero-lede">A plain-English system for electrical, plumbing, HVAC, and CDL exams. Ten-minute sessions, code-book lookup drills, AI quizzing prompts, and printable trackers for the days when you are tired.</p>
  <p class="hero-actions">
    <a class="button button-primary" href="00-start-here.html">Start here</a>
    <a class="button" href="02-study-plans.html">Pick a study plan</a>
    <a class="button button-ghost" href="printables/index.html">Print the trackers</a>
  </p>
  <p class="hero-note">No account, no tracking, no personal data. Read it in the browser or print it.</p>
</section>

<section class="panel">
  <div class="panel-head">
    <div>
      <h2>What is inside</h2>
      <p>Sixteen short chapters and six printable trackers. Read in order or jump to what you need.</p>
    </div>
    <label class="filter-label" for="chapter-filter">Filter chapters
      <input id="chapter-filter" type="search" aria-label="Filter chapters by title or topic" autocomplete="off">
      <span class="filter-hint">Try: lookup, HVAC, flashcards</span>
    </label>
  </div>
  <p class="filter-status" id="filter-status" role="status" aria-live="polite"></p>
  <div class="card-grid" id="chapter-grid">
    {''.join(cards)}
  </div>
</section>

<section class="panel split-panel">
  <div>
    <h2>Start with the one rule</h2>
    <p>AI can help you practice. It cannot be the final authority. Every fact you plan to use on an exam gets checked against your adopted code book, state amendment, or official manual.</p>
    <p>That rule shapes the whole manual: short retrieval sessions, a lookup method you can repeat, an error log that tells you what to study next, and prompts that ask an AI to admit uncertainty instead of inventing a citation.</p>
    <p><a class="button" href="06-verify-answers.html">Learn the verification loop</a></p>
  </div>
  <div class="quote-card">
    <p class="quote">"A ten-minute session that happens is worth more than a two-hour session you keep postponing."</p>
    <p class="quote-source">From Chapter 2, The Shift Worker Study System</p>
  </div>
</section>

<section class="panel">
  <h2>How to use this site</h2>
  <ol class="steps">
    <li><strong>Read Start Here.</strong> Get the exam facts, the source list, and a twenty-minute first win.</li>
    <li><strong>Pick a plan.</strong> Choose eight weeks, twelve weeks, or a four-week sprint. Write it on the tracker.</li>
    <li><strong>Run the loop.</strong> Preview, learn one thing, retrieve it, check the source, log the result.</li>
    <li><strong>Practice lookup.</strong> Use the index and tables until finding a rule is automatic.</li>
    <li><strong>Verify with AI.</strong> Use the prompts, then check the citation in the real book.</li>
  </ol>
</section>

<section class="panel">
  <h2>Printable trackers</h2>
  <p>Open a page and print it, or save it as a PDF. Checkbox progress stays in your browser only.</p>
  <div class="card-grid">
    {''.join(printable_cards)}
  </div>
</section>

<section class="panel safety-panel">
  <h2>Safety and scope</h2>
  <p>This is educational study material, not official code, legal advice, medical advice, or a guarantee that you will pass. Trade work and commercial driving are safety-critical. Follow your employer's procedures, OSHA and FMCSA rules, the adopted code, the manufacturer's instructions, and the authority having jurisdiction. If you are not qualified for a task, stop and ask.</p>
</section>
"""
    return page_shell(
        title="Home",
        description=SITE_TAGLINE,
        body=body,
        chapters=chapters,
        current_slug="",
        show_title=False,
        standalone=True,
    )


def build_printables_index(chapters: list[dict[str, object]]) -> str:
    cards = []
    for item in PRINTABLES:
        cards.append(
            f"""<article class="chapter-card printable-card">
  <p class="card-number">Printable</p>
  <h3><a href="{item['slug']}.html">{html.escape(item['title'])}</a></h3>
  <p>{html.escape(item['summary'])}</p>
  <a class="card-link" href="{item['slug']}.html">Open and print</a>
</article>"""
        )
    body = f"""
<section class="hero compact-hero">
  <p class="eyebrow">Printables</p>
  <h1>Trackers you can print, fill in, and restart.</h1>
  <p class="hero-lede">These pages are designed for ordinary paper and tired handwriting. Open one, print it, and keep it with your study materials. Checkbox progress is stored only in your browser.</p>
</section>
<section class="panel">
  <div class="card-grid">
    {''.join(cards)}
  </div>
</section>
<section class="panel">
  <h2>Printing tips</h2>
  <ul>
    <li>Use portrait orientation for logs and checklists. Try landscape for the eight-week tracker if columns are cut off.</li>
    <li>Turn on background graphics only if you want the light shading.</li>
    <li>Choose "Fit to page" if your printer has narrow margins.</li>
    <li>Save as PDF if you do not have a printer.</li>
  </ul>
  <p><a class="button" href="../index.html">Back to the guide</a></p>
</section>
"""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Printable Trackers | {html.escape(SITE_TITLE)}</title>
<meta name="description" content="Printable study trackers, logs, and checklists for trade exam prep.">
<meta name="color-scheme" content="light dark">
<link rel="stylesheet" href="../assets/style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="../index.html">
      <span class="brand-mark" aria-hidden="true">TE</span>
      <span class="brand-text"><strong>{html.escape(SITE_TITLE)}</strong><small>Printable trackers</small></span>
    </a>
    <nav class="site-nav" aria-label="Main">
      <a href="../index.html">Home</a>
      <a href="../00-start-here.html">Start here</a>
      <a href="../02-study-plans.html">Study plans</a>
      <a href="../15-official-sources.html">Sources</a>
    </nav>
  </div>
</header>
<main id="main" class="wrap content standalone-content">
  {body}
</main>
<footer class="site-footer">
  <div class="wrap">
    <p>Created by <strong>Asdale Dynamics, LLC</strong>. Released under the MIT License. This is an educational study aid, not official code or exam advice.</p>
    <p><a href="../index.html">Guide home</a> &middot; <a href="../15-official-sources.html">Official sources</a></p>
  </div>
</footer>
</body>
</html>
"""


def build_404(chapters: list[dict[str, object]]) -> str:
    body = """
<section class="hero compact-hero">
  <p class="eyebrow">Not found</p>
  <h1>That page is not here.</h1>
  <p class="hero-lede">The chapter may have moved, or the link may be wrong. Start from the home page or jump to the study plans.</p>
  <p class="hero-actions">
    <a class="button button-primary" href="index.html">Go home</a>
    <a class="button" href="00-start-here.html">Start here</a>
    <a class="button button-ghost" href="02-study-plans.html">Study plans</a>
  </p>
</section>
"""
    return page_shell(
        title="Page not found",
        description="The page you requested could not be found.",
        body=body,
        chapters=chapters,
        show_title=False,
        standalone=True,
    )


def build_site(out_dir: Path | str | None = None) -> Path:
    out = Path(out_dir) if out_dir else SITE_DIR
    if out.exists():
        shutil.rmtree(out)
    out.mkdir(parents=True)

    chapters = load_chapters()
    if not chapters:
        raise RuntimeError("No Markdown chapters found in docs/")

    shutil.copytree(ASSETS_DIR, out / "assets")
    (out / "printables").mkdir()
    for source in sorted(PRINTABLES_DIR.glob("*.html")):
        shutil.copy2(source, out / "printables" / source.name)

    for index, chapter in enumerate(chapters):
        (out / f"{chapter['slug']}.html").write_text(
            build_chapter_page(chapter, index, chapters), encoding="utf-8"
        )

    (out / "index.html").write_text(build_index(chapters), encoding="utf-8")
    (out / "printables" / "index.html").write_text(
        build_printables_index(chapters), encoding="utf-8"
    )
    (out / "404.html").write_text(build_404(chapters), encoding="utf-8")

    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=None, help="Output directory (default: site/)")
    args = parser.parse_args()
    out = build_site(args.out)
    chapters = load_chapters()
    print(f"Built {len(chapters)} chapters and {len(PRINTABLES)} printables into {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
