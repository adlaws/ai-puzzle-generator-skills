# Construction guide

Conventions observed in the NYT Strands board and solution view, and how to build a puzzle that matches them with the bundled scripts.

## What a board looks like

- **Grid:** 8 rows × 6 columns, 48 letters, all in use. Plain capitals, with no indication of where words start.
- **Theme:** shown under a "Today's theme" label. It is short (usually 1–4 words) and often playful or oblique, so it does not name the spangram outright.
- **Answers:** usually 6–8, including the spangram. Each is 4–8 letters, sometimes more for the spangram. The game's counter includes the spangram ("0 of 8 theme words found." means 7 theme words + 1 spangram), so state counts that way too.
- **Spangram:** names or sums up the category the theme words belong to, and is usually one of the longest answers. On an 8 × 6 board, a top-to-bottom spangram needs at least 8 letters, and a left-to-right one at least 6. It may wander and run diagonally; only its two ends must sit on opposite edges.
- **Paths:** words zigzag in all eight directions, including upward and leftward. Few, if any, read straight across a row, so the grid gives nothing away at a glance. In the solution view each letter sits in a circle joined to the rest of its word by thick connectors: light blue for theme words, gold for the spangram. Connectors never cross: no 2 × 2 square holds both diagonals, either within one word or between two.

## Letter budget

The answer lengths must add up to exactly 48. Settle the word list before building anything:

| Answers (incl. spangram) | Average length | Example lengths |
|---|---|---|
| 6 | 8 | 10 + 8 + 8 + 8 + 7 + 7 |
| 7 | ≈ 6.9 | 9 + 8 + 7 + 7 + 6 + 6 + 5 |
| 8 | 6 | 8 + 7 + 7 + 6 + 6 + 5 + 5 + 4 |
| 9 | ≈ 5.3 | 7 + 6 + 6 + 6 + 5 + 5 + 5 + 4 + 4 |

Brainstorm more candidates than you need, then swap words of different lengths in and out until the total is exactly 48. If the theme cannot reach 48 with fair answers, tell the user and propose an adjustment (SKILL.md, Quality and originality).

## Build with the scripts

1. Write `words.json`: `{"theme": "...", "spangram": "...", "words": [...]}`.
2. Lay out the grid:

   ```bash
   python3 scripts/build_grid.py words.json -o spec.json [--edges top-bottom|left-right|any] [--seconds 60] [--seed N]
   ```

   It places the spangram edge to edge, tiles the remaining cells with the other answers along random zigzag paths, and fills each path with its word, in either direction. It never lets a diagonal step cross an existing connector, rejects any layout with a second complete solution and keeps the one with the fewest decoy traces. The output is a `make_md.py` spec. A run normally takes a second or two; if it fails, change `--edges` or the word lengths.
3. Review the grid it prints, as a solver would:
   - Look for accidental words reading along rows, columns or easy paths, especially offensive ones or extra theme words that are not answers. Rerun with another `--seed` if you find any.
   - Check that no answer reads straight across a row; rerun if one is too easy.
   - To place the spangram, or any word, as a deliberate shape, add `"paths"` to the spec by hand and run `make_md.py`, which will solve the rest.
4. Generate and check the document with `make_md.py` ([markdown-format.md](markdown-format.md)). Resolve every `WARNING`; keep `NOTE: ... decoys` to a few.

Delete `words.json` and `spec.json` afterwards unless the user wants them.

## Building by hand

Without a shell, follow SKILL.md's construction method: plan the spangram path first, then the other paths, and fill the letters last. Write every path as coordinates and check each step. Do not claim the solution is unique; you can only say the intended paths were checked.

## Hints

In the NYT game, players earn a hint by finding three non-theme words of four or more letters. The hint then circles the letters of one theme word, and a second hint shows its order. The generated web game has no dictionary, so its hints are free but counted. In chat, give progressive hints instead: the theme's meaning, then answer initials or lengths, then paths.
