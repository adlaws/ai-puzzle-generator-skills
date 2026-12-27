# Markdown document format

When asked for a document, file or printable version, write a `.md` file (default `strands-puzzle-N.md`, one per puzzle) with the layout below. **Do not hand-write it.** Generate it with `scripts/make_md.py`, which validates the puzzle, solves any paths you leave out, and colours the solution consistently.

## Generate

Write a spec file (scratch JSON, not a deliverable) and run from the skill folder:

```json
{
  "theme": "Bake sale",
  "grid": ["BRCFEO", "OWUUCN", "NPTSDG", "CIMABE", "AERUFI", "KCTFIS", "EOOKCN", "STIUIE"],
  "spangram": "CUPCAKES",
  "words": ["BROWNIE", "BISCUIT", "MUFFIN", "COOKIE", "SCONE", "FUDGE", "TART"],
  "paths": { "CUPCAKES": [[1,3],[2,3],[3,2],[4,1],[5,1],[6,1],[7,1],[8,1]] }
}
```

If you have only the theme and the answers, let `scripts/build_grid.py` lay them out. It writes this spec with `grid` and `paths` filled in (see [construction.md](construction.md)).

```bash
python3 scripts/make_md.py spec.json -o path/to/strands-puzzle-1.md [--number 1]
python3 scripts/make_md.py spec.json --append path/to/strands-puzzles.md
python3 scripts/make_md.py --check path/to/strands-puzzles.md
```

- `grid` lists rows top to bottom; `paths` uses 1-indexed `[row, column]` and is optional per word. Give the intended path for every word when you have one, so the solution shows your letter order. Otherwise the script picks a valid trace.
- The script exits with an error if any rule in SKILL.md is broken: grid size, letters, adjacency, crossing connectors, overlaps, uncovered cells, word length or spangram edges.
- `WARNING: another complete solution exists` means players could legitimately find a different set of paths and be rejected. Revise the grid or words until it disappears.
- `NOTE: ... decoys` means a word can also be spelled over other cells. Only the intended cells are accepted, as in the NYT game. A few decoys are fair, but many are frustrating; rerun `build_grid.py` or swap letters to reduce them.
- The scripts require every cell to belong to an answer. If the user asked for a variant with unused cells, present it in chat instead; the document, game and PDF scripts cannot produce it.
- Delete the spec file after generating, unless the user wants it.

## Layout

```markdown
# Strands Puzzle N

**Theme:** Bake sale

| | | | | | |
|:-:|:-:|:-:|:-:|:-:|:-:|
| B | R | C | F | E | O |
<!-- one row per grid row -->

<sub>6 theme words + spangram</sub>

## Solution

<details>
<summary>Show solution</summary>

<table>
<tr><td align="center" style="background:#AEDFEE;color:#000"><b>B</b></td><!-- ...one coloured cell per letter... --></tr>
</table>

| | Answer | Role | Path |
|:-:|---|---|---|
| <span style="background:#F8CD05">&emsp;&emsp;</span> | CUPCAKES | Spangram (top to bottom) | (1,3) (2,3) (3,2) (4,1) (5,1) (6,1) (7,1) (8,1) |
| <span style="background:#AEDFEE">&emsp;&emsp;</span> | BROWNIE | Theme word | (1,1) (1,2) (2,1) (2,2) (3,1) (4,2) (5,2) |

</details>
```

- The playable grid comes first and contains no answers. Below it, a `<sub>` line in small type gives the number of theme words, not counting the spangram.
- The solution is folded inside `<details>`, so it stays hidden until the reader chooses to see it.
- The solution grid colours every cell by its answer: gold `#F8CD05` for the spangram, and distinct pastels for theme words. Words that touch each other never share a colour, so each word's shape is visible at a glance.
- The answer table beneath it is the authoritative key. A colour swatch links each row to the grid, and the table gives the role, the spangram's direction and the 1-indexed `(row,column)` path in letter order. `md_to_html.py` and `md_to_pdf.py` read the theme, the grid and this table; the coloured grid is only for display.
- Inline styles render in VS Code and most Markdown previews, but GitHub strips them. The answer table and paths still give the full solution there, so mention this if the user targets GitHub.

## Adding to a collection

A collection has one `# Strands Puzzles` title. Each puzzle is a `## Puzzle N` section with a `### Solution` heading, and puzzles are separated by `---`. `--append` creates the file if it is missing, numbers the new puzzle one higher than the highest existing one, and never rewrites existing puzzles.

- If the file holds a single standalone puzzle, the script refuses. Ask the user before converting it to the collection layout: change the headings and add the title.
- Treat existing puzzles in the collection as part of the batch. Avoid repeating their themes, spangrams and, where practical, their words.
