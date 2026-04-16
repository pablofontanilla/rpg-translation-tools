# Skill Build Plan

## Overview

Before translating any content, we build the skills that govern every translation session. Skills encode the project rules (register, glossary authority, Markdown preservation, output format) so they don't need to be re-stated in conversation. Skills are designed to be reusable across projects — project-specific configuration (glossary, register, gender rules) is passed in at invocation time, not baked into the skill.

---

## Skills to Build

### 1. `rpg-translation`

**Purpose:** Core translation pipeline. Orchestrates a multi-agent team to produce a reviewed, glossary-compliant translation of a single RPG Markdown file, from any source language to any target language.

**Configurable per project:**
- Source and target language
- Path to the project's `GLOSSARY.md`
- Path to the project's `translation-rules.md` (register, punctuation norms, gendered language scheme, banned forms)
- Output format (default: side-by-side EN/ES markdown table)

**Pipeline:**
- Phase 0 (Lead): reads source file + project `GLOSSARY.md` + `translation-rules.md`, builds structure manifest, flags any game terms missing from the glossary
- Phase 1 (parallel): Translator (Sonnet) produces side-by-side translation; Glossary Verifier (Sonnet) drafts proposals for any missing terms
- Phase 1.5 (Lead pause): surfaces glossary proposals to user for approval before proceeding
- Phase 2 (Reviewer, Opus): checks glossary compliance, register rules, structure preservation, omissions, fabrication, style
- Phase 3 (Revision, Sonnet): applies reviewer feedback
- Phase 4 (Lead): spot-checks, outputs final translation + session glossary summary

**References files bundled with the skill:**
- `markdown-preservation.md` — Jekyll/Markdown structure rules (front matter, headings, links, stat blocks)
- `glossary-integration.md` — GLOSSARY.md entry format, proposal protocol, File register format

Project-specific rules (register, gender, punctuation) are loaded at runtime from the project's own `translation-rules.md` — they are not bundled into the skill.

**Output:** Side-by-side source/translation markdown table, ready for review.

---

## Build Order

1. **Project `GLOSSARY.md`** — Bootstrap the active project's glossary with core game terms before the first translation run. Not a skill; created manually per project.
2. **`rpg-translation` skill** — Build `SKILL.md` + 2 reference files. Once built, all translation sessions start by invoking it.

---

## What We Are NOT Building (yet)

- CSV importer for community glossaries — add after each project's `GLOSSARY.md` is populated
- Evals (`evals/evals.json`) — add after the first real translation validates the pipeline
- `.docx`/`.pdf` typesetting — the existing `translation-quality` skill handles that; RPG output here is Markdown only

---

## File Locations

```
~/.claude/skills/rpg-translation/     ← skill (to build)
  SKILL.md
  references/
    markdown-preservation.md
    glossary-integration.md

projects/<slug>/
  GLOSSARY.md                         ← per-project (to create at project start)
  translation-rules.md                ← per-project (already exists for bdp)
```
