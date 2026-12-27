# Playable HTML game

Turns one puzzle from a Markdown document (see [markdown-format.md](markdown-format.md)) into a self-contained, playable NYT Connections-style web page.

## Generate

Run from the skill folder (Python 3.8+, standard library only):

```bash
python3 scripts/md_to_html.py path/to/puzzles.md --puzzle 3 -o path/to/puzzle-3.html
```

- `--puzzle N` is required only when the document holds more than one puzzle.
- Without `-o`, the page is written beside the document as `<doc>-puzzle-N.html`.
- The script validates the puzzle and exits with an error if the grid and solution disagree, a word is duplicated, or the four colours are not all present. Fix the Markdown document, not the HTML.
- Report the output path to the user and suggest opening it in a browser. The page works offline from `file://`.

## What the page does

It uses the template [../assets/connections-game.html](../assets/connections-game.html), with the puzzle embedded as JSON. It looks and plays like the NYT game:

- A "Create four groups of four!" prompt above a 4 × 4 grid of beige tiles, starting in the document's designed order so red-herring placement is preserved.
- Selecting up to four tiles (dark when selected), with **Shuffle**, **Deselect All** and **Submit** pill buttons; Submit is enabled only with exactly four selected.
- Correct guess: the tiles bounce, then collapse into a coloured bar at the top showing the category and its words.
- Wrong guess: the tiles shake and one of four "Mistakes Remaining" dots is lost. Three of four correct shows "One away...". Repeating a guess shows "Already guessed!" and costs nothing.
- Four mistakes: "Next time!", then the unsolved groups are revealed in Yellow-to-Purple order.
- End of game: a guess history as 🟨🟩🟦🟪 emoji rows and a **Play Again** button.

Do not copy NYT code, fonts or assets; the template is an original reimplementation. Change gameplay or styling only by editing the template, so every generated page stays consistent.
