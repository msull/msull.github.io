#!/usr/bin/env python3
"""Start a new post.

    ./new.py article "A longer piece of writing"
    ./new.py snippet "Python Enum Reference"
    ./new.py link "Streamlit Sortables" https://github.com/ohtaman/streamlit-sortables

Creates a dated Markdown file in the right folder and prints its path.
"""

import re
import sys
from datetime import datetime
from pathlib import Path

FOLDERS = {"article": "blog", "snippet": "snippets", "link": "links"}


def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[1] not in FOLDERS or (argv[1] == "link") != (len(argv) == 4):
        print(__doc__.strip(), file=sys.stderr)
        return 2

    kind, title = argv[1], argv[2]
    now = datetime.now()
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
    path = Path(__file__).parent / "content" / FOLDERS[kind] / f"{now:%Y%m%d}-{slug}.md"
    if path.exists():
        print(f"{path} already exists", file=sys.stderr)
        return 1

    lines = [f"Title: {title}", f"Date: {now:%Y-%m-%d %H:%M}", "Tags: "]
    if kind == "link":
        lines.append(f"Link: {argv[3]}")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n\n")
    print(path.relative_to(Path.cwd()) if path.is_relative_to(Path.cwd()) else path)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
