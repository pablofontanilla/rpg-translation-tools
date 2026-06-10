# RPG Translation Tools

## What this repo is
Scaffolding, skills, and tooling for translating tabletop RPG systems. Built to be reused across projects. Each translation project lives in `projects/<slug>/` and shares a common skill set. Human-facing overview and setup instructions: `README.md`.

## Structure

```
projects/<slug>/          One folder per translation project
  translation-rules.md    Language, register, glossary, output format rules
  GLOSSARY.md             Terminology — single source of truth
  PROGRESS.md             Task tracker for that project
  HISTORY.md              Session log + decisions record (append-only archive)
  source/                 Source Markdown (usually a symlink to a separate clone)
  output/                 Translated Markdown produced by the pipeline

projects/_template/       Copy this to start a new project
.claude/skills/           Skill definitions (auto-discovered by Claude Code)
docs/research/            Background research documents
```

## Active projects

| Slug | Full name | Status |
|------|-----------|--------|
| `bdp` | Block, Dodge, Parry v2 → Spanish | translation complete (21/21); site live at <https://bloqueo-esquiva-parada.github.io/> — see `projects/bdp/SITE.md` |

## Working in this repo

**Starting a session:** Check the active project's `PROGRESS.md`. If translating, also read that project's `translation-rules.md` and `GLOSSARY.md`. Do not load `HISTORY.md` unless researching a past decision.

**Translating a file:** Invoke the `rpg-translation` skill with the source file path, e.g. `/rpg-translation projects/bdp/source/combat.md`. Do not translate without it. The skill reads `translation-rules.md` and `GLOSSARY.md` at runtime — keep both current.

**Verify before running:** `projects/<slug>/source/` may be a symlink to a repo that isn't cloned yet. If it doesn't resolve, tell the user what to clone (see `README.md` Setup) instead of proceeding.

**Adding a new project:** Copy `projects/_template/` to `projects/<slug>/`, fill in `translation-rules.md`, and add a row to the table above.

**Updating this file:** Keep it short. Heavy detail belongs in `projects/<slug>/` files. Update only when the repo's overall structure or active project list changes.
