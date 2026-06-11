# RPG Translation Tools

Tooling for translating tabletop RPG rulebooks/SRDs with [Claude Code](https://code.claude.com/docs/en/overview), built around three ideas:

1. **A glossary is the single source of truth.** Every game term gets one approved translation, recorded with rationale, gender/number, and usage notes. Nothing is improvised twice.
2. **You approve terminology before it ships.** New terms are *proposed* with candidates and a recommendation; translation pauses until you decide.
3. **Structure is sacred.** Markdown/Jekyll structure (front matter, headings, tables, dice notation, code spans) is verified against a manifest — the translation mirrors the source file exactly.

The first project built with these tools is a complete Spanish translation of the
[Block, Dodge, Parry v2 SRD](https://github.com/lars1808/Block-Dodge-Parry-SRD-2),
deployed at **<https://bloqueo-esquiva-parada.github.io/>**.

## How it works

The `rpg-translation` skill (in `.claude/skills/`) runs a multi-phase pipeline on one source file at a time:

| Phase | What happens |
|-------|--------------|
| 0. Preparation | Lead reads the source, your `translation-rules.md` and `GLOSSARY.md`; builds a structure manifest; lists game terms missing from the glossary |
| 1. Parallel work | A translator agent produces the first pass while a glossary agent drafts proposals for the missing terms |
| 1.5. **Your approval** | Proposals are presented to you — approve, reject, or override each term. The pipeline waits. |
| 2. Review | An independent reviewer agent checks for fabrication, omissions, structure breaks, glossary deviations, and register problems |
| 3. Revision | The translator applies the review feedback |
| 4. Delivery | Lead spot-checks and writes the final file to `projects/<slug>/output/` |

Each translation project lives in `projects/<slug>/` **as its own git repository** — `projects/*` is gitignored here (only the template is tracked), so several projects can sit side by side, each committing its glossary, progress, and translated output to its own remote while sharing one copy of the tools.

## Setup

You need [Claude Code](https://code.claude.com/docs/en/overview) installed. No prior experience required — after setup, you interact with it in plain language.

1. **Clone this repo and open it in Claude Code:**

   ```sh
   git clone https://github.com/pablofontanilla/rpg-translation-tools.git
   cd rpg-translation-tools
   claude
   ```

   The skill is auto-discovered from `.claude/skills/` — no installation step.

2. **Enable Agent Teams** (the experimental multi-agent feature the pipeline uses). Add to `~/.claude/settings.json`:

   ```json
   {
     "env": { "CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1" }
   }
   ```

   Without it the skill still works — the lead session absorbs the translator/reviewer roles itself (slower per file, same checks; this was in fact how many BDP chapters were done).

3. **Clone the project(s) you'll work on into `projects/`.** For the BDP Spanish translation:

   ```sh
   git clone https://github.com/pablofontanilla/bdp-translation-es.git projects/bdp
   ```

4. **Get the source material.** Source texts are not committed in project repos (they belong to their own repos/licenses). For BDP, clone the SRD into the tools repo root so the `projects/bdp/source` symlink resolves:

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
projects/
  _template/                      Starting point for a new translation project (tracked here)
  <slug>/                         Your project clones — each its own git repo, gitignored here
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
