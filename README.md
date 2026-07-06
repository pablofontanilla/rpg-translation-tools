# RPG Translation Tools

Tooling for translating tabletop RPG rulebooks/SRDs with [Claude Code](https://code.claude.com/docs/en/overview), built around three ideas:

1. **A glossary is the single source of truth.** Every game term gets one approved translation, recorded with rationale, gender/number, and usage notes. Nothing is improvised twice.
2. **You approve terminology before it ships.** New terms are *proposed* with candidates and a recommendation; translation pauses until you decide.
3. **Structure is sacred.** Markdown/Jekyll structure (front matter, headings, tables, dice notation, code spans) is verified deterministically by a script, not by judgement — the translation mirrors the source file exactly or it doesn't ship.

The first project built with these tools is a complete Spanish translation of the
[Block, Dodge, Parry v2 SRD](https://github.com/lars1808/Block-Dodge-Parry-SRD-2),
deployed at **<https://bloqueo-esquiva-parada.github.io/>**.

## How it works

The `rpg-translation` skill (in `.claude/skills/`) runs a multi-phase pipeline on one source file at a time:

| Phase | What happens |
|-------|--------------|
| 0. Setup | Claude reads the source, your `translation-rules.md` and `GLOSSARY.md` |
| 1. **Your approval** | Game terms missing from the glossary are *proposed* (candidates + a recommendation) and presented to you — approve, reject, or override each. Translation doesn't start until you decide. |
| 2. Translation | The file is translated against the now-complete glossary (long files are split at section boundaries), then verified by `check_structure.py` (headings, tables, dice notation, URLs and a dozen other invariants must match the source exactly) and `check_glossary.py` (approved terms used, banned forms absent) |
| 3. Review | A semantic review pass checks for fabrication, omissions, glossary deviations, and register problems |
| 4. Revision | Review fixes are applied; the structure check runs again |
| 5. Delivery | The final file is written to `projects/<slug>/output/`; glossary, progress and history files are updated and committed in the project repo |

For batch work, run a **harvest** first: `/rpg-translation harvest projects/<slug>` scans every pending file and consolidates all terminology proposals into one approval session, filling the glossary up front. After that, per-file translations run without stopping — append `unattended` for headless/cron runs; a file that still hits an unapproved term is blocked (nothing ships to `output/`) and queued for the next harvest. To batch-drive the queue itself, `/rpg-translation next projects/<slug>` translates the next pending file from `PROGRESS.md` unattended (resuming an interrupted file first) — one file per invocation, so it's the unit a `claude -p "/rpg-translation next projects/<slug>"` cron job, a `/loop`, or a `/schedule` run calls until nothing is pending.

Each translation project lives in `projects/<slug>/` **as its own git repository** — `projects/*` is gitignored here (only the template is tracked), so several projects can sit side by side, each committing its glossary, progress, and translated output to its own remote while sharing one copy of the tools.

## Setup

You need [Claude Code](https://code.claude.com/docs/en/overview) installed. No prior experience required — after setup, you interact with it in plain language.

1. **Clone this repo and open it in Claude Code:**

   ```sh
   git clone https://github.com/pablofontanilla/rpg-translation-tools.git
   cd rpg-translation-tools
   claude
   ```

   The skill is auto-discovered from `.claude/skills/` — no installation step, no special
   configuration. (Python 3 is needed for the structure-check script; it's stdlib-only.)
   To verify the setup, run `bash tests/run-tests.sh`, or try the skill end-to-end on the
   bundled fixture: `/rpg-translation tests/fixture/source/sample-chapter.md`.

2. **Clone the project(s) you'll work on into `projects/`.** For the BDP Spanish translation:

   ```sh
   git clone https://github.com/pablofontanilla/bdp-translation-es.git projects/bdp
   ```

3. **Get the source material.** Source texts are not committed in project repos (they belong to their own repos/licenses). For BDP, clone the SRD into the tools repo root so the `projects/bdp/source` symlink resolves:

   ```sh
   git clone https://github.com/lars1808/Block-Dodge-Parry-SRD-2.git
   ```

## Start your own translation project

1. Create an empty repo for your project (on GitHub or anywhere) and clone it into `projects/`:

   ```sh
   git clone <your-project-repo-url> projects/<your-slug>
   cp projects/_template/* projects/<your-slug>/
   ```

   Your project's commits (glossary decisions, progress, translated files) go to its own repo; the tools repo never sees them.

2. Fill in `projects/<your-slug>/translation-rules.md` — source/target language, register rules, terminology policy, anything the translator must obey. The template walks you through it. This file is the *only* place language-specific rules live; the skill reads it at runtime.

3. Put (or symlink) the source Markdown files at `projects/<your-slug>/source/`.

4. Seed `GLOSSARY.md` with the core game terms, or just start translating and approve terms as they're proposed.

5. In Claude Code, ask:

   ```
   /rpg-translation projects/<your-slug>/source/<some-chapter>.md
   ```

   One file per session works best. The skill updates `PROGRESS.md` as it goes.

## Repository tour

```
.claude/skills/rpg-translation/   The translation pipeline skill (+ reference docs)
  scripts/check_structure.py      Deterministic source-vs-translation structure checker
  scripts/check_glossary.py       Deterministic glossary-compliance checker (second ship-gate)
  scripts/next_file.py            Batch driver: picks the next pending file from PROGRESS.md
projects/
  _template/                      Starting point for a new translation project (tracked here)
  <slug>/                         Your project clones — each its own git repo, gitignored here
tests/                            Checker self-test + a miniature fixture project
docs/research/                    Background research (skill ecosystem survey,
                                  a 40-year history of "hireling" in Spanish RPGs, …)
CLAUDE.md                         Instructions Claude Code loads in this repo
```

A project repo contains `translation-rules.md` (register/terminology policy), `GLOSSARY.md`
(approved terms — the single source of truth), `PROGRESS.md`, `HISTORY.md` (session log +
decisions), and `output/` (the translated files). Worked example:
[bdp-translation-es](https://github.com/pablofontanilla/bdp-translation-es) — the complete
Block, Dodge, Parry v2 → Spanish project (~500-term glossary, 21 chapters).

## Licensing

- The **tooling** in this repository (skill, templates, docs) is MIT licensed — see `LICENSE`.
- **Translated content lives in each project's own repo and carries the source text's license.**
  For example, [bdp-translation-es](https://github.com/pablofontanilla/bdp-translation-es) is a
  derivative of the CC-BY-SA 4.0 BDP SRD and is therefore
  [CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) itself. Check your source's
  license before you publish.
