#!/usr/bin/env python3
"""Generate a playable NYT Connections-style HTML page from a puzzle Markdown document.

The document must follow references/markdown-format.md (standalone or collection layout).
"""
import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "assets" / "connections-game.html"
HEADING = re.compile(r"^(#{1,2})\s+(?:Connections\s+)?Puzzle\s+(\d+)\s*$", re.IGNORECASE)
SEPARATOR = re.compile(r"^\|?[\s:|-]+\|?$")
LEVEL_BY_COLOUR = {"ffd966": 0, "93c47d": 1, "6fa8dc": 2, "8e7cc3": 3}


class SolutionTableParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows, self._row, self._cell, self._in_table = [], None, None, False

    def handle_starttag(self, tag, attrs):
        if tag == "table":
            self._in_table = True
        elif self._in_table and tag == "tr":
            self._row = []
        elif self._row is not None and tag == "td":
            style = dict(attrs).get("style") or ""
            match = re.search(r"background(?:-color)?\s*:\s*#?([0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b", style)
            self._cell = {"text": "", "colour": match.group(1).lower() if match else ""}

    def handle_endtag(self, tag):
        if tag == "td" and self._cell is not None:
            self._cell["text"] = " ".join(self._cell["text"].split())
            self._row.append(self._cell)
            self._cell = None
        elif tag == "tr" and self._row is not None:
            self.rows.append(self._row)
            self._row = None
        elif tag == "table":
            self._in_table = False

    def handle_data(self, data):
        if self._cell is not None:
            self._cell["text"] += data


def split_puzzles(text):
    lines = text.splitlines()
    starts = [(i, int(m.group(2))) for i, line in enumerate(lines) if (m := HEADING.match(line.strip()))]
    sections = {}
    for idx, (start, number) in enumerate(starts):
        end = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        if number in sections:
            raise ValueError(f"Puzzle {number} appears more than once")
        sections[number] = "\n".join(lines[start + 1:end])
    return sections


def parse_grid(section):
    words = []
    for line in section.split("<table", 1)[0].splitlines():
        line = line.strip()
        if not line.startswith("|") or SEPARATOR.match(line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if any(cells):
            words.extend(cells)
    return words


def parse_puzzle(section, number):
    grid = parse_grid(section)
    parser = SolutionTableParser()
    parser.feed(section)
    rows = [r for r in parser.rows if r]
    errors = []
    if len(grid) != 16 or any(not w for w in grid):
        errors.append(f"grid must contain 16 words in a 4 x 4 table, found {len(grid)}")
    if len(rows) != 4 or any(len(r) != 5 for r in rows):
        errors.append("solution table must have 4 rows of 4 word cells plus a category cell")
    if errors:
        raise ValueError(f"Puzzle {number}: " + "; ".join(errors))

    groups = []
    for index, row in enumerate(rows):
        level = LEVEL_BY_COLOUR.get(row[0]["colour"], index)
        groups.append({"level": level, "category": row[4]["text"], "words": [c["text"] for c in row[:4]]})

    solution_words = [w for g in groups for w in g["words"]]
    if len(set(grid)) != 16:
        errors.append("grid words must be unique")
    if set(grid) != set(solution_words) or len(set(solution_words)) != 16:
        missing = sorted(set(solution_words) - set(grid))
        extra = sorted(set(grid) - set(solution_words))
        errors.append(f"grid and solution words differ (missing from grid: {missing}; not in solution: {extra})")
    if sorted(g["level"] for g in groups) != [0, 1, 2, 3]:
        errors.append("solution rows must use the four distinct group colours")
    if any(not g["category"] for g in groups):
        errors.append("every solution row needs a category label")
    if errors:
        raise ValueError(f"Puzzle {number}: " + "; ".join(errors))
    return {"title": f"Connections Puzzle {number}", "grid": grid, "groups": sorted(groups, key=lambda g: g["level"])}


def render(puzzle):
    data = json.dumps(puzzle, ensure_ascii=False).replace("<", "\\u003c")
    page = TEMPLATE.read_text(encoding="utf-8")
    return page.replace("__TITLE__", html.escape(puzzle["title"])).replace("__PUZZLE_JSON__", data)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("markdown", type=Path, help="puzzle Markdown document")
    ap.add_argument("--puzzle", "-p", type=int, help="puzzle number (required if the document holds several)")
    ap.add_argument("--output", "-o", type=Path, help="output HTML path (default: <doc>-puzzle-N.html beside the document)")
    args = ap.parse_args()

    try:
        sections = split_puzzles(args.markdown.read_text(encoding="utf-8"))
        if not sections:
            raise ValueError("no '# Connections Puzzle N' or '## Puzzle N' heading found")
        if args.puzzle is None:
            if len(sections) > 1:
                raise ValueError(f"document holds puzzles {sorted(sections)}; choose one with --puzzle")
            number = next(iter(sections))
        elif args.puzzle in sections:
            number = args.puzzle
        else:
            raise ValueError(f"puzzle {args.puzzle} not found; available: {sorted(sections)}")
        puzzle = parse_puzzle(sections[number], number)
    except (OSError, ValueError) as exc:
        sys.exit(f"error: {exc}")

    out = args.output or args.markdown.with_name(f"{args.markdown.stem}-puzzle-{number}.html")
    out.write_text(render(puzzle), encoding="utf-8")
    print(out)


if __name__ == "__main__":
    main()
