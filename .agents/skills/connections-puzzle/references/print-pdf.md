# Printable PDF

Turns puzzles from a Markdown document (see [markdown-format.md](markdown-format.md)) into an A4 PDF for printing double-sided and cutting into cards.

## Generate

Run from the skill folder (Python 3.8+, standard library only, plus Chrome, Chromium or Edge for PDF output):

```bash
python3 scripts/md_to_pdf.py path/to/puzzles.md -o path/to/puzzles-print.pdf
python3 scripts/md_to_pdf.py path/to/puzzles.md --puzzles 1-8    # or '2,5,9'
```

- All puzzles are included in document order unless `--puzzles` is given. Without `-o`, the PDF is written beside the document as `<doc>-print.pdf`.
- Each puzzle is validated as in [html-game.md](html-game.md). Fix errors in the Markdown document, not the output.
- If no browser is found, set `CHROME=/path/to/browser`, or use `--html-only` and print the HTML from a browser at A4, margins none, background graphics on.

## Layout

- Each A4 sheet holds 8 puzzles: 2 across and 4 down, each card 105 × 74.25 mm, with dashed cut lines between them.
- The odd page (front) shows each puzzle's title, its 4 × 4 word grid in the document's designed order, and a row of four "Mistakes" boxes beneath the grid. Players cross out one box for each wrong guess; the fourth cross ends the game, as in the online version.
- The even page (back) shows the matching solutions as colour-coded bars, Yellow to Purple, each with the category name in bold and its four words beneath.
- Back-page columns are mirrored, so each solution sits directly behind its puzzle.
- Long words and category names shrink automatically to fit. More than 8 puzzles continue onto further sheets, and empty slots on the last sheet stay blank.

## Tell the user how to print

- Print double-sided, **flip on long edge**, at **100 % / actual size** (not "fit to page"), with colour on.
- Cut along the dashed lines to get 8 cards per sheet.
- Content has a 6–7 mm inner margin, so normal printer margins do not clip it. Duplex alignment varies by a millimetre or two between printers, which the margin absorbs.
