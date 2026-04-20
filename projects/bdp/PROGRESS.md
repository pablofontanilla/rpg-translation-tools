# BDP — Project Progress

## Status: Phase B in progress (7/21 files saved)

**Last session (2026-04-20):** Translated `character-improvement.md` (nav_order 6, fem.). 8 new glossary entries: *Avezado/Avezada* (Adept — combat/advancement tier, fills TBD); *Curtido/Curtida* (Seasoned — fills TBD, uses the reservation from Wizened entry); *Experto/Experta* (Expert — fills TBD, capitalised tier distinct from lowercase descriptive); *Tirada de Salvación Crucial* (Crucial Save); *Paso/Pasos* (Step/Steps — Complex Task sub-unit); *entrenamiento de combate general/básico/avanzado* (3 HP-training procedure labels). 3 critical fixed (Guerrera Montada; PJ masculine throughout; unas monedas agreement), 7 major fixed (herradoras→herreras; soldadas ambiguity; saqueadoras typo; arácnidos→gente araña; ganzuera→forzadora de cerraduras; pleonasm; em-dash). 0 fabrication, 0 omissions. Output saved to `projects/bdp/output/character-improvement.md`.

**Next session — start here:**
1. Translate **`careers-skills.md`** (nav_order 7, masc.) via `/rpg-translation projects/bdp/source/careers-skills.md`.
2. Continue in `nav_order` sequence. One file per session.

**Translation-time reminders:**
- `dungeons.md` Flux Space paragraph → cut entirely, do not translate.
- Any new TBD term hit during translation → propose-then-approve via the existing protocol; many TBDs in `GLOSSARY.md` (Conditions, Damage Types, Wound Severity, Weapon Properties, Armor, etc.) are deliberately deferred to per-file work.

Full plan: `~/.claude/plans/let-s-plan-the-translation-toasty-barto.md`.

---

## Tasks

### Phase 0 — Tooling + Setup (complete)

- [x] **Build `rpg-translation` skill** — reusable multi-agent pipeline; project rules loaded from `translation-rules.md` at runtime. See root `skill-plan.md` for full spec.
  - [x] Write `~/.claude/skills/rpg-translation/SKILL.md`
  - [x] Write `references/markdown-preservation.md`
  - [x] Write `references/glossary-integration.md`
- [x] **Update `CLAUDE.md`** — add instructions for invoking the skill once it exists
- [x] **Bootstrap `GLOSSARY.md`** — seed with core BDP game terms before first translation run
- [x] **Symlink source directory** — `projects/bdp/source` → `../../Block-Dodge-Parry-SRD-2`
- [x] **Drop `armor-gear.md`** from task list — not present in source; coverage lives in `weapons-armor-gear.md`

### Phase A — Glossary Sprint (in progress)

