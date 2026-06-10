# Translation Rules — Block, Dodge, Parry v2

> These are the detailed instructions that govern every translation session. Originally the project CLAUDE.md; moved here for progressive disclosure.

## Context
Translating the Block, Dodge, Parry v2 SRD (CC-BY-SA 4.0, by Lars Huijbregts / Dice Goblin Games) from English to Spanish. Source: https://github.com/lars1808/Block-Dodge-Parry-SRD-2. Output will be a forked Jekyll site preserving the Just the Docs structure and markdown file layout.

## Language and register
- Target variety: **castellano de España**. Use **tú** for player-facing instructions, **vosotros** for plural. No *ustedes* except when addressing formal in-fiction NPCs.
- Avoid Latin American regionalisms (no *computadora*, *celular*, *carro*, *tomar decisiones* calqued from "take decisions", etc.).
- Natural Spanish prose is non-negotiable. Break English syntax: prefer active voice where Spanish favours it, restructure long nominal chains, split or merge sentences when clarity demands, and eliminate calques (*"hacer sentido"*, *"en orden de"*, gratuitous possessives like *"tus dados"* where Spanish would drop them).
- RAE norms for punctuation (¿¡ opening marks, em-dashes for dialogue/incises, no Oxford comma, decimal comma in numbers where appropriate).

## Glossary (authoritative source of truth)
- A project glossary of key terms lives as `GLOSSARY.md` and is the single source of truth for terminology. If a term is in the glossary, use the approved translation; do not improvise.
- The glossary is seeded from a first-pass scan of the source and grows as translation proceeds. Entries include: English term, chosen Spanish term, rejected alternatives with one-line rationale, gender/number, and any usage notes (e.g. "capitalised as proper noun", "plural is invariable").
- When a new term needs a decision, **propose** an entry with 2-3 candidates and a recommendation; do not silently add it. Wait for my approval before committing.
- When encountering a term already in the glossary, use it without re-justifying. If you believe an existing entry is wrong, flag it explicitly as a proposed revision — do not quietly deviate.
- At the end of each translation session, output a summary of glossary additions and changes made.

## Cairn alignment

BDP is a Cairn derivative. The Cairn Spanish fan translation is the alignment target for shared mechanical vocabulary.

- **Game mechanics inherited from Cairn** (ability scores, HP, Saves, and any other term BDP shares with Cairn's rule set): use the Cairn ES rendering by default, including longer multi-word forms. Brevity alone is not a reason to diverge.
- **BDP-specific content** (chapter names, design principle headings, BDP-only mechanics, descriptive prose): make independent choices. Cairn ES is informative but not binding. The goal is for a reader who knows Cairn ES to recognise shared mechanical terms — not to encounter identical chapter names or principle headings.

## Terminology rules
- Translate **all** game terms to Spanish equivalents — no English loanwords for mechanical vocabulary.
- Preserve dice notation unchanged (d20, d6, 2d4). Hispanicise ability-score abbreviations: **STR → FUE**, **DEX → DES**, **WIL → VOL**. Surface the full Spanish name on first use per page (*Fuerza (FUE)*, *Destreza (DES)*, *Voluntad (VOL)*), then use the abbreviation thereafter.
- Capitalised game terms in the source (Block, Save, Fatigue, Warden) stay capitalised in Spanish per their glossary entries.

## Gendered language
- Default generic masculine is rejected. Gender alternates across the translation to break the default pattern, but never mid-passage (switching within a paragraph damages readability in Spanish due to agreement cascades).
- Alternation scheme:
  - **Warden**: fixed as *la Guardiana* (feminine) throughout the SRD.
  - **Player examples with named characters**: pronoun follows the character's name/gender; alternate names across examples to balance representation.
  - **Abstract "a character" / "a player" passages**: alternate by `.md` file, sequentially by `nav_order`. Track which gender is active per file in `GLOSSARY.md` under a "File register" section.
  - **Plurals**: match the active gender of the file (*las jugadoras* in feminine files, *los jugadores* in masculine files).
- Adjectives, participles, and possessives must agree with the active gender for the whole passage — no mixing.
- If a passage becomes awkward under the assigned gender, reword rather than switch.

## Output format
- Output: **pure translated Markdown that mirrors the source structure exactly** — same headings, lists, tables, and code blocks in the same order and nesting. (Early sessions used a side-by-side EN/ES review table; that format was retired once the pipeline's independent review made it redundant.)
- Keep Jekyll front matter keys in English (`title:`, `nav_order:`, `parent:`); translate only the values.
- Do not modify links, image paths, or file names unless I explicitly ask.

## Working rules
- When a translation choice is non-obvious and not covered by the glossary, briefly flag the alternatives considered and why you chose one — keep it to one line unless I ask for more.
- If I push back on a choice, defend it if you think it's right; don't collapse to the first alternative I propose.
- Never reproduce original English passages in final Spanish output beyond proper nouns and preserved notation.
