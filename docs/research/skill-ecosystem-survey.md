# The Claude Skills translation ecosystem is thin, and TTRPG-specific is empty

**No existing Claude Skill fits an English-to-Spanish TTRPG translation workflow with glossary management.** The ecosystem is genuinely sparse: fewer than ten real translation skills ship in the SKILL.md format, none target Spanish as a primary pair, and none are aware of TTRPG terminology. The most useful finding is not a ready-made skill but a **pattern inheritance** — Anthropic's official `brand-guidelines` and `docx` skills and a handful of community translators (notably `CH3COOH/xcstrings-localize` and `senshinji/claude-translation-skill`) supply the scaffolding to build exactly what's needed. Expect to fork-and-extend or build from scratch, not install-and-use.

## What "Claude Skills" look like, and why that matters here

Skills are lightweight folders with a `SKILL.md` file carrying YAML frontmatter (required: `name`, `description`; optional: `license`, `allowed-tools`, `version`) plus optional `scripts/`, `references/`, and `assets/` subfolders. Anthropic published the format as the open **agentskills.io** spec in late 2025 and it's now used across claude.ai, Claude Code, and the API. Progressive disclosure is the core trick: frontmatter always lives in the system prompt, the SKILL.md body loads when the skill triggers, and `references/` files load only on demand — which maps naturally to the idea of **splitting a TTRPG glossary into weapons/spells/monsters/stat-blocks reference files** loaded as needed.

The official `anthropics/skills` repository (~118k stars, 17 skills) contains **zero translation, localization, i18n, or glossary skills**. Anthropic's Skills cookbook has no translation notebook. The only first-party multilingual guidance is a generic `build-with-claude/multilingual-support` doc page that predates Skills. So the "official" story for translation is: Anthropic hasn't shipped one.

## Candidates ranked for the EN→ES TTRPG use case

The table below covers the entire discoverable pool, ranked by fit to the requirements (glossary, Markdown preservation, EN→ES, TTRPG awareness).

| Rank | Skill | Glossary format | Markdown-safe | EN→ES | TTRPG | Stars / activity |
|---|---|---|---|---|---|---|
| 1 | **senshinji/claude-translation-skill** | JSON schema, web-researched per doc | Tables/lists preserved; frontmatter unclear | Works, not advertised | No | 0★, new |
| 2 | **CH3COOH/xcstrings-localize** | `glossary.yaml` (do_not_translate + per-lang terminology) | N/A (XLIFF/JSON) | **Yes, demoed** | No | active, small |
| 3 | **vinidlidoo/sync-translations** | `translation-learnings/<lang>.md` per-language | Jekyll/Markdown native | Trivially extensible | No | personal blog |
| 4 | **deusyu/translate-book** | None | Strong (headings, links, images) | Yes as param | No | low |
| 5 | **foreveryh tutorial-translator** (LobeHub) | Inline rules only | MDX-safe | Generic | No | LobeHub-only |
| 6 | **better-i18n/skills** | SaaS-side glossary | No (source strings) | Generic | No | 1★ |
| 7 | **openclaw bluente-translate** | Delegates to Bluente API | No | ES in code map | No | marketplace |
| 8 | **ccmate/translate** | Do-not-translate list only | Partial | Generic | No | thin |
| 9 | **daymade i18n-expert**, haniakrim21, MCP "tr" | None | No (code files) | en↔zh focus | No | varies |

**The top two deserve a closer look.** `senshinji/claude-translation-skill` is the most architecturally complete: it orchestrates a Translator (Sonnet) + Term-Researcher + Reviewer (Opus) + Revision pipeline with anti-fabrication paragraph verification, and defines a JSON glossary schema with confidence scoring. Its weaknesses are severe for this use case, though — **the glossary is rebuilt per-document from web search rather than persisted**, Chinese-pair bias in examples, and it requires the experimental `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` flag. Zero stars means zero battle-testing.

