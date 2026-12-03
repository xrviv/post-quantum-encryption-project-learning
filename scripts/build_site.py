#!/usr/bin/env python3
"""Render the course's Markdown sources into a static GitHub Pages site."""

from html import escape
from pathlib import Path
import re

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parent.parent
TITLE = "Post Quantum Encryption Project Learning"
REPOSITORY = "https://github.com/xrviv/post-quantum-encryption-project-learning"
PAGES = [
    (ROOT / "docs/index.md", "index.html", "Home"),
    (ROOT / "docs/lessons/lesson-01.md", "lesson-01.html", "Lesson 1"),
    (ROOT / "docs/post-quantum-reality-check.md", "post-quantum-reality-check.html", "Post-Quantum Reality Check"),
    (ROOT / "COURSE_OUTLINE.md", "course-outline.html", "Course outline"),
    (ROOT / "POST_QUANTUM_LESSON_PLAN.md", "lesson-plan.html", "Lesson plan"),
    (ROOT / "resources/README.md", "references.html", "References"),
]
TARGETS = {source.resolve(): output for source, output, _ in PAGES}


def render(source):
    """Render trusted project Markdown and map source links to site pages."""
    markdown = source.read_text(encoding="utf-8")

    def site_link(match):
        target = match.group(1)
        if "://" in target or target.startswith(("#", "mailto:")):
            return match.group(0)
        path, separator, fragment = target.partition("#")
        destination = (source.parent / path).resolve()
        if destination not in TARGETS:
            raise ValueError(f"Unmapped site link in {source.name}: {target}")
        return "](" + TARGETS[destination] + (separator + fragment if separator else "") + ")"

    markdown = re.sub(r"\]\(([^)]+)\)", site_link, markdown)
    return MarkdownIt("commonmark", {"html": False}).enable("table").render(markdown)


def main():
    for source, output, label in PAGES:
        navigation = "".join(
            f'<a href="{filename}"'
            + (' aria-current="page"' if filename == output else "")
            + f">{escape(name)}</a>"
            for _, filename, name in PAGES
        )
        page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="A practical learning path from lattice math to an encrypted vault and post-quantum key establishment.">
  <meta name="color-scheme" content="light">
  <title>{escape(label)} · {TITLE}</title>
  <link rel="stylesheet" href="assets/style.css">
</head>
<body>
  <a class="skip" href="#content">Skip to content</a>
  <header>
    <div class="header-inner">
      <a class="brand" href="index.html">{TITLE}</a>
      <a class="repo" href="{REPOSITORY}">View on GitHub <span aria-hidden="true">↗</span></a>
    </div>
  </header>
  <div class="layout">
    <aside aria-label="Course navigation">
      <p class="eyebrow">Learn by building</p>
      <nav>{navigation}</nav>
      <p class="sidebar-note">7 parts · 12 modules<br>Python · practical cryptography</p>
      <span class="status">Course draft</span>
    </aside>
    <main id="content">
      <article>{render(source)}</article>
      <footer>Educational prototype · fictional data only.<br>Built in the open. <a href="{REPOSITORY}">Browse the project</a>.</footer>
    </main>
  </div>
</body>
</html>
'''
        (ROOT / "docs" / output).write_text(page, encoding="utf-8")
    print(f"Built {len(PAGES)} static pages in docs/.")


if __name__ == "__main__":
    main()
