# Translation Rules — <Project Name>

> Fill in every section. The `rpg-translation` skill reads this file at the start of every
> session and passes the rules to the translator and reviewer agents — anything not written
> here will be improvised. The BDP project (`projects/bdp/translation-rules.md`) is a complete
> worked example for English → Spanish (Spain).

## Context

<!-- What are you translating, from where, under what license, and what's the output for?
Example: "Translating the Foo SRD (CC-BY 4.0, by Jane Doe) from English to French. Output
will be a forked Jekyll site preserving the source structure." -->

- Source text:
- Source language:
- Target language (and regional variety, if it matters):
- Source license:

## Language and register

<!-- The rules a careful human translator would need. Typical decisions:
- Form of address for player-facing instructions (formal/informal, singular/plural)
- Regional variety to target, and regionalisms to ban
- Punctuation norms of the target language that differ from the source's
- "Natural prose is non-negotiable": which calques and source-syntax habits to break -->

## Glossary (authoritative source of truth)

- A project glossary of key terms lives as `GLOSSARY.md` and is the single source of truth
  for terminology. If a term is in the glossary, use the approved translation; do not improvise.
- Entries include: source term, chosen translation, rejected alternatives with one-line
  rationale, gender/number, and usage notes.
- When a new term needs a decision, **propose** an entry with 2-3 candidates and a
  recommendation; do not silently add it. Wait for approval before committing.
- When encountering a term already in the glossary, use it without re-justifying. If you
  believe an existing entry is wrong, flag it explicitly as a proposed revision.
- At the end of each session, output a summary of glossary additions and changes.

## Alignment with existing translations (optional)

<!-- If the game derives from another system with an established translation in your target
language, decide here whether shared mechanical vocabulary should match it.
Example from BDP: "mechanics inherited from Cairn use the Cairn ES rendering; BDP-specific
content makes independent choices." Delete this section if not applicable. -->

## Terminology rules

<!-- Typical decisions:
- Term detection: how does the skill recognise a glossary-needing term in THIS source?
  Default for English sources: capitalised game terms. Other languages need other criteria
  (German capitalises every noun; some sources don't capitalise game terms at all) — also
  list recurring lowercase mechanics vocabulary (e.g. "round", "save") that needs entries.
- Are game terms translated, or kept as source-language loanwords?
- What happens to ability-score abbreviations (STR/DEX/...)? Translated abbreviations need
  a first-use-per-page expansion rule.
- Dice notation (d20, 2d6) should normally be preserved unchanged.
- Capitalisation convention for game terms in the target language. -->

## Gendered language (optional)

<!-- Only relevant for target languages with grammatical gender. Decide:
- How to handle generic "a player / a character" passages (default masculine? alternation
  by file? doublets?). If alternating, define the scheme and track assignments in a
  "File register" section of GLOSSARY.md.
- Any fixed-gender terms (BDP example: the Warden is always *la Guardiana*).
- Agreement rule: never switch gender mid-passage; reword instead.
Delete this section if not applicable. -->

## Output format

- Output is pure translated Markdown that mirrors the source structure exactly — same
  headings, lists, tables, code blocks, in the same order and nesting.
- Keep front matter keys in the source language (`title:`, `nav_order:`, …); translate
  only the values.
- Do not modify links, image paths, or file names unless explicitly asked.

## Working rules

- When a translation choice is non-obvious and not covered by the glossary, briefly flag
  the alternatives considered and why one was chosen — one line each.
- If the user pushes back on a choice, defend it if you think it's right; don't collapse
  to the first alternative proposed.
- Never reproduce source-language passages in the final output beyond proper nouns and
  preserved notation.
