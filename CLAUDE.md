# Anki Card Creation

## File Format

- Tab-separated `.txt` files: `front<TAB>back<TAB>id` per line.
- Each card has a stable 8-character hex ID (third column). This preserves study progress when the front or back is edited.
- When adding new cards, generate a random 8-char hex ID (e.g. `a3f1b2c4`).
- Use nested decks via `::` in the filename (e.g. `Formulas::Calculus::Derivatives.txt`).
- One file per subdeck.

## Card Design

- One fact, formula, or concept per card.
- Front: question or prompt. Back: answer.
- Keep cards simple — split anything that covers more than one idea.

## Deck Organization

- Group related cards into nested subdecks by topic.
- Name files descriptively using the `Parent::Child::Subtopic` convention.

---

# Maths-Specific Rules

## Source of Truth

- Use `Mathe Formel Sammlung.pdf` as the primary source for formulas.
- Additional cards beyond the PDF are allowed, but never contradict the PDF's notation or conventions.
- Keep the format and structure close to the PDF.

## Language

- The user is transitioning from German to English maths terminology.
- On the front of every card, include both the German and English name (e.g. "Kettenregel / Chain Rule").

## Formatting

- Use LaTeX/MathJax for all mathematical expressions.
- Inline math: `\( ... \)`
- Use `\dfrac` for fractions and `\displaystyle` for integrals/sums to keep them readable.
- Use regular spaces to separate conditions from formulas (e.g. "für / for \(q \neq -1\)"). Do not use `&nbsp;` — Anki renders it as literal text.
- Use `<br>` for line breaks within a cell when a formula has multiple cases.

## Building the Deck

- Run `.venv/bin/python build_deck.py` to generate `Formulas.apkg` from all `Formulas::*.txt` files.
- Import `Formulas.apkg` into Anki via File → Import.
- Rebuild after any card edits by re-running the script.
