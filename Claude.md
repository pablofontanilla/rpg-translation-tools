# RPG Translation Tools

## What this repo is
Scaffolding, skills, and tooling for translating tabletop RPG systems. Built to be reused across projects. Each translation project lives in `projects/<slug>/` and shares a common skill set.

## Structure

```
projects/<slug>/          One folder per translation project
  translation-rules.md    Language, register, glossary, output format rules
  PROGRESS.md             Task tracker for that project
  GLOSSARY.md             Terminology (created at project start)

skill-plan.md             Plan for the skills being built
skills/                   Skill definitions (symlinked or copied to ~/.claude/skills/)
```

## Active projects

| Slug | Full name | Status |
|------|-----------|--------|
| `bdp` | Block, Dodge, Parry v2 → Spanish | ready to translate |

## Working in this repo

**Starting a session:** Check the active project's `PROGRESS.md`. If translating, also read that project's `translation-rules.md` and `GLOSSARY.md`.

**Translating a file:** Invoke the `rpg-translation` skill with the source file path, e.g. `/rpg-translation projects/bdp/source/combat.md`. Do not translate without it. The skill reads `translation-rules.md` and `GLOSSARY.md` at runtime — keep both current.

**Adding a new project:** Create `projects/<slug>/` with `translation-rules.md` and `PROGRESS.md`. Add a row to the table above.

**Updating this file:** Keep it short. Heavy detail belongs in `projects/<slug>/` files. Update only when the repo's overall structure or active project list changes.
