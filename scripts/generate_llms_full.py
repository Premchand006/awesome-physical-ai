#!/usr/bin/env python3
"""
generate_llms_full.py: build llms-full.txt from the pages linked in llms.txt.

llms.txt is the index. Every link in it that points to a Markdown page on the
site is copied in full, in the same order, up to the "## Optional" section.
Relative links become absolute and headings move down two levels.

Usage
-----
    python scripts/generate_llms_full.py            # write llms-full.txt
    python scripts/generate_llms_full.py --check    # exit 1 if it is stale
"""

import argparse
import pathlib
import posixpath
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "llms.txt"
OUT = ROOT / "llms-full.txt"
SITE = "https://premchand006.github.io/awesome-physical-ai/"
BLOB = "https://github.com/Premchand006/awesome-physical-ai/blob/main/"

# Markdown files that GitHub Pages does not publish.
NOT_ON_SITE = {"CONTRIBUTING.md", "CODE_OF_CONDUCT.md"}
# The root README opens with badges and ends with repo housekeeping; keep the middle.
README_START = "## What this guide covers"
README_END = "## Repository structure"

LINK = re.compile(r"(\]\()([^)\s]+)(\))")


def source_for(url):
    """Map a site URL to its Markdown file, or None if it has none."""
    path = url[len(SITE):]
    if path.endswith(".html"):
        return path[:-len(".html")] + ".md"
    if (ROOT / path / "index.html").exists():
        return None
    return posixpath.join(path, "README.md")


def absolute(target, page):
    """Turn a link found in `page` into an absolute URL."""
    if re.match(r"[a-z][a-z0-9+.-]*:", target, re.I):
        return target
    path, hash_, anchor = target.partition("#")
    full = posixpath.normpath(posixpath.join(posixpath.dirname(page), path)) if path else page
    if full.endswith(".md") and full not in NOT_ON_SITE:
        if posixpath.basename(full) == "README.md":
            parent = posixpath.dirname(full)
            url = SITE + (parent + "/" if parent else "")
        else:
            url = SITE + full[:-len(".md")] + ".html"
    elif full == "docs/picker":
        url = SITE + "docs/picker/"
    else:
        url = BLOB + full
    return url + hash_ + anchor


def page_body(page):
    """Return a page's Markdown without its H1, ready to embed."""
    text = (ROOT / page).read_text(encoding="utf-8")
    if page == "README.md":
        if README_START not in text or README_END not in text:
            raise SystemExit(f"README.md must contain '{README_START}' and '{README_END}'")
        text = README_START + text.split(README_START, 1)[1].split(README_END, 1)[0]
    text = re.sub(r"<!--.*?-->\n?", "", text, flags=re.S)
    out, fenced = [], False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            if line.startswith("# ") or line.strip() == "---":
                continue
            if re.match(r"#{2,4} ", line):
                line = "##" + line
            line = LINK.sub(lambda m: m[1] + absolute(m[2], page) + m[3], line)
        out.append(line)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def build():
    index = INDEX.read_text(encoding="utf-8").split("\n## Optional", 1)[0]
    head, *sections = re.split(r"^## ", index, flags=re.M)
    parts, count = [head.strip()], 0
    for section in sections:
        name, _, links = section.partition("\n")
        pages = []
        for title, url in re.findall(r"^- \[([^\]]+)\]\(([^)]+)\)", links, flags=re.M):
            page = source_for(url) if url.startswith(SITE) else None
            if page:
                pages.append(f"### {title}\n\nSource: {url}\n\n{page_body(page)}")
        if pages:
            parts.append(f"## {name.strip()}")
            parts.extend(pages)
            count += len(pages)
    return "\n\n".join(parts) + "\n", count


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true", help="exit 1 if llms-full.txt is stale")
    args = ap.parse_args()
    text, count = build()
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("Stale (run: python scripts/generate_llms_full.py): llms-full.txt")
            return 1
        print("llms-full.txt is up to date.")
        return 0
    OUT.write_bytes(text.encode("utf-8"))
    print(f"Wrote {OUT.name} ({count} pages, {len(text.splitlines())} lines).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