- [x] Scan all 21 source files and produce proposals for the five sprint sections: Core Mechanics, Character Stats, Combat Actions and Turns, Arcane Magic, Divine Magic → output at `glossary-proposals.md` (done inline on 2026-04-17; Sonnet sub-agent hung, switched to direct Grep/Read)
- [x] Review the fan Spanish translation of Cairn linked from the official Cairn repo (https://github.com/yochaigal/cairn). Verified URL: https://es.cairnrpg.com/cairn-srd/cairn-srd-europa/ (Europa variant, single-page Jekyll/Just-the-Docs). Findings + per-term annotations recorded in `glossary-proposals.md` (sections 1–4 inline; new section 6 for parking-lot terms). MD/DM unblocked — see Decisions Log.
- [x] Approve proposals in 5 category batches (all approved 2026-04-17)
  - [x] Batch 1 — Core Mechanics (Save head: *Tirada de Salvación* per Cairn long form)
  - [x] Batch 2 — Character Stats (HP head: *Protección contra Golpes* per Cairn)
  - [x] Batch 3 — Combat Actions and Turns (Vantage Point → *Atalaya*; combat.md:180 "Stunts & Maneuvers" needs translation-time rewording with synonyms)
  - [x] Batch 4 — Arcane Magic (MD → DM; Empower reclassified to Divine Magic; Flux Space withdrawn — cut paragraph from `dungeons.md` at translation time)
  - [x] Batch 5 — Divine Magic (Empower moved in from Arcane; Boost Morale moved out to Exploration & Travel)
- [x] Commit approved entries to `GLOSSARY.md` (all five batches committed; FD/DF row added mirroring MD/DM)
- [x] Fill File register with gender assignments for all 21 files (odd nav_order → masc, even → fem; `index.md` → —)

### Phase B — Translation (in progress)

Files to translate, in `nav_order` sequence:

| File | nav_order | Gender | Status |
|------|-----------|--------|--------|
| index.md | — | — | complete — output saved (2026-04-19) |
| introduction.md | 1 | masc. | complete — output saved (2026-04-19) |
| basic-principles.md | 2 | fem. | complete — output saved (2026-04-19) |
| rules.md | 3 | masc. | complete — output saved (2026-04-19) [re-run] |
| combat.md | 4 | fem. | complete — output saved (2026-04-19) |
| character-creation.md | 5 | masc. | complete — output saved (2026-04-19) |
| character-improvement.md | 6 | fem. | complete — output saved (2026-04-20) |
| careers-skills.md | 7 | masc. | not started |
| weapons-armor-gear.md | 8 | fem. | not started |
| magic.md | 10 | fem. | not started |
| complex-tasks.md | 11 | masc. | not started |
| social-conflict.md | 12 | fem. | not started |
| wilderness.md | 13 | masc. | not started |
| dungeons.md | 14 | fem. | not started |
| settlements.md | 15 | masc. | not started |
| running-adventures.md | 16 | fem. | not started |
| friends-foes-monsters.md | 17 | masc. | not started |
| expansions-modules-dungeons.md | 18 | fem. | not started |
| tools-tables.md | 19 | masc. | not started |
| resources.md | 20 | fem. | not started |
| credits-acknowledgements.md | 21 | masc. | not started |

Gender column will be filled in during Phase A (all at once, from nav_order parity).

---

## Decisions Log

| Date | Decision |
|------|----------|
| 2026-04-16 | Decided to build skills before translating any content |
| 2026-04-16 | Skill ecosystem research complete (`skill_build_report.md`) |
| 2026-04-16 | Skill plan written (`skill-plan.md`) |
| 2026-04-16 | Translation rules moved to `context/translation-rules.md` for progressive disclosure |
| 2026-04-17 | Translation strategy set: hybrid glossary sprint (5 core categories) + per-file translation in nav_order, one file per session |
| 2026-04-17 | Source files symlinked at `projects/bdp/source/`; `armor-gear.md` dropped (absent from source, covered by `weapons-armor-gear.md`) |
| 2026-04-17 | Ability abbreviations Hispanicised: STR→FUE, DEX→DES, WIL→VOL. `translation-rules.md` and `GLOSSARY.md` Character Stats rows updated. Policy: no English-abbreviation preservation for BDP-specific terms. |
| 2026-04-17 | Weapon-property *Counter X* → **Contra (X)** (Spanish fencing term). Approved directly, pre-empting Weapon Properties sprint. Prevents collision with Fight Back → *Contraataque*. |
| 2026-04-17 | MD/DM abbreviation for Magic Dice deferred until Cairn fan translation is reviewed (next session). Faith Dice abbreviation will mirror whatever is chosen for MD. |
| 2026-04-17 | Cairn ES alignment pass complete (Europa variant, https://es.cairnrpg.com/cairn-srd/cairn-srd-europa/). Major alignments confirmed: FUE/DES/VOL, Fuerza/Destreza/Voluntad, PG (revised to *Protección contra Golpes* — preposition switched from *de* to *contra* for Cairn alignment). MD/DM unblocked: Cairn has no Magic Dice (scroll-based casting), so BDP defaults to **DM (Dados de Magia)** and **DF (Dados de Fe)**. Parking-lot terms harvested for next sprint: Fatigue→*Fatiga*, Deprived→*Exhausto*, Bulky→*Voluminoso*, slot→*espacio*. Warden divergence (*la Guardiana* vs Cairn's *guardián*) is deliberate per `translation-rules.md`. |
| 2026-04-17 | Save head switched from short *Salvación* to Cairn long form *Tirada de Salvación* (applied across Save, Critical Damage Save, WIL Save entries in proposals). General preference saved to memory: for BDP-inherited terms, adopt Cairn's exact phrasing including longer forms. |
| 2026-04-17 | Batch 5 (Divine Magic) approved and committed to `GLOSSARY.md`. Empower reclassified from Arcane Magic → Divine Magic (Spanish: *Potenciar*). Boost Morale reclassified from Divine Magic → Exploration and Travel (Spanish: *Levantar la Moral*) — it's a Wilderness Action, not a miracle. |
| 2026-04-17 | Maniobras approved for Gambits. Minor "maneuver" collision at `combat.md:180` ("Stunts & Maneuvers: Performing Gambits") flagged for translation-time rewording with synonyms (e.g. *Lances y proezas: realizar Maniobras*) — no glossary blocker. |
| 2026-04-17 | Flux Space proposal withdrawn. Do not translate or include in `GLOSSARY.md`; cut the reference paragraph from `dungeons.md` at translation time. |
| 2026-04-17 | Vantage Point → **Atalaya** approved (rejecting Mirador's touristic baggage; preferred over Otero/Promontorio/sitio con vistas). |
| 2026-04-17 | Batches 1–4 approved en bloc and committed to `GLOSSARY.md`. Phase A glossary sprint complete: 41 new entries committed across Core Mechanics, Character Stats, Combat Actions and Turns, Arcane Magic, Divine Magic; FD/DF row added mirroring MD/DM. Remaining TBD entries (Conditions, Damage Types, Wound Severity, Weapon Properties, Armor, Exploration & Travel core, Downtime, Hirelings, Rest & Healing, Inventory, Character Advancement, Monster Properties, Narrative Terms) remain for later sprints — most can be filled per-file during Phase B translation. |
| 2026-04-18 | **Work title translated**: *Block, Dodge, Parry* → *Bloqueo, Esquiva, Parada* (rejecting the keep-English option). Applies everywhere (front matter, H1, H2, prose); first mention in license/attribution context carries the English original parenthetically. New Glossary section "Title and Publication" added. |
| 2026-04-18 | **SRD convention set**: full phrase *Documento de Referencia del Sistema* on first mention per page with *(SRD)* parenthetical, then abbreviation *SRD* thereafter. Acronym kept untranslated (product-label, not mechanical abbreviation; community standard). |
| 2026-04-18 | **Classless → *sin clases*** and **Levelless → *sin niveles*** (Cairn ES aligned, parallel pair). Iframe subtitle rendered as *Una expansión de Cairn sin niveles ni clases*. Fills the TBD slot for Classless; Levelless added as new entry under Narrative and Fiction Terms. |
| 2026-04-18 | `index.md` translated (Phase B, 1/21). No gender assignment (landing page, no generic passages). Agent Teams sub-agents hit plan limits mid-pipeline; Lead absorbed the reviewer + reviser roles inline. Workspace: `/tmp/rpg-translation-workspace/`. |
| 2026-04-18 | `introduction.md` translated (Phase B, 2/21). Gender: masculine. Seven glossary entries added: *Tiempo, Equipo y Habilidad* (Time, Gear & Skill); *Tarea Compleja* (Complex Task); *Enfrentamiento Social* (Social Conflict — tentative, "social" qualifier may revisit); *Tierras Salvajes* (Wilderness section name); *PJ/Personaje Jugador* (PCs); *PNJ/Personaje No Jugador* (NPC); *juego de rol de mesa* (TTRPG, genre descriptor, not capitalised entry). Ability Save covered by existing Save entry. Source nav_order: 2 (discrepancy with File Register's 1; gender assignment unaffected). |
| 2026-04-18 | `basic-principles.md` translated (Phase B, 3/21). Gender: feminine. Eight glossary entries added: *Imparcialidad* (Neutrality); *La ficción ante todo* (Fiction First); *Metas comunes* (Shared Objectives); *Decisiones del personaje* (Player Choice — gender-stable genitive, avoids per-file inflection); *Crecimiento* (Growth — fills both design-principle and Character Advancement TBD slots); *Enfoque narrativo* (Narrative Focus); *Oficios* (Careers); *Habilidades* (Skills — locked by existing Time, Gear & Skill entry). Cairn alignment policy clarified: mechanics → Cairn ES; chapter names / design principles / BDP-specific content → independent choices. |
| 2026-04-18 | `rules.md` translated (Phase B, 4/21). Gender: masculine. 24 new glossary entries approved and committed: *Fatiga* (Fatigue); *Carente/Carencia* (Deprived/Deprivation — user rejected Exhausto as too broad/narrow; Cairn alignment overridden); *Heridas Leves/Graves/Permanentes* (wound severity tiers); *Dado del Destino* (Die of Fate); *Dado de Uso* (Usage Die); *Ungüento Sanador* (Healing Salve); *Tipos de descanso* (Types of rest); *Tirada de Salvación Enfrentada* (Contested Save); *Odre* (Waterskin); *Enfermedad* (Disease); *Elaboración Silvestre* (Wildcrafting); *Recuperar el aliento* (Catching Your Breath); *Potencia* (Potency); *Puntuación de Característica* (Ability Score); *Pérdida de Características* (Ability Score Loss); *Comidas Desesperadas/Silvestres/Sencillas/Elaboradas* (meal tiers); *Mermado/a* (Impaired); *Potenciado/a* (Enhanced). Reviewer: 0 critical, 8 major (all fixed), 10 minor. |
| 2026-04-18 | `combat.md` translated (Phase B, 5/21). Gender: feminine. 34 new glossary entries approved and committed: *Sorpresa* (Surprise); *Reacción* (Reaction); *Ronda/Rondas* (Round — Cairn ES aligned, avoids Turno collision); *Al lado/Cercano/Lejano/Distante* (range bands Close/Near/Far/Distant); *Zona* (Zone); *Intenciones* (Intentions); *Destacamento* (Detachment); *Moral* (Morale); *Equilibrado/a* (Balanced); *Rápido/a* (Fast); *Lento/a* (Slow); *Alcance* (Reach); *Estallido* (Blast — Ráfaga rejected as rapid-fire/gust); *Ataques Ordinarios* (Mundane attacks — Físicos rejected as too constraining); *Ataques Especiales* (Special attacks); *Armadura* (Armor); *Armadura Ligera/Media/Pesada* (Light/Medium/Heavy armor); *Escudos* (Shields); *Hostil/Receloso/Curioso/Amable/Servicial* (Reaction table results). Reviewer: 10 critical + 9 major (all fixed). Key systemic fix: feminine file-gender mis-applied to masculine nouns *personaje* and *objetivo* (M5/M7/M8 — swept across file). |
| 2026-04-19 | `index.md` re-run (output file was never saved in the 2026-04-18 session). Full pipeline: 0 critical, 0 major, 5 minor (all stylistic, none actioned). Output saved to `projects/bdp/output/index.md`. |
| 2026-04-19 | `introduction.md` re-translated (Phase B, 2/21 saved). Gender: masculine. 5 new glossary entries: *Combate* (Combat chapter); *Armas* (Weapon/Weapons chapter shorthand for `weapons-armor-gear.md`, full title TBD); *Mazmorras* (Dungeons chapter); *Creación de Personaje* (Character Creation chapter); *Directora de Juego/Maestra de Mazmorras* (parenthetical gloss of Warden, feminine forms). 0 critical, 1 major fixed (removed "de la comunidad" addition from feedback phrase), 1 minor fixed ("cualquier otra cosa" → "cualquier cosa"). |
| 2026-04-19 | `character-creation.md` translated (Phase B, 6/21 saved). Gender: masculine. 6 new glossary entries: *Brutal (X)* (weapon tag, completes the Sangrado/Brutal/Aturdimiento set — cognate, invariable, approved); *Trasfondos* (Backgrounds section heading — community-standard Spain-ES TTRPG term, pairs with *Oficios*); *Raciones* (Rations gear item — Cairn ES–aligned, cross-file: wilderness.md, rules.md); *Habilidades de Arma* (Weapon Skills section reference — consistent with *Skills → Habilidades* and *de Arma* genitive); *Arma Predilecta* (Preferred Weapon heading); *Equipo Inicial* (Starting Gear heading). Age & Experience table unified to tú throughout (source mixed 2nd/3rd person). Damage types capitalised as keyword labels in prose. 0 fabrication, 0 omissions, structure PASS. Output saved to `projects/bdp/output/character-creation.md`. |
| 2026-04-19 | `combat.md` re-translated (Phase B, 5/21 saved). Gender: feminine. 6 new glossary entries: *Iniciativa* (Initiative — community standard, cross-file); heading *Artimañas y proezas: realizar Maniobras* (Stunts & Maneuvers — *artimañas* over *lances*, user: lance too Renaissance); *Combate sin armas / Ataques sin armas* (Unarmed Combat/attacks); *Trifulca/Trifulcas* (Brawls — user preferred over *riña* for personality); *Sacrificio de equipo* (Sacrificing Gear — noun, no article). 4 critical fixed (2 voseo → tuteo in Example of Play; 2 *un PJ* masculine corrections), 13 major fixed (placeholder fills + register + gender agreement), 2 minor fixed (*PNJ racionales*, *Fenris carga*). 1 spot-check fix: *retrocedes* (Narvi singular). |
| 2026-04-19 | `rules.md` re-translated (Phase B, 4/21 saved). Gender: masculine. All mechanical glossary entries already in GLOSSARY.md from prior session. New fictional content resolved inline: *Guardia* (Watch — TBD resolved, added to glossary); 6 disease names (*Suspiro del Pantano, Plaga Rompehuesos, Temblores de Garrapata, Podredumbre Sombría, Fiebre de la Niebla Mental, Desesperación del Alma*); 9 recipe names; wound compound types (*Quemaduras/Envenenamiento/Congelación Leves*); herb names (*Capucha de Santo, Viña de Fuego, Hoja de Plata, Dedalera*); *Araña Nocturna* (Night Spider). 0 critical, 0 major, 2 minor fixed ("duran" → "dura" for RAE agreement; "escalar se le da mejor" → "escalar le resulta más fácil"). |
| 2026-04-20 | `character-improvement.md` translated (Phase B, 7/21 saved). Gender: feminine. 8 new glossary entries: *Avezado/Avezada* (Adept — fills both combat-experience tier and Character Advancement TBD); *Curtido/Curtida* (Seasoned — fills both uses; uses the reservation noted in Wizened entry); *Experto/Experta* (Expert — fills both uses; capitalised game-tier distinct from lowercase descriptive *experto* in prose); *Tirada de Salvación Crucial* (Crucial Save — compound pattern: TSEnfrentada, TSDCrítico); *Paso/Pasos* (Step/Steps — Tarea Compleja sub-unit; flag for complex-tasks.md); *entrenamiento de combate general* (bold lowercase umbrella); *entrenamiento de combate básico/avanzado* (italic lowercase tiers, básico/avanzado pair). 3 critical fixed (Guerrera Montada; *la/una/las PJ* → *el/un/los PJ* 6+ locations; *unos→unas* monedas), 7 major fixed. 0 fabrication, 0 omissions, structure PASS (7 H3, not 6 — structure manifest had a count error; translation correct). |
