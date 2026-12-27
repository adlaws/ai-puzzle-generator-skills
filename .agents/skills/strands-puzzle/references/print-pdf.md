# Printable PDF

Turns puzzles from a Markdown document (see [markdown-format.md](markdown-format.md)) into an A4 PDF for printing double-sided and cutting into cards.

## Generate

Run from the skill folder (Python 3.8+, standard library only, plus Chrome, Chromium or Edge for PDF output):

```bash
python3 scripts/md_to_pdf.py path/to/puzzles.md -o path/to/puzzles-print.pdf
python3 scripts/md_to_pdf.py path/to/puzzles.md --puzzles 1-4    # or '2,5,9'
```

- All puzzles are included in document order unless `--puzzles` is given. Without `-o`, the PDF is written beside the document as `<doc>-print.pdf`.
- Each puzzle is validated as in [html-game.md](html-game.md). Fix errors in the Markdown document, not the output.
- If no browser is found, set `CHROME=/path/to/browser`, or use `--html-only` and print the HTML from a browser at A4, margins none, background graphics on.

## Layout

- Each A4 sheet holds 4 puzzles in a 2 × 2 layout: each card is 105 × 148.5 mm (A6), with dashed cut lines between cards.
- The odd page (front) shows only what a paper player needs. A small header gives "Puzzle N". Below it are the "Today's theme" card and the letter grid, then a line in small type giving the number of theme words, not counting the spangram (for example "5 theme words + spangram"). There is no hint section, word counter or found-word line.
- The even page (back) shows each solution with the same header and theme card. In the grid, every letter sits in a circle joined to the rest of its word by thick connectors along the answer path: light blue for theme words, gold for the spangram.
- Back-page columns are mirrored, so each solution sits directly behind its puzzle.
- Long themes shrink automatically to fit. More than 4 puzzles continue onto further sheets, and empty slots on the last sheet stay blank.

## Tell the user how to print

- Print double-sided, **flip on long edge**, at **100 % / actual size** (not "fit to page"), with colour on.
- Cut along the dashed lines to get 4 cards per sheet.
- Content has an 8–9 mm inner margin, so normal printer margins do not clip it. Duplex alignment varies by a millimetre or two between printers, which the margin absorbs.
