# Translation Rules — Fixture Project (EN → ES)

> Minimal rules file for the test fixture. It exists so the `rpg-translation` skill can be
> exercised end-to-end against `source/sample-chapter.md` without cloning a real project.

## Context

- Source text: `source/sample-chapter.md` (a fake SRD chapter written for testing)
- Source language: English
- Target language: Spanish (Spain)
- Source license: n/a (original test content, MIT like the rest of this repo)

## Language and register

- Address the player as informal singular **tú**.
- Use Spanish (Spain) vocabulary; avoid Latin American regionalisms.
- Spanish punctuation norms apply: opening ¿ ¡, em-dashes for incises.

## Terminology rules

- Game terms are translated (no English loanwords) and capitalised as proper nouns.
- Term detection: capitalised game terms in the English source require a glossary entry.
- Dice notation (d6, 2d6, …) is preserved unchanged.
- Ability abbreviations: STR → FUE, with first-use-per-page expansion *Fuerza (FUE)*.

## Gendered language

- Generic player/character passages use the feminine (this fixture has one file; no
  alternation scheme needed). The Warden is always *la Guardiana*.

## Output format

- Pure translated Markdown mirroring the source structure exactly — verified by
  `.claude/skills/rpg-translation/scripts/check_structure.py`.
