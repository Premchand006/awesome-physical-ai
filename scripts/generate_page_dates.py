#!/usr/bin/env python3
"""
generate_page_dates.py: write _data/page_dates.json from git history.

GitHub Pages cannot read git dates itself, so the layout, the structured data
and sitemap.xml read them from this file. "created" is the date of the first
commit that touched the file and "modified" the date of the last one.

Usage
-----
    python scripts/generate_page_dates.py
"""

import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "_data" / "page_dates.json"
EXTRA = {"docs/picker/index.html", "data/hardware.yaml"}


def git(*args):
    return subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=ROOT,
                          check=True, capture_output=True, encoding="utf-8").stdout


def main():
    if git("rev-parse", "--is-shallow-repository").strip() == "true":
        raise SystemExit("Shallow clone: dates would be wrong. Fetch the full history first.")
    tracked = {f for f in git("ls-files").splitlines()
               if f in EXTRA or (f.endswith(".md") and not f.startswith("."))}
    dates, day = {}, None
    # Newest commit first, so the first date seen is "modified" and the last is "created".
    for line in git("log", "--format=@%cs", "--name-only").splitlines():
        if line.startswith("@"):
            day = line[1:]
        elif line in tracked:
            dates.setdefault(line, {"modified": day})["created"] = day
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_bytes((json.dumps(dates, indent=2, sort_keys=True) + "\n").encode("utf-8"))
    print(f"Wrote {OUT.relative_to(ROOT).as_posix()} ({len(dates)} files).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
