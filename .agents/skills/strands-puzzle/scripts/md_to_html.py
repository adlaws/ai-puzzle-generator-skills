#!/usr/bin/env python3
"""Generate a playable NYT Strands-style HTML page from a puzzle Markdown document.

The document must follow references/markdown-format.md (standalone or collection layout).
"""
import argparse
import html
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strands import load, split_puzzles, to_json  # noqa: E402

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "strands-game.html"


def render(puzzle):
    data = json.dumps(to_json(puzzle), ensure_ascii=False).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8")
    return page.replace("__TITLE__", html.escape(puzzle["title"])).replace("__PUZZLE_JSON__", data)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("markdown", type=Path, help="puzzle Markdown document")
    ap.add_argument("--puzzle", "-p", type=int, help="puzzle number (required if the document holds several)")
    ap.add_argument("--output", "-o", type=Path, help="output HTML path (default: <doc>-puzzle-N.html beside the document)")
    args = ap.parse_args()

    try:
        text = args.markdown.read_text(encoding="utf-8")
        numbers = sorted(split_puzzles(text))
        if args.puzzle is None and len(numbers) > 1:
            raise ValueError(f"document holds puzzles {numbers}; choose one with --puzzle")
        puzzle = load(text, [args.puzzle] if args.puzzle is not None else None)[0]
    except (OSError, ValueError) as exc:
        sys.exit(f"error: {exc}")

    out = args.output or args.markdown.with_name(f"{args.markdown.stem}-puzzle-{puzzle['number']}.html")
    out.write_text(render(puzzle), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
