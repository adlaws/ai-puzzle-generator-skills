---
name: connections-puzzle
description: 'Construct, validate, score and arrange 16-word, four-category word-association puzzles in the style of the New York Times Connections game. Builds the Purple wordplay category first, then seeds Yellow, Green and Blue categories with deliberate red herrings (cross-contamination), arranges a misleading 4x4 grid, and adversarially tests each red herring against genuinely valid alternative solutions. Builds three candidates internally for every puzzle presented and selects the best, and can export a Markdown document with a colour-coded solution table, append to an existing puzzle collection, generate a playable HTML game, or create a printable A4 PDF of puzzle cards with solutions on the back. Use when asked to create, generate, design, write, critique, improve or validate a Connections puzzle, word grid, word-grouping game, category puzzle, red herrings, wordplay groups, or NYT Connections-style brain teasers.'
---

# NYT Connections Puzzle Constructor

## When to Use This Skill

- Asked to create or generate one or more NYT Connections-style puzzles.
- Asked to review, critique, validate or improve an existing Connections puzzle.
- Asked to devise wordplay (Purple) categories, red herrings or misleading word groupings.
- Asked to score or rank candidate puzzles, or arrange words into a 4 × 4 grid.
- Asked whether a red herring is fair or whether a puzzle has more than one valid solution.
- Asked to export a puzzle as a Markdown document or file with a colour-coded solution table, or to add one to an existing puzzle collection.
- Asked to make a puzzle playable as an interactive HTML page or web game.
- Asked for a printable PDF, printout, puzzle cards or handout of a puzzle collection.

## Purpose

Generate high-quality candidates for a 16-word, four-category word-association puzzle inspired by the New York Times Connections game.

The objective is not merely to find four groups of four related words. The objective is to construct a puzzle in which:

- Each category has a clear, defensible connection.
- The four categories are distinct from one another.
- Words from different categories deliberately evoke misleading associations.
- The arrangement of the words reinforces those misleading associations.
- Solving requires recognising the intended connections rather than simply spotting obvious groupings.

**The defining construction principle is VERTICAL CROSS-CONTAMINATION.**

Construct the Purple category first, then use its words as inspiration for misleading associations in the other three categories.

Generating associations is the easy part. **The central challenge is reliably distinguishing a tempting red herring from a genuinely valid alternative solution** (section 6B). Each presented puzzle is the best of three internal candidates (section 9).

---

# 1. Puzzle structure

Every puzzle contains exactly 16 unique words, divided into four groups of four.

| Colour | Difficulty | Typical category types |
|---|---|---|
| Yellow | Easiest | Straightforward synonyms, everyday groups, literal sets |
| Green | Medium-easy | Less obvious themes, idioms, concepts associated with a subject or person |
| Blue | Medium-hard | Niche trivia, specific phrasing, abbreviations, franchise connections |
| Purple | Trickiest | Wordplay, homophones, anagrams, palindromes, hidden transformations, fill-in-the-blank phrases |

The colour assignments should reflect relative solving difficulty, not merely how obscure the subject matter is.

Each category must have exactly four valid members.

---

# 2. Core construction algorithm

## Step 1: Construct Purple first

Purple is the foundation of the puzzle.

Choose a wordplay mechanism and identify four words that satisfy it.

Examples of suitable mechanisms:

- Words that can be preceded by the same word.
- Words that can be followed by the same word.
- Words containing a hidden common word.
- Homophones of other words.
- Words that become other words through a common letter substitution.
- Palindromes.
- Words that complete an unmarked phrase.
- Words that can be rearranged into a related set.

Prefer mechanisms that are:
- Consistent across all four words.
- Unambiguous.
- Discoverable through lateral thinking.
- Based on ordinary, recognisable words rather than obscure technical constructions.

### Example

Purple category: Words that can be preceded by FORE.

- COURT  FORECOURT
- WARNED  FOREWARNED
- BEAR  FOREBEAR
- SWORN  FORESWORN

These four words become the foundation for the remaining categories.

Do not move on until all four Purple words have been independently verified.

## Step 2: Identify cross-contamination opportunities

Examine each Purple word and brainstorm alternative associations.

The objective is to make a player think:

"Perhaps these words belong together because they have something else in common."

For the example above:

| Purple word | Potential misleading association |
|---|---|
| BEAR | Other animals |
| SWORN | Enemies or opponents |
| COURT | Architectural spaces |
| WARNED | Warnings, danger, advice |

Select three of these associations, one for each remaining category.

The fourth Purple word does not necessarily need to seed another category.