`CH3COOH/xcstrings-localize` has the **cleanest glossary file format in the entire ecosystem**: a YAML with a `do_not_translate:` list and a `terminology:` map keyed by source term with per-language target translations (including `es`). It's the format most directly transferable to TTRPG work — imagine `fighter: {es: guerrero}`, `armor_class: {es: clase de armadura}`, with `do_not_translate: [Waterdeep, Baldur's Gate, Mörk Borg]`. The problem is that the skill itself operates on Apple `.xcstrings` JSON, so only the **glossary architecture is reusable**, not the skill body.

Outside those two, `vinidlidoo/sync-translations` offers a third viable pattern: one Markdown file per target language (`translation-learnings/es.md`) that accumulates terminology, style rules, and past decisions — effectively a living glossary that grows with the project. That pattern suits TTRPG work well because canonical spell and monster translations emerge organically.

## Glossary formats — where the gaps really are

No Claude Skill supports the **industry-standard glossary formats** a localization professional would expect: no TBX (TermBase eXchange), no TMX (Translation Memory eXchange), no XLIFF-glossary import, no CSV round-tripping. The three glossary patterns that do exist are YAML (`xcstrings-localize`), ad-hoc JSON (`senshinji`), and Markdown prose (`vinidlidoo`). For a TTRPG project that may source from existing community glossaries — for example the **Rolroyce/Devir Pathfinder EN-ES glossary** or the Spanish **Mörk Borg 3PL community materials** — expect to write a one-time CSV-to-YAML converter script. That script belongs in a `scripts/` folder alongside `SKILL.md` per Anthropic's own convention.

## TTRPG translation is a clean whitespace

Across GitHub, LobeHub, SkillsMP, claudeskills.info, AwesomeSkill.ai, MCP Market, openclaw, and Hugging Face skills, **zero skills combine translation with TTRPG awareness**. TTRPG Claude Skills do exist — `nicmarti/skills-weaver` is a D&D 5.2 DM engine with bilingual EN/FR adventure journaling, and there's an RPG session summarizer on MCP Market — but they're gameplay tools, not translation pipelines. Reddit (r/ClaudeAI, r/rpg, r/dndnext, r/osr) shows no discoverable discussion of this intersection. Hacker News threads about Skills (including Simon Willison's influential October 2025 post) never touch translation. The localization trade press (Slator, Multilingual) covers Claude as a model but not Skills-as-TM-layer. **MachineTranslation.com explicitly notes "Claude does not have a native glossary or translation memory feature"** — which is precisely the gap a Skill is meant to fill.

## Official patterns that are actually useful for building this

Though Anthropic ships no translation skill, three official skills are **direct architectural precedents** for a glossary-driven translator:

- **`brand-guidelines`** is the canonical style-enforcement pattern. It names canonical attribute values (hex colors, typography with fallbacks) and instructs Claude to apply them consistently. Swap "color palette" for "terminology list" and the structure is identical. Its `description` field is also a model of "pushy" triggering language.
- **`docx`** demonstrates find-and-replace workflows, tracked-changes handling via `pandoc --track-changes=all`, and a `scripts/accept_changes.py` helper — all directly applicable to a translation review loop.
- **`doc-coauthoring`** codifies a three-stage workflow (Context Gathering → Refinement → Reader Testing with subagents) that maps cleanly onto Draft → Glossary-Enforce → Native-Speaker QA.

The **`skill-creator`** meta-skill provides the eval-driven development scaffold (`evals/evals.json`, `improve_description.py`, `run_loop.py`) — use it to iterate a TTRPG translation skill against test prompts that verify canonical term usage.

## Recommendation: build custom, with clear inheritance

**Build your own skill.** Nothing off the shelf meets the requirements, and the nearest candidates require enough surgery that forking offers little advantage over starting fresh with their patterns in mind. Concretely:

1. **Adopt `CH3COOH/xcstrings-localize`'s `glossary.yaml` format** as your terminology file. It's the only portable, human-editable glossary precedent in the ecosystem. Structure it with `do_not_translate:`, `terminology:` (core game terms), and optional `style:` (register, tú vs. usted, es-ES vs es-LA choices).
2. **Model the `SKILL.md` body on `brand-guidelines`**: a pushy third-person `description` packed with trigger keywords ("TTRPG", "RPG", "D&D", "Pathfinder", "Mörk Borg", "translate", "Spanish", "español", "localize"), plus imperative instructions and explicit negative triggers ("Do NOT translate proper nouns listed in glossary.yaml").
3. **Split the glossary via progressive disclosure** — core terms inline or in `references/glossary-core.yaml`; larger domain chunks in `references/glossary-spells.yaml`, `references/glossary-monsters.yaml`, `references/stat-blocks-es.md` loaded on demand. This matches how `pdf` splits out `forms.md` and how `claude-api` bundles eight language references.
4. **Optionally layer `senshinji`'s review architecture** if quality matters more than speed: a Translator pass followed by a Reviewer subagent that checks glossary adherence and Markdown structure preservation (frontmatter, headings, tables, code blocks, stat-block formatting).
5. **Add `scripts/` for determinism**: a glossary-consistency checker, a CSV-importer for ingesting the Rolroyce Pathfinder glossary or community Mörk Borg terminology, and a Markdown-structure validator that ensures headings and tables survive translation unchanged.
6. **Write `evals/evals.json`** with TTRPG-specific test prompts — translate a stat block, translate a spell description with rules references, translate italicized flavor text — and iterate with `skill-creator`'s `run_loop.py`.

## Bottom line

The Claude Skills ecosystem in April 2026 has a **functioning but immature translation layer, a nearly empty EN→ES shelf, and a completely empty TTRPG shelf.** The good news: Anthropic's own skill conventions (especially `brand-guidelines` and `docx`) and two community translators (`CH3COOH/xcstrings-localize` for glossary format, `senshinji/claude-translation-skill` for multi-agent review) give you every structural piece you need. You are not reinventing — you are **assembling three proven patterns into a niche that nobody has filled yet**. Given the quality of community-maintained Spanish TTRPG glossaries already in existence (Rolroyce Pathfinder, Unlucky Tales Mörk Borg), a well-packaged TTRPG EN→ES skill would likely be the first of its kind and immediately useful to the Spanish-speaking TTRPG community.