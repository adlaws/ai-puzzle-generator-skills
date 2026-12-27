# Markdown document format

When asked for a document, file or printable version, write a `.md` file (default `connections-puzzle-N.md`, one per puzzle) with this layout. Markdown tables cannot colour cells, so the solution uses an HTML table: one row per group in Yellow, Green, Blue, Purple order, four colour-filled word cells, then a white category cell.

```markdown
# Connections Puzzle N

| | | | |
|---|---|---|---|
| WORD | WORD | WORD | WORD |
<!-- four rows: the shuffled grid from section 5 -->

## Solution

<table>
<tr><td align="center" style="background:#FFD966;color:#000">RIVAL</td><td align="center" style="background:#FFD966;color:#000">ENEMY</td><td align="center" style="background:#FFD966;color:#000">FOE</td><td align="center" style="background:#FFD966;color:#000">NEMESIS</td><td style="background:#FFF;color:#000">Synonyms for ‘opponent’</td></tr>
<tr><td align="center" style="background:#93C47D;color:#000">COW</td><!-- ...three more words... --><td style="background:#FFF;color:#000">Farm animals</td></tr>
<tr><td align="center" style="background:#6FA8DC;color:#000">PATIO</td><!-- ... --><td style="background:#FFF;color:#000">Architectural spaces</td></tr>
<tr><td align="center" style="background:#8E7CC3;color:#000">BEAR</td><!-- ... --><td style="background:#FFF;color:#000">Fore_</td></tr>
</table>
```

Rules:
- Write every cell in full; the comments above only abbreviate the template.
- Colours: Yellow `#FFD966`, Green `#93C47D`, Blue `#6FA8DC`, Purple `#8E7CC3`. Always set `color:#000` so text stays legible in dark themes.
- Words in upper case. Keep category labels short; use `_` for a blank (`Fore_`, `_ball`).
- Include the analysis, validation report and selection note under the table only if requested.
- Inline styles render in VS Code and most Markdown previews, but GitHub strips them; mention this if the user targets GitHub.

## Adding to a collection

When asked to add a puzzle to an existing Markdown document, append it so the file becomes a numbered list of puzzles, each with its solution:

1. Read the whole file first. Never rewrite, reorder or renumber existing puzzles.
2. A collection has one `# Connections Puzzles` title; each puzzle is `## Puzzle N` with `### Solution`, separated by `---`. If the file holds a single puzzle in the standalone layout, ask before converting it to this form.
3. Number the new puzzle one higher than the highest existing `Puzzle N`.
4. Treat existing puzzles as part of the batch (SKILL.md section 9): avoid their Purple mechanisms, category themes and, where practical, their words.
5. Append at the end of the file using the same grid and solution-table format, and preserve any other existing content.