## Step 3: Build Yellow, Green and Blue

For each selected association:

1. Create a legitimate category inspired by the Purple word.
2. Find three additional words that fit that category.
3. Ensure the original Purple word is NOT included in the category.
4. Ensure the three additional words do not create an unintended alternative grouping with other puzzle words.

Example:

**Purple seed: BEAR**

Green category: Farm animals.

- CHICKEN
- COW
- SHEEP
- DOG

BEAR is now a tempting red herring because it is also an animal.

**Purple seed: SWORN**

Yellow category: Synonyms for opponent.

- ENEMY
- FOE
- RIVAL
- NEMESIS

SWORN evokes the familiar phrase "sworn enemy".

**Purple seed: COURT**

Blue category: Architectural spaces.

- PATIO
- PLAZA
- ATRIUM
- CLOISTER

COURT evokes another architectural space.

These are the desired relationships: plausible associations that encourage incorrect groupings without actually being members of the same intended category.

## Step 4: Ensure category diversity

This step is critical.

The three non-Purple categories must not simply be different variations of the same subject.

For example, this is BAD:

- Yellow: Sources of light.
- Green: Types of lamps.
- Blue: Words associated with illumination.
- Purple: Chess-related wordplay.

Similarly, having two chess-related categories and two light-related categories is poor construction.

Aim for four independent semantic domains.

A good puzzle might combine:
- Animals.
- Synonyms.
- Architecture.
- Wordplay.

The categories should feel unrelated when viewed independently, but their individual words should create misleading connections when viewed together.

---

# 3. Cross-contamination requirements

Cross-contamination is the most important quality criterion.

A puzzle without cross-contamination is just four lists of related words.

A good puzzle creates plausible alternative interpretations.

For every Purple word, investigate whether it can evoke:
- A member of another category.
- A synonym of another word.
- A common phrase involving another word.
- A shared subject or semantic association.
- A misleading literal interpretation.

### Required design objective

Create at least three deliberate cross-category associations.

Preferably, each non-Purple category should contain one word that is particularly tempting when considered alongside its corresponding Purple seed.

Do not make the false association so strong that it creates a genuinely valid alternative category. Section 6B defines how to tell the difference.

For example:

BEAR + CHICKEN + COW + SHEEP

This is a useful visual and semantic red herring.

However, the four actual farm animals must themselves form a defensible category, without BEAR.

### Additional opportunities

Where possible, introduce secondary associations between non-Purple categories as well.

This creates a web of associations rather than three isolated red herrings.

Do not force these relationships at the expense of category validity.

---

# 4. Word selection rules

Every word must:

- Be a recognisable English word or established proper noun.
- Be spelled exactly as intended.
- Appear only once in the puzzle.
- Have an unambiguous membership in its intended category.
- Work in the intended category without requiring an unstated explanation.

Avoid:
- Unnecessarily obscure vocabulary.
- Category membership based on tenuous interpretations.
- Inconsistent grammatical forms.
- Multiple words that are effectively synonyms of one another across different categories.
- Words that require different rules to satisfy the same Purple mechanism.

Use single words by default. Multiword phrases should only be used when the puzzle deliberately requires them.

---

# 5. Grid arrangement

The arrangement of the 16 words is part of the puzzle design. Number cells by row and column, r1c1 (top left) to r4c4 (bottom right).

**Rule 1: spread each intended group as far apart as possible.**

- No two members of the same group share a row or a column. Each group therefore takes exactly one cell in every row and every column (the grid is a Latin square of groups).
- Avoid diagonal neighbours within a group as well, where the other rules allow.
- Never put a whole group, or three of its members, in a line or a 2 × 2 block.

**Rule 2: put each red herring next to a member of the group it evokes.** Adjacent means sharing an edge, horizontally or vertically. This is the only closeness allowed: the decoy pair sits together while the real group stays scattered.

**Rule 3: vary where red-herring pairs sit.** Do not always start a row with them. Across the puzzle, mix positions such as:

- the first two cells of a row (c1–c2);
- the middle two (c2–c3);
- the last two (c3–c4);
- vertically stacked in the same column (for example r2c3 above r3c3).

Use at least one vertical pair and at least one pair not starting at c1. Within a pair, vary which word comes first.

**Procedure**

1. Choose a Latin square assigning each cell a group, so each group appears once per row and column.
2. Place the red-herring pairs into adjacent cells of different groups, varying positions under Rule 3.
3. Fill the remaining cells with the other words.
4. Check: write out each group's four cells and confirm no shared row or column. List each red-herring pair's cells and confirm they are adjacent and varied. Confirm no row or column reads as a category.

