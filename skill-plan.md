# BDP Translation Project — Skill Build Plan

## Overview

Before translating any content, we build the skills that will govern every translation session. Skills encode the project rules (register, glossary authority, gender alternation, Markdown preservation) so they don't need to be re-stated in conversation.

---

## Skills to Build

### 1. `bdp-ttrpg-translation`

**Purpose:** The core translation pipeline. Orchestrates a multi-agent team to produce a reviewed, glossary-compliant EN→ES translation of a single BDP `.md` file.

**Pipeline:**
- Phase 0 (Lead): reads source file + GLOSSARY.md, builds structure manifest, flags any game terms missing from the glossary
- Phase 1 (parallel): Translator (Sonnet) produces a side-by-side EN/ES table; Glossary Verifier (Sonnet) drafts proposals for any missing terms
- Phase 1.5 (Lead pause): surfaces glossary proposals to user for approval before proceeding
- Phase 2 (Reviewer, Opus): checks glossary compliance, gender consistency, castellano de España rules, structure preservation, omissions, fabrication, calques
- Phase 3 (Revision, Sonnet): applies reviewer feedback
- Phase 4 (Lead): spot-checks, outputs final EN/ES table + session glossary summary

**References files bundled with the skill:**
- `castellano-rules.md` — register rules, tú/vosotros, RAE punctuation, banned Latinamericanisms, anti-calque list
- `gender-alternation.md` — Warden=la Guardiana (fixed), file-by-file alternation scheme, agreement cascade rules
- `markdown-preservation.md` — Jekyll front matter keys stay English, no link/path changes, heading hierarchy rules, stat-block conventions
- `glossary-integration.md` — GLOSSARY.md entry format, File register format, how to propose a new entry

**Output:** Side-by-side EN/ES markdown table, ready for review.

---

## Build Order

1. **GLOSSARY.md** — Bootstrap the project glossary with the core BDP game terms before the translation skill exists, so Phase 0 has something to read on the first run. This is not a skill; it's a project file we populate manually in session.

2. **`bdp-ttrpg-translation` skill** — Build the skill files (`SKILL.md` + 4 references). Once this exists, every translation session starts by invoking it.

---

## What We Are NOT Building (yet)

- CSV importer for community glossaries (Rolroyce Pathfinder, Mörk Borg) — add after GLOSSARY.md is populated
- Evals (`evals/evals.json`) — add after the first real translation validates the pipeline
- `.docx`/`.pdf` typesetting — the existing `translation-quality` skill handles that; BDP output is Markdown only

---

## File Locations

```
~/.claude/skills/bdp-ttrpg-translation/   ← skill (to build)
    SKILL.md
    references/
        castellano-rules.md
        gender-alternation.md
        markdown-preservation.md
        glossary-integration.md

/Users/pfontani/Workspace/BDP_translation/
    GLOSSARY.md                            ← project file (to create/populate)
    skill-plan.md                          ← this file
```
