# Project Progress

## Status: Skill Build Phase

We are building the tooling before translating any content. No SRD files have been translated yet.

---

## Tasks

### Phase 0 — Tooling (current)

- [ ] **Build `bdp-ttrpg-translation` skill** — multi-agent EN→ES pipeline with glossary integration, castellano de España rules, gender alternation, and Jekyll/Markdown preservation. See `skill-plan.md` for full spec.
  - [ ] Write `~/.claude/skills/bdp-ttrpg-translation/SKILL.md`
  - [ ] Write `references/castellano-rules.md`
  - [ ] Write `references/gender-alternation.md`
  - [ ] Write `references/markdown-preservation.md`
  - [ ] Write `references/glossary-integration.md`
- [ ] **Update `CLAUDE.md`** — add instructions for invoking the skill once it exists
- [ ] **Bootstrap `GLOSSARY.md`** — seed with core BDP game terms before first translation run

### Phase 1 — Translation (not started)

Files to translate, in `nav_order` sequence:

| File | nav_order | Gender | Status |
|------|-----------|--------|--------|
| index.md | — | — | not started |
| introduction.md | 1 | — | not started |
| basic-principles.md | 2 | — | not started |
| rules.md | 3 | — | not started |
| combat.md | 4 | — | not started |
| character-creation.md | 5 | — | not started |
| character-improvement.md | 6 | — | not started |
| careers-skills.md | 7 | — | not started |
| weapons-armor-gear.md | 8 | — | not started |
| armor-gear.md | 9 | — | not started |
| magic.md | 10 | — | not started |
| complex-tasks.md | 11 | — | not started |
| social-conflict.md | 12 | — | not started |
| wilderness.md | 13 | — | not started |
| dungeons.md | 14 | — | not started |
| settlements.md | 15 | — | not started |
| running-adventures.md | 16 | — | not started |
| friends-foes-monsters.md | 17 | — | not started |
| expansions-modules-dungeons.md | 18 | — | not started |
| tools-tables.md | 19 | — | not started |
| resources.md | 20 | — | not started |
| credits-acknowledgements.md | 21 | — | not started |

Gender column will be filled in once the alternation sequence is assigned (done at Phase 1 start).

---

## Decisions Log

| Date | Decision |
|------|----------|
| 2026-04-16 | Decided to build skills before translating any content |
| 2026-04-16 | Skill ecosystem research complete (`skill_build_report.md`) |
| 2026-04-16 | Skill plan written (`skill-plan.md`) |
| 2026-04-16 | Translation rules moved to `context/translation-rules.md` for progressive disclosure |