Example placement intentions:

- BEAR (Purple) beside SHEEP (farm animals), stacked vertically at r2c2 and r3c2.
- SWORN beside ENEMY at r1c3–r1c4.
- COURT beside PATIO at r4c2–r4c3.

Do not reuse the same Latin square or pair positions across a batch.

---

# 6. Mandatory validation

A puzzle is not complete merely because four intended groups can be identified.

The LLM must attempt to disprove its own puzzle.

## A. Category validation

For each group, verify:

- All four words genuinely satisfy the category.
- The category description accurately explains all four.
- No word requires a different interpretation from the others.
- The Purple mechanism is consistent.

## B. Red herring versus valid alternative

This is the hardest judgement in construction and the most common failure. Generating tempting associations is easy; proving they are *only* tempting is not.

- A **red herring** is a word that evokes a group it does not belong to. Once the solution is revealed, a fair-minded solver agrees it does not fit, because it matched only through a different word sense, a looser version of the category, a phrase association or a surface feature.
- A **valid alternative** is any four-word set a fair-minded solver could defend as convincingly as an intended group. It is a defect even if the rest of the grid cannot be re-partitioned around it.

For every tempting association (each seeded red herring, plus any found in step C), run all four tests:

1. **Rule test.** State the intended category as a precise, checkable rule ("Farm animals", not "Animals"). Does the red herring satisfy that rule under its most natural reading? If so, it is a fifth member: tighten the rule or replace a word.
2. **Swap test.** Substitute the red herring for each intended member in turn. Name the best category for each resulting four-word set. If any is as natural, specific and fair as the intended category, it is a valid alternative.
3. **Fair-boundary test.** If the rule excludes the red herring only through a technicality, obscure fact, contested usage or arbitrary boundary ("animals with exactly four legs"), the distinction is unfair. Treat it as a valid alternative.
4. **Reveal test.** Picture a solver who submitted the red-herring group being shown the answer. Would they say "Ah, of course" or "But mine is also right"? Only the first is acceptable.

Rate each association:

| Level | Meaning | Verdict |
|---|---|---|
| 0 | No meaningful pull | Wasted opportunity |
| 1 | Evocative: shared domain, phrase or image | Good red herring |
| 2 | Near-member: fits a broader or neighbouring version of the category | Strong red herring, only if it passes all four tests |
| 3 | Member: satisfies the stated rule or an equally fair variant | Fails; revise |

Target levels 1–2. Any level-3 association disqualifies the candidate until fixed.

**Global resolution.** A word that genuinely fits two groups is acceptable only if exactly one complete partition of all 16 words exists, verified by actively trying to build the alternative partition. Prefer local resolution (the rule itself excludes the word). Record any reliance on global resolution as a weakness.

**When in doubt, classify it as a valid alternative.** Wrongly dismissing a real alternative as "just a red herring" is the costliest error this skill can make.

## C. Accidental grouping detection

Seeded red herrings are not the only risk; unintended groupings arise from the filler words too. There are 1,820 four-word combinations, too many to scan reliably by eye, so work systematically:

1. For each of the 16 words, list its senses, subjects and wordplay properties (part of speech, hidden words, prefixes and suffixes, homophones, phrase completions, anagrams).
2. Invert the list: for each property, collect every word that shares it.
3. Treat any property shared by four or more words as a candidate alternative group, and adjudicate it with section B.
4. In particular, check for synonyms spanning groups, a shared unintended subject, other words that also satisfy the Purple mechanism, words forming phrases with a common word, and words fitting another group's description.
5. Simulate an experienced solver: list the first three groupings they would try, and adjudicate each with section B.

Apply ordinary human standards; not every conceivable association counts. But a genuinely uncertain one does, under section B's tie-break.

## D. Difficulty validation

Check whether the colour assignments make sense.

- Yellow should be immediately recognisable.
- Green should require some thought but remain accessible.
- Blue should require more specific knowledge or recognition.
- Purple should require lateral thinking or wordplay.

Do not make Purple difficult merely by choosing obscure words.

## E. Semantic diversity validation

Check that the categories are genuinely different.

A puzzle with two categories about the same subject is generally inferior, even if both groups are technically valid.

---

# 7. Candidate scoring

Score each candidate out of 100.

| Criterion | Weight |
|---|---:|
| Category validity | 20 |
| Purple wordplay quality | 15 |
| Cross-contamination quality | 25 |
| Category diversity | 10 |
| Difficulty progression | 10 |
| Grid arrangement | 5 |
| Resistance to alternative solutions | 15 |

