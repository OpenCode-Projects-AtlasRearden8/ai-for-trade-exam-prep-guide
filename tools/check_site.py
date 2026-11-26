#!/usr/bin/env python3
"""Check the project files and the generated site.

Run after the build:

    python3 tools/check_site.py

The checker is intentionally conservative. It verifies the project's
required files, content size, source links, generated pages, and basic
safety rules. It exits non-zero if a check fails.
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_site  # noqa: E402

DOCS = ROOT / "docs"
SITE = ROOT / "site"

INCOMPLETE_MARKERS = [
    "TO" + "DO",
    "TB" + "D",
    "FIX" + "ME",
    "lorem" + " ipsum",
    "place" + "holder",
    "com" + "ing soon",
    "under " + "construction",
]

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN (?:RSA|OPENSSH|EC|DSA) PRIVATE KEY-----"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
]

TEXT_SUFFIXES = {".md", ".html", ".css", ".js", ".py", ".txt", ".json", ".yml", ".yaml"}
SKIP_DIRS = {".git", "__pycache__", "site"}


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[str] = []
        self.assets: list[str] = []
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {key: value for key, value in attrs}
        if "id" in data and data["id"]:
            self.ids.add(data["id"])
        if tag == "a" and data.get("href"):
            self.links.append(data["href"])
        if tag in {"link", "script"}:
            ref = data.get("href") or data.get("src")
            if ref:
                self.assets.append(ref)


def check(condition: bool, label: str, errors: list[str], detail: str = "") -> None:
    if condition:
        print(f"PASS  {label}")
    else:
        message = f"{label}: {detail}" if detail else label
        errors.append(message)
        print(f"FAIL  {message}")


def word_count(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def main() -> int:
    errors: list[str] = []
    print("Trade Exam Prep project check")
    print("=" * 32)

    required = ["idea.md", "README.md", "STATUS.md", "LICENSE", "Makefile"]
    for name in required:
        check((ROOT / name).is_file(), f"required file {name}", errors)

    license_text = (ROOT / "LICENSE").read_text(encoding="utf-8") if (ROOT / "LICENSE").is_file() else ""
    exact_copyright = "Copyright (c) 2026 Asdale Dynamics, LLC"
    check(exact_copyright in license_text, "LICENSE exact copyright line", errors)
    check("MIT License" in license_text, "LICENSE is MIT", errors)

    readme = (ROOT / "README.md").read_text(encoding="utf-8") if (ROOT / "README.md").is_file() else ""
    check(len(readme.strip()) > 0, "README is not empty", errors)
    check("Asdale Dynamics, LLC" in readme, "README credits Asdale Dynamics, LLC", errors)
    check(
        any(phrase in readme.lower() for phrase in ["start reading", "how to read", "how to use"]),
        "README explains how to read or use the guide",
        errors,
    )
    check("tools/build_site.py" in readme, "README includes build command", errors)

    idea = (ROOT / "idea.md").read_text(encoding="utf-8") if (ROOT / "idea.md").is_file() else ""
    check("VERDICT: BUILD" in idea, "idea.md records a BUILD verdict", errors)
    for section in ["Problem:", "Who:", "Today:", "Alternatives:", "Why this wins:"]:
        check(section in idea, f"idea.md includes {section}", errors)

    doc_paths = sorted(DOCS.glob("*.md"))
    check(len(doc_paths) >= 3, "at least three Markdown chapters", errors, f"found {len(doc_paths)}")

    total_words = 0
    marker_count = 0
    marker_locations: list[str] = []
    for path in doc_paths:
        text = path.read_text(encoding="utf-8")
        total_words += word_count(text)
        lowered = text.lower()
        for marker in INCOMPLETE_MARKERS:
            count = lowered.count(marker.lower())
            if count:
                marker_count += count
                marker_locations.append(f"{path.name}: {marker}")

    check(total_words >= 3000, "docs contain at least 3,000 words", errors, f"found {total_words}")
    check(marker_count <= 3, "docs contain at most 3 incomplete-content markers", errors, f"found {marker_count}")

    chapters = build_site.load_chapters()
    check(len(chapters) == len(doc_paths), "all docs load as chapters", errors)
    missing_meta = [
        chapter["slug"]
        for chapter in chapters
        if not chapter["title"] or not chapter["summary"]
    ]
    check(not missing_meta, "every chapter has a title and summary", errors, ", ".join(missing_meta))
    short_chapters = [
        chapter["slug"] for chapter in chapters if word_count(str(chapter["body"])) < 250
    ]
    check(not short_chapters, "every chapter has substantive body text", errors, ", ".join(short_chapters))

    check(SITE.is_dir(), "site/ exists (run the build first)", errors)
    if SITE.is_dir():
        check((SITE / "index.html").is_file(), "site/index.html exists", errors)
        for chapter in chapters:
            page = SITE / f"{chapter['slug']}.html"
            check(page.is_file(), f"generated page {page.name}", errors)
        for item in build_site.PRINTABLES:
            page = SITE / "printables" / f"{item['slug']}.html"
            check(page.is_file(), f"printable page {page.name}", errors)
        check((SITE / "printables" / "index.html").is_file(), "printable index exists", errors)
        check((SITE / "assets" / "style.css").is_file(), "site stylesheet copied", errors)
        check((SITE / "assets" / "app.js").is_file(), "site script copied", errors)
        check((SITE / "assets" / "print.css").is_file(), "print stylesheet copied", errors)
        check((SITE / "assets" / "printables.js").is_file(), "printable script copied", errors)

        pages = sorted(SITE.rglob("*.html"))
        link_errors: list[str] = []
        asset_errors: list[str] = []
        anchor_errors: list[str] = []
        external_links = 0
        ids_by_page: dict[Path, set[str]] = {}

        for page in pages:
            collector = LinkCollector()
            collector.feed(page.read_text(encoding="utf-8"))
            ids_by_page[page] = collector.ids
            for ref in collector.assets:
                if ref.startswith(("http://", "https://", "//", "data:")):
                    continue
                target = (page.parent / ref).resolve()
                if not target.exists():
                    asset_errors.append(f"{page.relative_to(SITE)} -> {ref}")
            for href in collector.links:
                if href.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                    external_links += 1
                    continue
                if href.startswith("#"):
                    if href[1:] and href[1:] not in collector.ids:
                        anchor_errors.append(f"{page.relative_to(SITE)} -> {href}")
                    continue
                path_part, _, anchor = href.partition("#")
                target = (page.parent / path_part).resolve()
                if not target.exists():
                    link_errors.append(f"{page.relative_to(SITE)} -> {href}")
                    continue
                if anchor and target.suffix == ".html":
                    target_ids = ids_by_page.get(target)
                    if target_ids is None:
                        target_ids = LinkCollector()
                        target_ids.feed(target.read_text(encoding="utf-8"))
                        target_ids = target_ids.ids
                    if anchor not in target_ids:
                        anchor_errors.append(f"{page.relative_to(SITE)} -> {href}")

        check(not link_errors, "internal page links resolve", errors, "; ".join(link_errors[:5]))
        check(not asset_errors, "asset links resolve", errors, "; ".join(asset_errors[:5]))
        check(not anchor_errors, "internal anchors resolve", errors, "; ".join(anchor_errors[:5]))
        print(f"INFO  {len(pages)} HTML pages, {external_links} external links skipped")

        check(
            (SITE / "404.html").is_file() and "Page not found" in (SITE / "404.html").read_text(encoding="utf-8"),
            "404 page exists",
            errors,
        )

    workflows = ROOT / ".github" / "workflows"
    check(not workflows.exists(), "no .github/workflows files", errors)

    secret_hits: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(ROOT).parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for pattern in SECRET_PATTERNS:
            if pattern.search(text):
                secret_hits.append(str(path.relative_to(ROOT)))
    check(not secret_hits, "no obvious secret patterns", errors, ", ".join(secret_hits))

    print("=" * 32)
    print(f"Docs: {len(doc_paths)} | Words: {total_words} | Markers: {marker_count}")
    if marker_locations:
        for location in marker_locations:
            print(f"INFO  marker: {location}")
    if errors:
        print(f"FAILED: {len(errors)} check(s)")
        for error in errors:
            print(f"  - {error}")
        return 1
    print("All checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
