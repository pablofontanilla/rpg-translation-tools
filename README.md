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

Each translation project lives in `projects/<slug>/` and carries its own configuration, so the same skill serves any source/target language pair.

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

3. **Get the source material.** Source texts are not committed here (they belong to their own repos/licenses). For the BDP project, clone the SRD into the repo root so the `projects/bdp/source` symlink resolves:

   ```sh
   git clone https://github.com/lars1808/Block-Dodge-Parry-SRD-2.git
   ```

## Start your own translation project

1. Copy the template:

   ```sh
   cp -r projects/_template projects/<your-slug>
   ```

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
  _template/                      Starting point for a new translation project
  bdp/                            Block, Dodge, Parry v2 → Spanish (complete)
    translation-rules.md          Register, terminology and formatting rules
    GLOSSARY.md                   ~500 approved terms with rationale and rejected alternatives
    PROGRESS.md                   Status tracker
    HISTORY.md                    Full session-by-session log and decisions record
    SITE.md                       How the deployed Jekyll site is operated
    output/                       The 21 translated chapters
docs/research/                    Background research (skill ecosystem survey,
                                  a 40-year history of "hireling" in Spanish RPGs, …)
CLAUDE.md                         Instructions Claude Code loads in this repo
```

## Licensing

- The **tooling** in this repository (skill, templates, docs) is MIT licensed — see `LICENSE`.
- The **translated content** in `projects/bdp/output/` is a derivative of the
  [Block, Dodge, Parry v2 SRD](https://github.com/lars1808/Block-Dodge-Parry-SRD-2)
  by Lars Huijbregts / Dice Goblin Games, and is therefore licensed
  [CC-BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) like the original.
- Translations you produce of **other** works carry whatever license those works require. Check before you publish.
