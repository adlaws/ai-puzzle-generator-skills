---
name: strands-puzzle
description: 'Design, construct and validate original 8-row by 6-column themed word-search puzzles in the style of the NYT Strands game, with a boundary-spanning spangram, full-grid letter coverage, adjacency-checked answer paths, a theme clue, progressive hints and a separate solution key. Can export a Markdown document with a colour-coded, collapsible solution, append to an existing puzzle collection, generate a playable HTML game, or create a printable A4 PDF of puzzle cards (four per sheet) with solutions on the back. Use when asked to create, generate, design, write, check, critique, fix or validate a Strands puzzle, spangram, themed word search, letter grid with hidden words, word-path brain teaser, or a Strands puzzle document, web game or printable PDF.'
---

# Strands-Style Puzzle Maker

## When to Use This Skill

- The user asks to create, generate, design or write a Strands-style (NYT Strands) puzzle or themed word search.
- The user wants a spangram, an 8-row by 6-column (or 6 by 8) letter grid with hidden themed words, or a word-path puzzle.
- The user asks to check, critique, fix or validate an existing Strands-style grid, its answer paths or its spangram.
- The user wants hints, a solution key or a player-facing version of such a puzzle.
- The user asks to export a puzzle as a Markdown document or file, or to add one to an existing puzzle collection.
- The user asks to make a puzzle playable as an interactive HTML page or web game.
- The user asks for a printable PDF, printout, puzzle cards or handout of a puzzle collection.

## Purpose

Create original, playable word-search puzzles inspired by the broad mechanics of NYT Strands. Do not reproduce a specific published puzzle or claim that an output is an official NYT puzzle. The user may provide a theme, clue style, difficulty, or visual pattern; follow those preferences.

## Core puzzle rules

- Use a rectangular grid of **8 rows by 6 columns** (48 cells total), as in the NYT game. If a user explicitly wants the transposed orientation, use 6 rows by 8 columns and label it clearly.
- Use 6–8 answers including the spangram, as NYT boards do, whose lengths add up to exactly 48. Every answer has at least four letters. A multiword spangram is written without spaces when placed in the grid; its displayed answer may include spaces.
- All answers belong to one coherent theme. The theme clue is short (usually 1–4 words) and may be direct or use a phrase, pun, idiom, or other wordplay; it should not give away the spangram.
- A word is traced by moving from one cell to a horizontally, vertically, or diagonally adjacent cell at each step. A cell cannot be reused within a word.
- Connectors never cross. Two diagonal steps through the same 2 × 2 square, such as (r,c)→(r+1,c+1) and (r,c+1)→(r+1,c), are not allowed, whether they belong to one answer or two.
- Different answers cannot share any cell. Every letter in the grid belongs to exactly one answer, including the spangram. Do not leave filler letters unless the user specifically requests a variant with unused cells.
- Include exactly one spangram: a word or short phrase that names or sums up the category of the theme words, whose first and last letters lie on opposite sides of the board. On an 8 × 6 board, a top-to-bottom spangram needs at least 8 letters and a left-to-right one at least 6. It must have a valid continuous path like every other answer. Its path may touch intermediate edges; it must still connect opposing edges.
- Where feasible, make the placement visually satisfying or thematic (for example, a rough outline or symmetric arrangement). Treat this as an optional design goal, never at the expense of a valid puzzle.

## Construction method

Build the puzzle from paths first, then fill the grid. Do not invent a random letter grid and assume the intended words can be found in it. [references/construction.md](references/construction.md) describes what real boards look like, gives letter budgets, and explains the scripted workflow. When you can run commands, use `scripts/build_grid.py` for steps 3–5 rather than placing paths by hand.

1. **Choose a theme.** Decide what connects the answers and what knowledge or wordplay the clue assumes. Prefer a set of familiar, unambiguous entries.
2. **Choose answers.** Select a varied set of theme words plus one spangram. Use four or more letters for every entry, and swap words of different lengths until the total is exactly 48 letters. Avoid obscure spellings, accidental duplicates, and answers that fit the theme only by a strained explanation.
3. **Plan the spangram path.** Choose the orientation and reserve a non-repeating adjacent-cell path from one board edge to its opposite. Pick a phrase long enough to reach the far edge (see the minimum lengths above), and usually one of the longest answers. It may wander or run diagonally.
4. **Place remaining answers.** Assign each answer a path through unused cells, checking adjacency at every step and that no diagonal step crosses an existing diagonal connector. Make paths zigzag in all eight directions, including upward and leftward; avoid words that read straight across a row. Leave enough connected cells for all remaining answers. Avoid a layout where several answers have multiple obvious competing traces unless that ambiguity is intentional and explained.
5. **Fill all cells.** Put the chosen answer letters into their path cells. Every cell must come from an answer; there are no filler letters, so if cells remain unassigned, revisit the word list or paths. If exact full coverage makes the requested answer set impossible, adjust the answer list or tell the user what constraint needs relaxing; do not silently violate the rules.
6. **Check theme and visual design.** Confirm each answer supports the clue and inspect whether the answer paths create the requested shape or pattern. Read the finished grid as a solver would: rerun or adjust if it spells accidental words along easy lines, especially offensive ones or extra theme words that are not answers.
7. **Validate mechanically.** Run the checks below before presenting the puzzle. When you can run commands, write the puzzle as a spec and run `python3 scripts/make_md.py` (see [references/markdown-format.md](references/markdown-format.md)). It checks every rule, solves any paths you leave out, and warns if another complete solution exists. Resolve every `WARNING`, and keep `NOTE: ... decoys` (other cells that spell an answer) to a few. Otherwise, manually enumerate each path as row/column coordinates and check every step.

