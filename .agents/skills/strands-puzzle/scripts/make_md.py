#!/usr/bin/env python3
"""Build, append or check Strands-style puzzle Markdown documents.

  make_md.py spec.json -o strands-puzzle-1.md     write a standalone puzzle document
  make_md.py spec.json --append puzzles.md        append to (or start) a puzzle collection
  make_md.py --check puzzles.md                   validate every puzzle in a document

spec.json: {"theme": "...", "grid": ["ROW1", ...], "spangram": "WORD", "words": ["WORD", ...],
            "paths": {"WORD": [[row, col], ...]}}   ("paths" is optional, 1-indexed, per word)
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strands import (HEADING, PuzzleError, load, spangram_direction, tilings, traces,  # noqa: E402
                     validate, word_colours)

COLLECTION_TITLE = "# Strands Puzzles"


def from_spec(spec, number):
    grid = [re.sub(r"\s", "", r).upper() for r in spec["grid"]]
    span = spec["spangram"].replace(" ", "").upper()
    words = [span] + [w.replace(" ", "").upper() for w in spec["words"] if w.replace(" ", "").upper() != span]
    fixed = {k.replace(" ", "").upper(): [tuple(x) for x in v] for k, v in (spec.get("paths") or {}).items()}
    if not grid or any(len(r) != len(grid[0]) for r in grid):
        raise PuzzleError("grid rows must all be the same length")
    unknown = sorted(set(fixed) - set(words))
    if unknown:
        raise PuzzleError(f"paths given for words not in the answer list: {unknown}")
    if any(len(w) < 4 for w in words):
        raise PuzzleError(f"answers need at least 4 letters: {[w for w in words if len(w) < 4]}")
    letters = sum(map(len, words))
    if letters != len(grid) * len(grid[0]):
        raise PuzzleError(f"answers total {letters} letters but the grid has {len(grid) * len(grid[0])} cells")
    if not all(w in fixed for w in words):
        found = tilings(grid, words, fixed, limit=1)
        if not found:
            raise PuzzleError("no arrangement of the answers covers every cell exactly once; check the grid "
                              "letters and any fixed paths")
        fixed = {**found[0], **fixed}
    p = {"number": number, "title": f"Strands Puzzle {number}", "theme": spec["theme"].strip(), "grid": grid,
         "answers": [{"word": w, "spangram": w == span, "path": fixed[w]} for w in words]}
    return validate(p)


def analyse(p):
    """Return warnings about alternative solutions and ambiguous traces."""
    grid, words = p["grid"], [a["word"] for a in p["answers"]]
    warnings = []
    intended = {a["word"]: set(a["path"]) for a in p["answers"]}
    alt = [t for t in tilings(grid, words, limit=3) if any(set(t[w]) != intended[w] for w in words)]
    if alt:
        diff = sorted(w for w in words if set(alt[0][w]) != intended[w])
        warnings.append(f"another complete solution exists (differs for {', '.join(diff)}); players tracing it "
                        "would be rejected - change letters or words so the solution is unique")
    for a in p["answers"]:
        cells = {frozenset(t) for t in traces(grid, a["word"])}
        if len(cells) > 1:
            warnings.append(f"{a['word']} can be traced over {len(cells)} different sets of cells (decoys); only "
                            "the intended one is accepted")
    return warnings


def theme_count(p):
    n = sum(1 for a in p["answers"] if not a["spangram"])
    return f"{n} theme word{'' if n == 1 else 's'} + spangram"


def render(p, collection=False):
    rows, cols = len(p["grid"]), len(p["grid"][0])
    h_puzzle, h_solution = ("## Puzzle", "### Solution") if collection else ("# Strands Puzzle", "## Solution")
    out = [f"{h_puzzle} {p['number']}", "", f"**Theme:** {p['theme']}", "",
           "|" + " |" * cols, "|" + ":-:|" * cols]
    out += ["| " + " | ".join(r) + " |" for r in p["grid"]]
    out += ["", f"<sub>{theme_count(p)}</sub>"]
    colours = word_colours(p["answers"])
    cell_colour = {cell: colours[i] for i, a in enumerate(p["answers"]) for cell in a["path"]}
    out += ["", h_solution, "", "<details>", "<summary>Show solution</summary>", "", "<table>"]
    for r in range(1, rows + 1):
        tds = "".join(f'<td align="center" style="background:{cell_colour[(r, c)]};color:#000"><b>'
                      f'{p["grid"][r - 1][c - 1]}</b></td>' for c in range(1, cols + 1))
        out.append(f"<tr>{tds}</tr>")
    out += ["</table>", "", "| | Answer | Role | Path |", "|:-:|---|---|---|"]
    for a, colour in zip(p["answers"], colours):
        role = ("Spangram (" + " / ".join(spangram_direction(a["path"], rows, cols)) + ")") if a["spangram"] \
            else "Theme word"
        path = " ".join(f"({r},{c})" for r, c in a["path"])
        out.append(f'| <span style="background:{colour}">&emsp;&emsp;</span> | {a["word"]} | {role} | {path} |')
    out += ["", "</details>", ""]
    return "\n".join(out)


def report(p, warnings):
    print(f"Puzzle {p['number']}: OK - {len(p['answers'])} answers, {len(p['grid'])} x {len(p['grid'][0])} grid, "
          f"spangram {next(a['word'] for a in p['answers'] if a['spangram'])}")
    for w in warnings:
        print(f"  {'NOTE' if 'traced over' in w else 'WARNING'}: {w}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], epilog=__doc__.split("\n", 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec", nargs="?", type=Path, help="puzzle spec JSON")
    ap.add_argument("-o", "--output", type=Path, help="standalone Markdown output path")
    ap.add_argument("--number", "-n", type=int, default=1, help="puzzle number for standalone output (default 1)")
    ap.add_argument("--append", "-a", type=Path, help="collection document to append to (created if missing)")
    ap.add_argument("--check", "-c", type=Path, help="validate an existing document instead of building one")
    args = ap.parse_args()

    try:
        if args.check:
            puzzles = load(args.check.read_text(encoding="utf-8"))
            for p in puzzles:
                report(p, analyse(p))
            return
        if not args.spec or bool(args.output) == bool(args.append):
            ap.error("give a spec plus exactly one of -o or --append (or use --check)")
        spec = json.loads(args.spec.read_text(encoding="utf-8"))

        if args.append:
            text = args.append.read_text(encoding="utf-8") if args.append.exists() else ""
            numbers = [int(m.group(2)) for line in text.splitlines() if (m := HEADING.match(line.strip()))]
            if any(line.strip().lower().startswith("# strands puzzle ") for line in text.splitlines()):
                raise PuzzleError(f"{args.append} holds a standalone puzzle; convert it to the collection layout "
                                  "(see references/markdown-format.md) before appending")
            p = from_spec(spec, max(numbers, default=0) + 1)
            body = render(p, collection=True)
            if not text.strip():
                text = f"{COLLECTION_TITLE}\n\n{body}"
            else:
                text = text.rstrip("\n") + "\n\n---\n\n" + body
            args.append.write_text(text, encoding="utf-8")
            target = args.append
        else:
            p = from_spec(spec, args.number)
            args.output.write_text(render(p), encoding="utf-8")
            target = args.output
        report(p, analyse(p))
        print(target)
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"error: {exc}")


if __name__ == "__main__":
    main()