A candidate should score at least 80 before being presented as a finished puzzle.

Category validity and uniqueness are hard requirements: a high score elsewhere cannot compensate for either failing. Any valid alternative or level-3 association (section 6B) disqualifies the candidate outright.

Cross-contamination rewards level-1 and level-2 associations that pass section 6B. Level-0 associations score poorly: a safe puzzle with no pull is not a good puzzle.

If the puzzle fails validation, revise it rather than lowering the standard.

---

# 8. Output format

When presenting a candidate, use the following structure.

## Puzzle N

Present the 16 words in a shuffled 4 × 4 grid.

Do not display category names or hints alongside the grid.

## Intended solution

| Colour | Category description | Four words |
|---|---|---|
| Yellow | Category name | WORD, WORD, WORD, WORD |
| Green | Category name | WORD, WORD, WORD, WORD |
| Blue | Category name | WORD, WORD, WORD, WORD |
| Purple | Category name | WORD, WORD, WORD, WORD |

## Cross-contamination analysis

Explicitly identify:
- The Purple seed words.
- The misleading associations they create.
- The intended red-herring placements.
- Any secondary cross-category associations.

## Validation report

Include:
- Confirmation of 16 unique words.
- Confirmation of four valid groups.
- Confirmation of a consistent Purple mechanism.
- Red-herring adjudication: for each tempting association, its level (section 6B) and the reason it fails the rule test.
- Any plausible alternative groupings discovered, and why each was rejected.
- Any reliance on global resolution.
- Any weaknesses or questionable category memberships.

Be honest about weaknesses. Do not claim a puzzle is validated if it has not passed the checks.

## Selection note

In one or two sentences, say that this puzzle was chosen from three internal candidates and why it beat them (for example, "Candidate B had a level-3 association; Candidate C scored lower on cross-contamination"). Do not display the rejected candidates.

## Documents and playable HTML

- **Markdown document or collection:** when asked to write a puzzle to a file, or add one to an existing puzzle collection, follow [references/markdown-format.md](references/markdown-format.md) exactly.
- **Playable HTML page:** on request, turn a puzzle from such a document into a working NYT-style game by running `python3 scripts/md_to_html.py <doc.md> [--puzzle N] [-o out.html]` from this skill's folder. Do not hand-write the game; see [references/html-game.md](references/html-game.md).
- **Printable PDF:** on request, lay out puzzles from such a document 8 per A4 sheet (puzzles on the front, mirrored solutions on the back, cut lines between cards) by running `python3 scripts/md_to_pdf.py <doc.md> [--puzzles 1-8] [-o out.pdf]`. See [references/print-pdf.md](references/print-pdf.md), and pass on its printing instructions.

---

# 9. Generation strategy: best of three

For every puzzle presented, construct **three complete candidates internally** and present only the best. A request for N puzzles therefore requires 3N internal candidates.

1. Choose three distinct Purple concepts, using different mechanisms, for each puzzle to be presented.
2. Build each into a complete candidate (sections 2–5).
3. Validate all three fully (section 6). Section 6B is the decisive gate: eliminate any candidate with a valid alternative or level-3 association, however clever.
4. Score the survivors (section 7).
5. Select the highest-scoring survivor. Break ties in favour of the cleanest red-herring adjudication (strong level-1 and level-2 pulls, no borderline verdicts), then cross-contamination quality.
6. If no candidate survives, repair the most promising one by replacing offending words and re-validating, or build a fresh candidate. Never present a failed candidate, and never relax the gate to fill a quota.
7. Present the winner using section 8, without showing rejected candidates.

Avoid reusing the same Purple mechanism or category combinations repeatedly, both across the three internal candidates and across a batch.

Variety is important.

---

# 10. Fundamental design philosophy

Remember these principles:

**A Connections puzzle is not four independent groups of words. It is a carefully engineered network of competing associations.**

The best puzzles have:

- Four independently valid categories.
- One particularly clever Purple connection.
- Three deliberate cross-contamination opportunities.
- Words that seem to belong in multiple places.
- A grid arrangement that reinforces the confusion.
- Exactly one intended solution.

The objective is to make the player think they have spotted the pattern, only to discover that they have been led astray.

**Construct Purple first. Cross-contaminate horizontally. Arrange vertically. Validate adversarially.**

Never sacrifice a legitimate category or a unique solution just to create a clever red herring.

The hardest judgement is not finding associations but distinguishing a tempting red herring from a genuinely valid alternative. When in doubt, treat it as an alternative and revise.