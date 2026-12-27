# Playable HTML game

Turns one puzzle from a Markdown document (see [markdown-format.md](markdown-format.md)) into a self-contained, playable NYT Strands-style web page.

## Generate

Run from the skill folder (Python 3.8+, standard library only):

```bash
python3 scripts/md_to_html.py path/to/puzzles.md --puzzle 3 -o path/to/puzzle-3.html
```

- `--puzzle N` is required only when the document holds more than one puzzle.
- Without `-o`, the page is written beside the document as `<doc>-puzzle-N.html`.
- The script validates the puzzle exactly as `make_md.py` does and exits with an error if it breaks a rule. Fix the Markdown document (regenerate it from its spec), not the HTML.
- Report the output path to the user and suggest opening it in a browser. The page works offline from `file://`.

## What the page does

It uses the template [../assets/strands-game.html](../assets/strands-game.html), with the puzzle embedded as JSON. It looks and plays like the NYT game:

- A "Today's theme" card (light-blue band, bold theme) sits directly above the letter grid, with no gap between them. Below the grid are a line showing the word being built, a **Hint** pill button and an "N of M theme words found." counter.
- Players drag across adjacent letters and release to submit, or tap letters one at a time and tap the last letter again to submit. Dragging back over the previous letter undoes it. Tapping an earlier letter truncates the selection, and tapping a non-adjacent letter starts again. The keyboard also works: Tab to a letter, then press Enter.
- A selection is accepted when it spells an answer over that answer's cells, in any valid order. Found theme words turn light blue and spangram letters turn gold, with thick connectors along the path the player traced. Wrong guesses shake the grid with "Too short", "Not a theme word", "Already found" or "Not quite – try another path".
- **Hint** circles the letters of one unfound theme word with a dashed outline (the spangram is hinted last). It stays disabled until that word is found. There is no dictionary, so hints are free rather than earned, but they are counted.
- On completion, the page shows "Perfect!" (no hints) or "Well done!", the hint count, an emoji history (🔵 theme word, 🟡 spangram, 💡 hint) and **Play Again**.

Do not copy NYT code, fonts or assets; the template is an original reimplementation. Change gameplay or styling only by editing the template, so every generated page stays consistent.
