"""Shared parsing, validation and solving for Strands-style puzzle documents.

See references/markdown-format.md for the document layout.
"""
import re

HEADING = re.compile(r"^(#{1,2})\s+(?:Strands\s+)?Puzzle\s+(\d+)\s*$", re.IGNORECASE)
SOLUTION_HEADING = re.compile(r"^#{2,3}\s+Solution\s*$", re.IGNORECASE)
THEME = re.compile(r"^\*\*Theme:?\*\*:?\s*(.+?)\s*$", re.IGNORECASE)
SEPARATOR = re.compile(r"^\|?[\s:|-]+\|?$")
COORD = re.compile(r"\(\s*(\d+)\s*,\s*(\d+)\s*\)")

SPANGRAM_COLOUR = "#F8CD05"
# Distinct pastels for theme words in the Markdown solution; touching words never share one.
WORD_COLOURS = ["#AEDFEE", "#B8E0A8", "#F7C6D9", "#D3C4F0", "#FFD3A6", "#A8DCD1", "#E5D5B8", "#C9D3F7",
                "#F2B8B0", "#D9E8A0"]


class PuzzleError(ValueError):
    pass


def split_puzzles(text):
    """Return {number: section_text} for every '# Strands Puzzle N' / '## Puzzle N' heading."""
    lines = text.splitlines()
    starts = [(i, int(m.group(2))) for i, line in enumerate(lines) if (m := HEADING.match(line.strip()))]
    sections = {}
    for idx, (start, number) in enumerate(starts):
        end = starts[idx + 1][0] if idx + 1 < len(starts) else len(lines)
        if number in sections:
            raise PuzzleError(f"Puzzle {number} appears more than once")
        sections[number] = "\n".join(lines[start + 1:end])
    return sections


def _pipe_rows(lines):
    rows = []
    for line in lines:
        line = line.strip()
        if not line.startswith("|") or SEPARATOR.match(line):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if any(cells):
            rows.append(cells)
    return rows


def parse_section(section, number):
    """Parse one puzzle section into a raw puzzle dict (not yet validated)."""
    lines = section.splitlines()
    split_at = next((i for i, l in enumerate(lines) if SOLUTION_HEADING.match(l.strip())), None)
    if split_at is None:
        raise PuzzleError(f"Puzzle {number}: no 'Solution' heading found")
    theme = next((m.group(1) for l in lines[:split_at] if (m := THEME.match(l.strip()))), "")
    grid = ["".join(r).upper() for r in _pipe_rows(lines[:split_at])]
    answers = []
    for row in _pipe_rows(lines[split_at:]):
        if len(row) < 3 or not COORD.search(row[-1]):
            continue
        path = [(int(r), int(c)) for r, c in COORD.findall(row[-1])]
        answers.append({"word": re.sub(r"[^A-Za-z]", "", row[-3]).upper(),
                        "spangram": "spangram" in row[-2].lower(), "path": path})
    return {"number": number, "title": f"Strands Puzzle {number}", "theme": theme, "grid": grid, "answers": answers}


def adjacent(a, b):
    return a != b and abs(a[0] - b[0]) <= 1 and abs(a[1] - b[1]) <= 1


def edges(path):
    return {frozenset(pair) for pair in zip(path, path[1:])}


def crossing(a, b, existing):
    """True if the step a->b is diagonal and the other diagonal of its 2x2 square is in `existing`."""
    if a[0] == b[0] or a[1] == b[1]:
        return False
    return frozenset({(a[0], b[1]), (b[0], a[1])}) in existing


def crossings(paths):
    """Return [(word, step, other_word)] for diagonal connectors that cross another connector."""
    owner = {e: w for w, p in paths.items() for e in edges(p)}
    found, seen = [], set()
    for w, p in paths.items():
        for a, b in zip(p, p[1:]):
            other_edge = frozenset({(a[0], b[1]), (b[0], a[1])})
            if crossing(a, b, owner) and other_edge not in seen:
                seen.add(frozenset({a, b}))
                found.append((w, (a, b), owner[other_edge]))
    return found


def spangram_direction(path, rows, cols):
    (r1, c1), (r2, c2) = path[0], path[-1]
    dirs = []
    if {r1, r2} == {1, rows}:
        dirs.append("top to bottom" if r1 == 1 else "bottom to top")
    if {c1, c2} == {1, cols}:
        dirs.append("left to right" if c1 == 1 else "right to left")
    return dirs


