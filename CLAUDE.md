# RPG Translation Tools

## What this repo is
Scaffolding, skills, and tooling for translating tabletop RPG systems. Built to be reused across projects. Each translation project lives in `projects/<slug>/` and shares a common skill set. Human-facing overview and setup instructions: `README.md`.

## Structure

```
projects/<slug>/          One folder per translation project — EACH IS ITS OWN GIT REPO,
                          gitignored by this repo (only projects/_template/ is tracked here)
  translation-rules.md    Language, register, glossary, output format rules
  GLOSSARY.md             Terminology — single source of truth
  PROGRESS.md             Task tracker for that project
  HISTORY.md              Session log + decisions record (append-only archive)
  source/                 Source Markdown (usually a symlink to a separate clone)
  output/                 Translated Markdown produced by the pipeline

projects/_template/       Copy into a fresh project repo to start a new project
.claude/skills/           Skill definitions (auto-discovered by Claude Code)
docs/research/            Background research documents
```

**Git discipline:** tooling changes (skill, template, docs) are committed in THIS repo; everything under `projects/<slug>/` is committed in that project's own repo (`cd` into it first — its `.git` and remote are separate). Never commit a project's files here.

## Active projects

| Slug | Full name | Repo | Status |
|------|-----------|------|--------|
| `bdp` | Block, Dodge, Parry v2 → Spanish | [bdp-translation-es](https://github.com/pablofontanilla/bdp-translation-es) | translation complete (21/21); site live at <https://bloqueo-esquiva-parada.github.io/> — see `projects/bdp/SITE.md` |

## Working in this repo

**Starting a session:** Check the active project's `PROGRESS.md`. If translating, also read that project's `translation-rules.md` and `GLOSSARY.md`. Do not load `HISTORY.md` unless researching a past decision.

**Translating a file:** Invoke the `rpg-translation` skill with the source file path, e.g. `/rpg-translation projects/bdp/source/combat.md`. Do not translate without it. The skill reads `translation-rules.md` and `GLOSSARY.md` at runtime — keep both current.

**Verify before running:** `projects/<slug>/` may not be cloned yet (it's gitignored), and `projects/<slug>/source/` may be a symlink to a repo that isn't cloned yet. If either doesn't resolve, tell the user what to clone (see `README.md` Setup) instead of proceeding.

**After a translation session:** Commit the session's changes (output file, `GLOSSARY.md`, `PROGRESS.md`, `HISTORY.md`) inside the project's repo — see the skill's Phase 5. Do not push unless the user asks.

**Adding a new project:** The user creates an empty repo and clones it to `projects/<slug>/`; copy `projects/_template/*` into it, fill in `translation-rules.md`, and add a row to the table above (the row, in this repo, is the only trace the project leaves here).

**Updating this file:** Keep it short. Heavy detail belongs in `projects/<slug>/` files. Update only when the repo's overall structure or active project list changes.
