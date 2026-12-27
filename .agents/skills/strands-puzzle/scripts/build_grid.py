#!/usr/bin/env python3
"""Lay out a Strands-style grid from a theme, spangram and word list.

  build_grid.py words.json -o spec.json [--edges top-bottom|left-right|any] [--rows 8 --cols 6]

words.json: {"theme": "...", "spangram": "WORD", "words": ["WORD", ...]}
The answers must total exactly rows x cols letters. The output is a make_md.py spec with "grid" and
"paths" filled in. It keeps the layout with a unique complete solution and the fewest decoy traces
(other cell sets that also spell an answer).
"""
import argparse
import json
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from strands import crossing, edges as links_of, tilings, traces  # noqa: E402


class OutOfSteps(Exception):
    pass


def neighbours(cell, rows, cols):
    r, c = cell
    return [(r + a, c + b) for a in (-1, 0, 1) for b in (-1, 0, 1)
            if (a or b) and 1 <= r + a <= rows and 1 <= c + b <= cols]


def spangram_path(n, rows, cols, edges, rng):
    choices = []
    if edges in ("top-bottom", "any") and n >= rows:
        choices.append("v")
    if edges in ("left-right", "any") and n >= cols:
        choices.append("h")
    if not choices:
        return None
    axis = rng.choice(choices)
    size = rows if axis == "v" else cols
    start = (1, rng.randint(1, cols)) if axis == "v" else (rng.randint(1, rows), 1)
    pos = (lambda x: x[0]) if axis == "v" else (lambda x: x[1])

    steps = [2000]

    def walk(path):
        steps[0] -= 1
        if steps[0] < 0:
            return None
        if len(path) == n:
            return path if pos(path[-1]) == size else None
        opts = [x for x in neighbours(path[-1], rows, cols) if x not in path
                and not crossing(path[-1], x, links_of(path))
                and size - pos(x) <= n - len(path) - 1 and (pos(x) < size or len(path) == n - 1)]
        rng.shuffle(opts)
        for x in opts:
            if (res := walk(path + [x])):
                return res
        return None

    path = walk([start])
    return path if path and rng.random() < .5 else (path[::-1] if path else None)


def attempt(span, words, rows, cols, edges, rng):
    sp = spangram_path(len(span), rows, cols, edges, rng)
    if not sp:
        return None
    used, paths, budget, links = set(sp), {span: sp}, [4000], set(links_of(sp))

    def first_empty():
        return next((r, c) for r in range(1, rows + 1) for c in range(1, cols + 1) if (r, c) not in used)

    def grow(path, n):
        # Bound the work per attempt; a fresh random start is cheaper than deep backtracking.
        budget[0] -= 1
        if budget[0] < 0:
            raise OutOfSteps
        if len(path) == n:
            return path
        opts = [x for x in neighbours(path[-1], rows, cols) if x not in used and x not in path
                and not crossing(path[-1], x, links | links_of(path))]
        rng.shuffle(opts)
        for x in opts:
            if (res := grow(path + [x], n)):
                return res
        return None

    def solve(rem):
        if not rem:
            return True
        cell = first_empty()
        for w in rng.sample(rem, len(rem)):
            for _ in range(4):
                p = grow([cell], len(w))
                if not p:
                    break
                p = p if rng.random() < .5 else p[::-1]
                used.update(p)
                links.update(links_of(p))
                paths[w] = p
                if solve([x for x in rem if x != w]):
                    return True
                used.difference_update(p)
                links.difference_update(links_of(p))
                del paths[w]
        return False

    try:
        if not solve(list(words)):
            return None
    except OutOfSteps:
        return None
    g = [[""] * cols for _ in range(rows)]
    for w, p in paths.items():
        for ch, (r, c) in zip(w, p):
            g[r - 1][c - 1] = ch
    grid = ["".join(r) for r in g]
    if len(tilings(grid, [span] + list(words), limit=2)) != 1:
        return None
    decoys = sum(len({frozenset(t) for t in traces(grid, w)}) - 1 for w in paths)
    return decoys, grid, paths


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], epilog=__doc__.split("\n", 1)[1],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("words", type=Path, help="JSON with theme, spangram and words")
    ap.add_argument("-o", "--output", type=Path, required=True, help="spec JSON to write for make_md.py")
    ap.add_argument("--edges", choices=["top-bottom", "left-right", "any"], default="any")
    ap.add_argument("--rows", type=int, default=8)
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--seconds", type=float, default=60, help="search time limit (default 60)")
    ap.add_argument("--seed", type=int, help="random seed for repeatable output")
    args = ap.parse_args()

    try:
        spec = json.loads(args.words.read_text(encoding="utf-8"))
        span = spec["spangram"].replace(" ", "").upper()
        words = [w.replace(" ", "").upper() for w in spec["words"] if w.replace(" ", "").upper() != span]
    except (OSError, ValueError, KeyError) as exc:
        sys.exit(f"error: {exc}")
    total, cells = len(span) + sum(map(len, words)), args.rows * args.cols
    if total != cells:
        sys.exit(f"error: answers total {total} letters but the grid has {cells} cells; adjust the word list")
    if any(len(w) < 4 for w in [span] + words) or len(set(words)) != len(words):
        sys.exit("error: answers must be unique and at least 4 letters long")
    if len(span) < min(args.rows if args.edges != "left-right" else 99, args.cols if args.edges != "top-bottom" else 99):
        sys.exit(f"error: spangram {span} is too short to span the requested edges")

    rng, best, tries, deadline = random.Random(args.seed), None, 0, time.time() + args.seconds
    while time.time() < deadline:
        tries += 1
        res = attempt(span, words, args.rows, args.cols, args.edges, rng)
        if res and (best is None or res[0] < best[0]):
            best = res
            if best[0] == 0:
                break
    if not best:
        sys.exit(f"error: no layout with a unique solution found in {tries} tries; try more --seconds, other "
                 "--edges, or different word lengths")
    decoys, grid, paths = best
    out = {"theme": spec.get("theme", ""), "grid": grid, "spangram": span, "words": words,
           "paths": {w: [list(x) for x in p] for w, p in paths.items()}}
    args.output.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print("\n".join(" ".join(r) for r in grid))
    print(f"{args.output}  (unique solution, {decoys} decoy trace(s), {tries} tries)")


if __name__ == "__main__":
    main()