def validate(p):
    """Raise PuzzleError listing every rule the puzzle breaks; return the puzzle on success."""
    n, errors = p["number"], []
    grid = p["grid"]
    rows, cols = len(grid), len(grid[0]) if grid else 0
    if not p["theme"]:
        errors.append("missing '**Theme:** ...' line")
    if not grid or any(len(r) != cols for r in grid):
        errors.append(f"grid must be a rectangular table of single letters, got row lengths {[len(r) for r in grid]}")
        raise PuzzleError(f"Puzzle {n}: " + "; ".join(errors))
    if any(not ("A" <= ch <= "Z") for r in grid for ch in r):
        errors.append("grid cells must each hold one letter A-Z")
    if (rows, cols) not in ((8, 6), (6, 8)):
        errors.append(f"grid is {rows} x {cols}; expected 8 rows x 6 columns (or 6 x 8 when requested)")

    owner = {}
    for a in p["answers"]:
        w, path = a["word"], a["path"]
        if len(w) < 4:
            errors.append(f"{w}: answers need at least 4 letters")
        if len(path) != len(w):
            errors.append(f"{w}: {len(w)} letters but {len(path)} coordinates")
        for i, (r, c) in enumerate(path):
            if not (1 <= r <= rows and 1 <= c <= cols):
                errors.append(f"{w}: ({r},{c}) is off the grid")
                continue
            if i < len(w) and grid[r - 1][c - 1] != w[i]:
                errors.append(f"{w}: letter {i + 1} should be {w[i]} but ({r},{c}) holds {grid[r - 1][c - 1]}")
            if i and not adjacent(path[i - 1], (r, c)):
                errors.append(f"{w}: ({path[i - 1][0]},{path[i - 1][1]}) -> ({r},{c}) is not an adjacent step")
            if (r, c) in owner:
                errors.append(f"{w}: ({r},{c}) is already used by {owner[(r, c)]}")
            else:
                owner[(r, c)] = w
    unused = [(r, c) for r in range(1, rows + 1) for c in range(1, cols + 1) if (r, c) not in owner]
    if unused:
        errors.append(f"{len(unused)} cell(s) not in any answer: {unused}")
    if not errors:
        for w, (a, b), other in crossings({x["word"]: x["path"] for x in p["answers"]}):
            errors.append(f"{w}: connector ({a[0]},{a[1]})-({b[0]},{b[1]}) crosses "
                          f"{'itself' if other == w else other}; connectors may not cross")
    words = [a["word"] for a in p["answers"]]
    if len(set(words)) != len(words):
        errors.append("answers must be unique")
    spans = [a for a in p["answers"] if a["spangram"]]
    if len(spans) != 1:
        errors.append(f"exactly one answer must have role 'Spangram', found {len(spans)}")
    elif spans[0]["path"] and not spangram_direction(spans[0]["path"], rows, cols):
        errors.append(f"spangram {spans[0]['word']} must start and end on opposite edges of the grid")
    if errors:
        raise PuzzleError(f"Puzzle {n}: " + "; ".join(errors))
    p["answers"].sort(key=lambda a: not a["spangram"])
    return p


def traces(grid, word):
    """Every path (list of 1-indexed coords) that spells word in grid."""
    rows, cols, out = len(grid), len(grid[0]), []

    def walk(path):
        if len(path) == len(word):
            out.append(list(path))
            return
        r, c = path[-1]
        for dr in (-1, 0, 1):
            for dc in (-1, 0, 1):
                nxt = (r + dr, c + dc)
                if (dr or dc) and 1 <= nxt[0] <= rows and 1 <= nxt[1] <= cols and nxt not in path \
                        and grid[nxt[0] - 1][nxt[1] - 1] == word[len(path)]:
                    path.append(nxt)
                    walk(path)
                    path.pop()

    for r in range(1, rows + 1):
        for c in range(1, cols + 1):
            if grid[r - 1][c - 1] == word[0]:
                walk([(r, c)])
    return out


def tilings(grid, words, fixed=None, limit=2):
    """Find up to `limit` ways to cover every cell exactly once with traces of `words`.

    `fixed` maps a word to a required path. Returns a list of {word: path} dicts.
    """
    fixed = fixed or {}
    options = {}
    for w in words:
        # Traces with the same connectors are equivalent; self-crossing traces are never valid.
        options[w] = [fixed[w]] if w in fixed else list({frozenset(edges(t)): t for t in traces(grid, w)
                                                         if not crossings({w: t})}.values())
    total = len(grid) * len(grid[0])
    found = []

    def fits(t, used, links):
        return used.isdisjoint(t) and not any(crossing(a, b, links) for a, b in zip(t, t[1:]))

    def search(remaining, used, links, chosen):
        if len(found) >= limit:
            return
        if not remaining:
            if len(used) == total:
                found.append(dict(chosen))
            return
        # Most-constrained word first.
        best = min(remaining, key=lambda w: sum(1 for t in options[w] if fits(t, used, links)))
        for t in options[best]:
            if fits(t, used, links):
                chosen[best] = t
                search([w for w in remaining if w != best], used | set(t), links | edges(t), chosen)
                del chosen[best]

    search(list(words), frozenset(), frozenset(), {})
    return found


def word_colours(answers):
    """Assign Markdown colours so answers whose paths touch get different colours."""
    colours = []
    for i, a in enumerate(answers):
        if a["spangram"]:
            colours.append(SPANGRAM_COLOUR)
            continue
        near = {colours[j] for j in range(i) if any(adjacent(x, y) for x in a["path"] for y in answers[j]["path"])}
        colours.append(next((c for c in WORD_COLOURS if c not in near), WORD_COLOURS[i % len(WORD_COLOURS)]))
    return colours


def load(markdown_text, selection=None):
    """Parse and validate puzzles from a document; selection is a list of numbers (default: all)."""
    sections = split_puzzles(markdown_text)
    if not sections:
        raise PuzzleError("no '# Strands Puzzle N' or '## Puzzle N' heading found")
    numbers = selection or sorted(sections)
    missing = [x for x in numbers if x not in sections]
    if missing:
        raise PuzzleError(f"puzzles {missing} not found; available: {sorted(sections)}")
    return [validate(parse_section(sections[x], x)) for x in numbers]


def to_json(p):
    """Compact puzzle data for the HTML templates (0-indexed cells)."""
    return {
        "title": p["title"], "theme": p["theme"], "grid": p["grid"],
        "answers": [{"word": a["word"], "spangram": a["spangram"], "path": [[r - 1, c - 1] for r, c in a["path"]]}
                    for a in p["answers"]],
    }
