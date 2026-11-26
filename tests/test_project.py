from __future__ import annotations

import hashlib
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_site  # noqa: E402

INCOMPLETE_MARKERS = [
    "TO" + "DO",
    "TB" + "D",
    "FIX" + "ME",
    "lorem" + " ipsum",
    "place" + "holder",
    "com" + "ing soon",
    "under " + "construction",
]


def words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


class ProjectFilesTest(unittest.TestCase):
    def test_required_files_exist(self) -> None:
        for name in ["idea.md", "README.md", "STATUS.md", "LICENSE", "Makefile"]:
            self.assertTrue((ROOT / name).is_file(), name)

    def test_license_exact_copyright(self) -> None:
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("MIT License", text)
        self.assertIn("Copyright (c) 2026 Asdale Dynamics, LLC", text)

    def test_readme_explains_usage_and_credit(self) -> None:
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertGreater(len(text.strip()), 0)
        self.assertIn("Asdale Dynamics, LLC", text)
        self.assertIn("tools/build_site.py", text)
        self.assertIn("unittest", text)
        self.assertTrue(
            any(phrase in text.lower() for phrase in ["start reading", "how to read", "how to use"])
        )

    def test_idea_has_demand_check_and_verdict(self) -> None:
        text = (ROOT / "idea.md").read_text(encoding="utf-8")
        for section in ["Problem:", "Who:", "Today:", "Alternatives:", "Why this wins:"]:
            self.assertIn(section, text)
        self.assertIn("VERDICT: BUILD", text)

    def test_docs_meet_content_floor(self) -> None:
        paths = sorted((ROOT / "docs").glob("*.md"))
        self.assertGreaterEqual(len(paths), 3)
        total = 0
        markers = 0
        for path in paths:
            text = path.read_text(encoding="utf-8")
            total += words(text)
            lowered = text.lower()
            for marker in INCOMPLETE_MARKERS:
                markers += lowered.count(marker.lower())
        self.assertGreaterEqual(total, 3000)
        self.assertLessEqual(markers, 3)

    def test_every_doc_has_front_matter(self) -> None:
        for path in sorted((ROOT / "docs").glob("*.md")):
            meta, body = build_site.parse_front_matter(path.read_text(encoding="utf-8"))
            self.assertIn("title", meta, path.name)
            self.assertIn("summary", meta, path.name)
            self.assertGreater(words(body), 250, path.name)

    def test_no_workflow_files(self) -> None:
        self.assertFalse((ROOT / ".github" / "workflows").exists())

    def test_printables_have_assets_and_credit(self) -> None:
        pages = sorted((ROOT / "printables").glob("*.html"))
        self.assertEqual(len(pages), 6)
        for page in pages:
            text = page.read_text(encoding="utf-8")
            self.assertIn("../assets/print.css", text, page.name)
            self.assertIn("../assets/printables.js", text, page.name)
            self.assertIn("Asdale Dynamics, LLC", text, page.name)


class MarkdownTest(unittest.TestCase):
    def test_markdown_conversion_basics(self) -> None:
        html, headings = build_site.markdown_to_html(
            "# Title\n\n"
            "## A section\n\n"
            "**bold** and [a link](01-test.md) and `code`.\n\n"
            "| A | B |\n|---|---|\n| 1 | 2 |\n\n"
            "- [ ] first task\n"
            "- [x] second task\n"
        )
        self.assertIn('<h1 id="title">', html)
        self.assertIn('<h2 id="a-section">', html)
        self.assertIn("<strong>bold</strong>", html)
        self.assertIn('href="01-test.html"', html)
        self.assertIn("<code>code</code>", html)
        self.assertIn("<table>", html)
        self.assertIn('type="checkbox"', html)
        self.assertGreaterEqual(len(headings), 2)

    def test_link_rewriting(self) -> None:
        self.assertEqual(build_site.rewrite_href("01-start.md"), "01-start.html")
        self.assertEqual(build_site.rewrite_href("01-start.md#part"), "01-start.html#part")
        self.assertEqual(
            build_site.rewrite_href("../printables/error-log.html"),
            "printables/error-log.html",
        )
        self.assertEqual(
            build_site.rewrite_href("https://example.com/a.md"),
            "https://example.com/a.md",
        )


class BuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.temp = tempfile.TemporaryDirectory()
        cls.out = Path(cls.temp.name) / "site"
        build_site.build_site(cls.out)
        cls.chapters = build_site.load_chapters()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.temp.cleanup()

    def test_build_creates_expected_pages(self) -> None:
        self.assertTrue((self.out / "index.html").is_file())
        self.assertTrue((self.out / "404.html").is_file())
        self.assertTrue((self.out / "printables" / "index.html").is_file())
        for chapter in self.chapters:
            self.assertTrue((self.out / f"{chapter['slug']}.html").is_file())
        for item in build_site.PRINTABLES:
            self.assertTrue((self.out / "printables" / f"{item['slug']}.html").is_file())

    def test_generated_pages_have_navigation_and_footer(self) -> None:
        page = (self.out / "00-start-here.html").read_text(encoding="utf-8")
        self.assertIn('class="site-header"', page)
        self.assertIn('class="sidebar"', page)
        self.assertIn("Asdale Dynamics, LLC", page)
        self.assertIn("MIT License", page)
        self.assertIn("On this page", page)
        self.assertIn("Chapter 1 of", page)
        self.assertEqual(page.count("<h1"), 1)

    def test_every_page_has_one_h1(self) -> None:
        for page in sorted(self.out.rglob("*.html")):
            text = page.read_text(encoding="utf-8")
            self.assertEqual(text.count("<h1"), 1, page.name)

    def test_generated_links_are_rewritten(self) -> None:
        page = (self.out / "00-start-here.html").read_text(encoding="utf-8")
        self.assertIn('href="01-shift-worker-study-system.html"', page)
        self.assertNotIn("01-shift-worker-study-system.md", page)
        checklist = (self.out / "07-checklists-and-trackers.html").read_text(encoding="utf-8")
        self.assertIn('href="printables/8-week-study-tracker.html"', checklist)
        self.assertNotIn("../printables/", checklist)

    def test_printables_and_assets_are_copied(self) -> None:
        for name in ["style.css", "app.js", "print.css", "printables.js"]:
            self.assertTrue((self.out / "assets" / name).is_file(), name)
        printable = (self.out / "printables" / "error-log.html").read_text(encoding="utf-8")
        self.assertIn("../assets/print.css", printable)
        self.assertIn("../assets/printables.js", printable)

    def test_no_raw_front_matter_or_markdown_links(self) -> None:
        for chapter in self.chapters:
            text = (self.out / f"{chapter['slug']}.html").read_text(encoding="utf-8")
            self.assertNotIn("---\ntitle:", text)
            self.assertNotIn("](", text)
            self.assertNotIn("```", text)

    def test_build_is_deterministic(self) -> None:
        with tempfile.TemporaryDirectory() as other_temp:
            other = Path(other_temp) / "site"
            build_site.build_site(other)
            first = self._hashes(self.out)
            second = self._hashes(other)
            self.assertEqual(first, second)

    @staticmethod
    def _hashes(root: Path) -> dict[str, str]:
        result: dict[str, str] = {}
        for path in sorted(root.rglob("*")):
            if path.is_file():
                result[str(path.relative_to(root))] = hashlib.sha256(
                    path.read_bytes()
                ).hexdigest()
        return result


class CheckScriptTest(unittest.TestCase):
    def test_check_script_passes(self) -> None:
        build_site.build_site()
        result = subprocess.run(
            [sys.executable, "tools/check_site.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            timeout=120,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("All checks passed.", result.stdout)


if __name__ == "__main__":
    unittest.main()