## Validation checklist

For each answer, verify:

- Its spelling matches the letters in the listed path, in order.
- It is at least four letters long.
- Every successive coordinate differs by at most one row and one column, and is not the same cell.
- No coordinate repeats within its path.
- No coordinate appears in another answer's path.
- No diagonal step crosses another diagonal step in the same 2 × 2 square, in this answer or any other.
- The path's cells contain no letters from another answer.

For the whole puzzle, verify:

- There are exactly 8 rows and 6 columns (or the explicitly requested transposition).
- There are 48 distinct occupied cells and all are assigned exactly once.
- The spangram is a valid answer path, and its endpoints sit on opposing edges (top/bottom or left/right).
- No other listed answer is presented as a spangram.
- The clue fairly describes the set, including any intended wordplay.
- The solution list accounts for every cell and does not contradict the grid.

Do not state that you have checked for every possible unlisted dictionary word unless you actually performed an exhaustive dictionary-based check. You can say the puzzle was checked for its intended paths and cell conflicts.

## Default response format

Unless the user asks for a different format, provide:

1. **Theme clue**
2. **Puzzle grid**, as eight lines of six uppercase letters, with spaces between letters for readability
3. **How to play**, briefly restating adjacency and no-reuse rules if the audience may need them, and giving the answer count including the spangram (for example, "Find 8 theme words, including the spangram")
4. **Hints**, optional and progressively revealing (theme interpretation, answer initials, then path coordinates)
5. **Solution key**, clearly separated from the playable puzzle and hidden behind a spoiler marker where supported
6. **Path table**, with answer, role (theme word/spangram), and 1-indexed coordinates using `(row,column)` notation
7. **Pattern note**, if the paths intentionally form a shape or symmetry

Keep solutions out of the initial playable section. If the user wants a puzzle for publication or sharing, offer a player-facing version without answers and a separate solution key.

## Documents, playable HTML and printable PDF

- **Markdown document or collection:** when asked to write a puzzle to a file, or add one to an existing collection, generate it with `python3 scripts/make_md.py <spec.json> (-o <doc.md> | --append <collection.md>)` from this skill's folder, following [references/markdown-format.md](references/markdown-format.md). The playable grid comes first; the solution is a collapsible, colour-coded grid plus an answer and path table.
- **Playable HTML page:** on request, turn a puzzle from such a document into a working NYT-style game by running `python3 scripts/md_to_html.py <doc.md> [--puzzle N] [-o out.html]`. Do not hand-write the game; see [references/html-game.md](references/html-game.md).
- **Printable PDF:** on request, lay out puzzles from such a document 4 per A4 sheet (2 × 2; theme and grid on the front, mirrored solutions on the back, cut lines between cards) by running `python3 scripts/md_to_pdf.py <doc.md> [--puzzles 1-4] [-o out.pdf]`. See [references/print-pdf.md](references/print-pdf.md), and pass on its printing instructions.

## Coordinate convention

Use 1-indexed `(row,column)` coordinates. For the default grid, rows run 1–8 from top to bottom and columns run 1–6 from left to right. When showing paths, list coordinates in letter order, for example `[(1,1), (1,2), (2,3)]`.

## Quality and originality

- Make the theme clue concise and fair. A playful clue is welcome, but make sure the answer set has a clear shared explanation.
- Prefer a balanced set of distinct answers rather than padding with weak entries to fill the board.
- Treat the grid as a constraint problem: valid paths, exclusive cells, full coverage, and spangram edge connection all matter.
- If a requested theme cannot reasonably provide enough answer letters to cover 48 cells, explain the issue and propose a practical adjustment (for example, a larger answer set, a shorter spangram phrase, or permission for unused cells).
- Never present an unvalidated construction as guaranteed playable. If any constraint remains uncertain, say exactly which one.