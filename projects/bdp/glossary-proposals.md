# BDP Glossary Proposals — Phase A Sprint

Proposals for 5 high-density categories. Each entry follows the format in `~/.claude/skills/rpg-translation/references/glossary-integration.md` (Proposal Format section). User approves in 5 batches; approved entries then get committed to `GLOSSARY.md` verbatim.

Conventions:
- Castellano de España, tú form, no calques.
- Capitalised game terms stay capitalised in Spanish (e.g. *el Bloqueo*).
- Gender families stay coherent (Block/Blocking, Dodge/Dodging, etc.).
- Source quotes are cited as `(filename.md)` at the end of each context line.

---

## 1. Core Mechanics

### Proposed: Block

**Context:** "**Block**. Incoming **Fast (d6)** or **Balanced (d8)** attacks become **Impaired**. To block, the defender must wield a **balanced** or **slow** weapon or a **shield**." (combat.md)

| Candidate | Rationale |
|---|---|
| Bloqueo | Natural nominalisation (noun *el Bloqueo*, verb *bloquear*); preserves the noun/verb duality of Block; standard in martial/combat prose. |
| Bloqueado | Past participle; works as a state but loses the "action" connotation Block carries as a defensive reaction. |
| Parada | Collides semantically with Parry in Spanish fencing terminology. |

**Recommendation:** Bloqueo — cleanest noun form with matching verb, and preserves BDP's core branding (*Bloqueo, Esquiva, Parada*).
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised as proper noun: *el Bloqueo*. Verb: *bloquear*. Gerund-use ("by blocking") handled under the Blocking entry.

### Proposed: Dodge

**Context:** "**Dodge.** Any incoming **Slow (d10)** or **Balanced (d8)** attacks become **Impaired.** It is not possible to dodge in **heavy armor (3 Armor)** or while wielding a **slow weapon**." (combat.md)

| Candidate | Rationale |
|---|---|
| Esquiva | Standard Spanish fencing/martial noun; matching verb *esquivar*; feminine (useful for gender alternation); short and clean. |
| Evasión | Broader (includes escape); loses the specific "sidestep a blow" nuance. |
| Quite | Correct RAE fencing term but archaic/specialised; unfamiliar to most players. |

**Recommendation:** Esquiva — idiomatic and matches the noun register of Bloqueo/Parada.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised as proper noun: *la Esquiva*. Verb: *esquivar*.

### Proposed: Parry

**Context:** "**Parry**. The defender chooses one attacking opponent that they are able to attack in return and rolls weapon damage." (combat.md)

| Candidate | Rationale |
|---|---|
| Parada | RAE-approved fencing term; feminine; matches the "a parry" discrete-move sense; aligns with the title *Bloqueo, Esquiva, Parada*. |
| Desvío | Leans deflection rather than blade-on-blade counter; loses fencing register. |
| Quite | Correct fencing term but archaic; less recognisable. |

**Recommendation:** Parada — direct fencing equivalent, immediately recognisable, completes the BDP title set.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised as proper noun: *la Parada*. Verb: *parar*.

### Proposed: Save

**Context:** "A **Save** is a roll to avoid bad outcomes from risky choices and circumstances... PCs roll a d20 against an appropriate ability score." (rules.md)

| Candidate | Rationale |
|---|---|
| Tirada de Salvación | Cairn ES form (lowercase in Cairn; capitalised here per BDP proper-noun rule). Aligns with the existing Spanish OSR/Cairn ecosystem; readers crossing over from Cairn ES hit familiar phrasing. |
| Salvación | Shorter coinage; closer to BDP's bare "Save" headword. Rejected for divergence from Cairn convention. |
| Resistencia | Too narrow (suggests only FUE-type saves); confuses with damage resistance. |

**Recommendation:** Tirada de Salvación — adopts Cairn ES verbatim. User confirmed preference for Cairn long forms over shorter BDP coinages (2026-04-17).
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised as proper-noun game term: *la Tirada de Salvación*. Plural: *Tiradas de Salvación*. Compound forms: *Tirada de Salvación de FUE* / *de DES* / *de VOL*. Cairn ES lowercases (*tirada de salvación*); BDP capitalises per its proper-noun rule.
**Cairn 2e ES (es.cairnrpg.com):** *"Las **tiradas de salvación** sirven para evitar los malos resultados derivados de las situaciones de riesgo"* — exact alignment on structure; only casing differs (Cairn lower, BDP capitalised).

### Proposed: Critical Damage Save

**Context:** "A Critical Damage Save is just like a normal Save (roll equal or under the Ability with a d20), except that failing has serious effects." (rules.md)

| Candidate | Rationale |
|---|---|
| Tirada de Salvación de Daño Crítico | Builds on the approved Save form (*Tirada de Salvación de FUE/DES/VOL*); "de" marks genitive cleanly. |
| Tirada de Salvación por Daño Crítico | "Por" implies cause; valid but slightly weightier. |
| Tirada de Salvación Crítica | Ambiguous — reads as "critical save" rather than "critical *damage* save". |

**Recommendation:** Tirada de Salvación de Daño Crítico — parallel to the FUE/DES/VOL Save compounds; preserves the long Cairn form.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Tirada de Salvación de Daño Crítico*. Source uses "Crit. Dam. Save"; Spanish abbreviation: *TSDC* (or *TS de DC*; user's call). Note Cairn's lowercase *daño crítico*; BDP capitalises per its proper-noun rule.
**Cairn 2e ES (es.cairnrpg.com):** no compound *Salvación de Daño Crítico* exists; Cairn ES has *daño crítico* as a damage rule, not as a Save category. BDP-specific compound — built on Cairn's *tirada de salvación* head per the long-form preference.

### Proposed: WIL Save

**Context:** "Non-player characters must pass a **WIL Save** to keep fighting when the first of their group falls." (combat.md)

| Candidate | Rationale |
|---|---|
| Tirada de Salvación de VOL | Cairn ES form (capitalised per BDP). Uses the Hispanicised abbreviation (WIL → VOL). |
| Tirada de Salvación de Voluntad | Full-form expansion for first mention per page. |
| Salvación de VOL | Shorter coinage — rejected for divergence from Cairn convention. |

**Recommendation:** Tirada de Salvación de VOL — adopts Cairn ES head + BDP's Hispanicised tail. Expand to *Tirada de Salvación de Voluntad (VOL)* on first mention per page.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Analogous for FUE/DES: *Tirada de Salvación de FUE*, *Tirada de Salvación de DES*.
**Cairn 2e ES (es.cairnrpg.com):** *"tirada de salvación de VOL"* — exact alignment (BDP only differs in capitalisation).

### Proposed: Fight Back

**Context:** "**Fight Back.** The defender chooses one attacker and makes an attack, after they've taken the incoming damage. **Fighting back** incurs **1 Fatigue**." (combat.md)

| Candidate | Rationale |
|---|---|
| Contraataque | Noun form; parallel structure with Bloqueo/Esquiva/Parada; crisp single word. |
| Contraatacar | Verb infinitive; works inline but clashes as a section header. |
| Responder al ataque | Descriptive but too long for a game-term heading. |

**Recommendation:** Contraataque — noun aligns with the defensive-reaction heading set.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised: *el Contraataque*. Verb: *contraatacar*. Plural: *Contraataques*. "Fighting back incurs 1 Fatigue" → "El Contraataque / Contraatacar cuesta 1 de Fatiga".

### Proposed: Attack

**Context:** "The **attacker** rolls their **weapon damage die**." / "the party made a good **Attack**" (combat.md, social-conflict.md)

| Candidate | Rationale |
|---|---|
| Ataque | Direct one-to-one; matching verb *atacar*; standard term; capitalises cleanly as *Ataque*. |
| Acometida | Regional/archaic feel; evokes charge more than plain attack. |
| Golpe | Narrower (hit/blow); loses the turn-action meaning. |

**Recommendation:** Ataque — obvious choice, zero friction.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised when used as the game-term action or social-conflict move: *el Ataque*. Verb: *atacar*.

### Proposed: Defend

**Context:** "**Defend**. The character tries to defend themselves without taking any particular risks or trying any moves. This is resolved by simply taking the damage to HP — the default option." (combat.md; also social-conflict.md argument type)

| Candidate | Rationale |
|---|---|
| Defensa | Noun parallel to Ataque; matches the reaction-label set; feminine. |
| Defender | Infinitive; common in RPG prose but clashes with nominal siblings (Bloqueo, Esquiva, Parada). |
| Guardia | Shifts meaning to "stance"; loses verb semantics. |

**Recommendation:** Defensa — parallel with Ataque in both combat and social-conflict contexts.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Defensa*. Verb: *defender*. Used identically as a social-conflict argument type.

### Proposed: Charge

**Context:** "I want to **charge** at this floating fella with my axe." / "Fenris wants to **charge** at the spearman" (combat.md)

| Candidate | Rationale |
|---|---|
| Carga | Noun matches sibling nominal headings; cavalry/combat register is well-established. |
| Cargar | Verb infinitive; idiomatic but inconsistent with noun-style headings. |
| Embestida | Evokes uncontrolled ramming (animals); off-register for a tactical action. |

**Recommendation:** Carga — noun parallels Ataque/Defensa.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised when used as a named action: *la Carga*. Verb: *cargar contra X*.

### Proposed: Retreating

**Context:** "**Retreating** from an enemy that is **nearby** or further away, i.e., **not close**, can be done as a **quick turn**." (combat.md)

| Candidate | Rationale |
|---|---|
| Retirada | Standard tactical/military noun; feminine; captures orderly withdrawal. |
| Retirarse | Infinitive; natural inline but awkward as a header. |
| Huida | "Flight" — too panicked; loses the tactical connotation. |

**Recommendation:** Retirada — matches tactical register; also serves as the section heading "Retreat".
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Retirada*. Verb: *retirarse*. The action and the section heading share the same term.

### Proposed: Blocking

**Context:** "PCs can also gain Fatigue by **blocking** and **dodging**, by casting spells..." (rules.md)

| Candidate | Rationale |
|---|---|
| Bloquear | Infinitive used after "al" ("al bloquear" = "by blocking"); idiomatic Spanish for gerund-style English. |
| Bloqueando | Literal gerund; grammatical but less natural when prefixed by "by". |
| el bloqueo | Reuses the Block noun form; appropriate when phrased as "the act of X". |

**Recommendation:** Bloquear — translate "by blocking" as *al bloquear*; use *el Bloqueo* when phrased as a nominal act.
**Gender/Number:** infinitive used as noun (masc.).
**Usage Note (proposed):** Not a fresh glossary heading — points to Block. Translate "Fatigue by blocking and dodging" → *Fatiga al bloquear y esquivar*.

### Proposed: Dodging

**Context:** "**Dodging** incurs **1 Fatigue**, unless it is performed with a **fast** weapon..." (combat.md)

| Candidate | Rationale |
|---|---|
| Esquivar | Infinitive after "al"; mirror of Bloquear. |
| Esquivando | Gerund; acceptable but less natural. |
| la esquiva | Noun form from Dodge; fits "the act of dodging". |

**Recommendation:** Esquivar — symmetrical with Blocking = *Bloquear*.
**Gender/Number:** infinitive used as noun (masc.).
**Usage Note (proposed):** Points to Dodge. "Dodging incurs 1 Fatigue" → *Esquivar cuesta 1 de Fatiga* (or *La Esquiva cuesta 1 de Fatiga*).

### Proposed: Parrying

**Context:** "Gambits cannot be **blocked**, **dodged**, or **parried**." (combat.md)

| Candidate | Rationale |
|---|---|
| Parar | Infinitive; symmetrical with Bloquear / Esquivar. |
| Parando | Gerund; less idiomatic. |
| la parada | Noun form from Parry entry. |

**Recommendation:** Parar — completes the symmetric set (Bloquear/Esquivar/Parar).
**Gender/Number:** infinitive used as noun (masc.).
**Usage Note (proposed):** Points to Parry. Past participle for passive use: "no pueden ser bloqueadas, esquivadas ni paradas".

---

## 2. Character Stats

### Proposed: HP

**Context:** "Roll 1d6 to determine PC's starting **Hit Protection (HP)**, which reflects their ability to avoid damage in combat. HP does not indicate a character's health or fortitude." (character-creation.md) / "HP stands for your ability to protect yourself from hits; it could also be called 'guard'." (combat.md)

| Candidate | Rationale |
|---|---|
| PG (Protección de Golpes) | Captures the actual BDP meaning — guard/protection, not life; short 2-letter abbreviation parallel to the Hispanicised FUE/DES/VOL scheme; *Protección de Golpes* maps "Hit Protection" literally. |
| HP (mantener inglés) | Preserves the source abbreviation. Two tradeoffs: (1) inconsistent with the new Hispanicise-abbreviations policy (STR→FUE etc.), and (2) Spanish readers default-read HP as *health points*, which BDP explicitly rejects. |
| PV (Puntos de Vida) | **Rejected outright.** BDP explicitly states HP does *not* indicate health or fortitude. Using PV betrays the design intent. |

**Recommendation:** PG (Protección contra Golpes) — semantically correct, consistent with the Hispanicised FUE/DES/VOL policy, and aligned with Cairn ES (*"protección contra golpes (PG)"*). First mention per page: *Protección contra Golpes (PG)*.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Abbreviation fixed at 2 letters. First-mention expansion per page. Casing: BDP capitalises *Golpes* per its proper-noun rule; Cairn ES uses lowercase. **Revised from earlier proposal**: head was "Protección de Golpes" — switched to *contra* for Cairn alignment (the "de" form would diverge from existing Spanish OSR convention without gain).
**Cairn 2e ES (es.cairnrpg.com):** *"Tira 1d6 para determinar el valor inicial de la protección contra golpes (PG)"* — exact abbreviation match (PG); preposition is *contra*, not *de*; Cairn lowercases the noun.

### Proposed: Strength Training

**Context:** "**Strength Training** can be given by physically strong trainers, such as sailors, blacksmiths, and soldiers, but also by dwarves and giants." (character-improvement.md)

| Candidate | Rationale |
|---|---|
| Entrenamiento de Fuerza | Direct; matches the full Spanish form; capitalises cleanly as a downtime activity. |
| Entrenamiento de FUE | Uses abbreviation; source uses the full word here, so matching keeps parallelism. |
| Entrenamiento Físico | Broader; loses the FUE-specific mapping. |

**Recommendation:** Entrenamiento de Fuerza — enforced by locked Fuerza mapping; source uses full form.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised as downtime activity: *el Entrenamiento de Fuerza*.

### Proposed: Dexterity Training

**Context:** "**Dexterity Training** can be given by thieves, assassins, and hunters, but also by elves and the like." (character-improvement.md)

| Candidate | Rationale |
|---|---|
| Entrenamiento de Destreza | Parallel with *Entrenamiento de Fuerza*; uses the full Spanish form. |
| Entrenamiento de DES | Inconsistent with source's full-word usage. |
| Entrenamiento de Agilidad | *Destreza* is already locked as DEX's translation. |

**Recommendation:** Entrenamiento de Destreza — forced by the locked mapping.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised: *el Entrenamiento de Destreza*.

### Proposed: Willpower Training

**Context:** "**Willpower Training** can be given by magic-users, priests, or similar folk." (character-improvement.md)

| Candidate | Rationale |
|---|---|
| Entrenamiento de Voluntad | Parallel; uses the full Spanish form. |
| Entrenamiento de VOL | Inconsistent with source's full-word usage. |
| Entrenamiento Mental | Broader; loses VOL mapping. |

**Recommendation:** Entrenamiento de Voluntad — forced by the locked mapping.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised: *el Entrenamiento de Voluntad*.

---

## 3. Combat Actions and Turns

### Proposed: Move Action

**Context:** "It takes one **Move Action** in combat to close in." / "It takes **one** or **multiple Move Actions** in combat to get here." (combat.md)

| Candidate | Rationale |
|---|---|
| Acción de Movimiento | Direct translation; preserves the compound-noun structure; unambiguous. |
| Movimiento | Too bare; loses the "action" mechanical distinction. |
| Acción de Moverse | Awkward; "de + reflexive infinitive" is stylistically odd. |

**Recommendation:** Acción de Movimiento — crisp parallel to source; keeps the game-term feel.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Acción de Movimiento*. Plural: *Acciones de Movimiento*.

### Proposed: Quick turns

**Context:** "**Quick turns** consist of a **single action**, such as attacking a close opponent, firing a bow... Quick turns are resolved before full turns." (combat.md)

| Candidate | Rationale |
|---|---|
| turnos rápidos | Direct, natural pair with *turnos completos*; matches source's lowercase. |
| turnos breves | "Breve" emphasises duration rather than speed of action. |
| turnos ligeros | Odd connotation; unclear. |

**Recommendation:** turnos rápidos — pairs naturally with full turns.
**Gender/Number:** masc. plural (sing. *turno rápido*).
**Usage Note (proposed):** Lowercase in prose, matching source. When used as a header ("Quick Turns & Full Turns"), capitalise first letter only: *Turnos rápidos y turnos completos*.

### Proposed: Full turns

**Context:** "**Full turns** consist of **moving + a single action**, or **actions that take more time**." (combat.md)

| Candidate | Rationale |
|---|---|
| turnos completos | Direct pair with *turnos rápidos*; "completo" captures full scope. |
| turnos largos | Emphasises duration; semantically different. |
| turnos totales | "Total" implies aggregation more than scope. |

**Recommendation:** turnos completos — natural sibling to *turnos rápidos*.
**Gender/Number:** masc. plural (sing. *turno completo*).
**Usage Note (proposed):** Lowercase in prose.

### Proposed: Gambits

**Context:** "When making an attack, a character can choose to make a **gambit** instead. A gambit is a move such as stunning, shoving, disarming, tripping, and so forth." (combat.md)

| Candidate | Rationale |
|---|---|
| Maniobras | Tactical register; "stunning, shoving, disarming" read naturally as *maniobras*; clean plural. |
| Gambitos | Direct loan (valid Spanish from chess); registers as chess move, misleading in combat. |
| Estratagemas | Cunning/deceptive strategy — too clever-fox; loses the physical-move flavour. |

**Recommendation:** Maniobras — captures the physicality (disarm, trip, shove) without the chess baggage. **Approved 2026-04-17.**
**Gender/Number:** fem. plural (sing. *Maniobra*).
**Usage Note (proposed):** Capitalised as game-term: *las Maniobras*. Singular: *la Maniobra*. Verb phrase: *realizar una Maniobra*.
**"maneuver" collision check (BDP source):** Three hits — `tools-tables.md:75` ("perfect maneuverability" → *maniobrabilidad*, no collision); `expansions-modules-dungeons.md:16` ("maneuver & board ships" → verb *maniobrar*, no collision); `combat.md:180` heading **"Stunts & Maneuvers: Performing Gambits"** — minor collision, the English heading uses *Maneuvers* as a gloss for *Gambits*. Translation-time fix: render the gloss with synonyms, e.g. *Lances y proezas: realizar Maniobras*. Not a glossary blocker.

### Proposed: Flourish

**Context:** "**Flourish**. You charm, flirt, seduce, or taunt in an attempt to break your opponent's focus (and perhaps to lighten the mood, too)." / "**Flourish** beats **Defend**." (social-conflict.md)

| Candidate | Rationale |
|---|---|
| Floritura | Captures the ornamental/charm/verbal-flair aspect; feminine; idiomatic. |
| Alarde | "Display / show-off"; emphasises boasting over charm/seduction. |
| Desplante | "Effrontery"; brazen but loses charm. |

**Recommendation:** Floritura — best encompasses charm, flirtation, and ornamental verbal moves as described.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised as proper noun in social-conflict context: *la Floritura*. Plural: *Florituras*.

### Proposed: Vantage Point

**Context:** "A *Discovery* Wilderness Event can be... a **vantage point** revealing a point of interest." / table row: "| 4-6 | A **Vantage Point** |" (tools-tables.md)

| Candidate | Rationale |
|---|---|
| Otero | RAE: "cerro aislado que domina un llano". Single word, natural/rural register, no touristic baggage, capitalises cleanly. Strong OSR/exploration feel. |
| Promontorio | Dramatic high point (inland or coastal). Evocative, capitalises cleanly. Slightly heavier register. |
| sitio con vistas | User's suggestion. Natural, neutral, lowercase noun phrase. Accurate but informal/colloquial — harder to treat as a fixed proper-noun game term. |
| Mirador | **Rejected** — user flagged touristic/cozy baggage (*bar con vistas*, *mirador turístico*). |
| Atalaya | Historically a watchtower; narrower ("structure" rather than "place"). |
| Punto de observación | Descriptive; longer; neutral but less flavourful. |

**Recommendation:** **Atalaya** — ✅ **APPROVED 2026-04-17.** RAE covers both watchtower and "eminencia o altura desde donde se descubre mucho espacio de tierra o mar"; OSR/medieval register; single capitalisable word; no touristic baggage.
**Gender/Number:** fem. sing. (*la Atalaya*).
**Usage Note (proposed):** Capitalised as game-term: *la Atalaya*. Plural: *Atalayas*. Wilderness discovery type.

### Proposed: Bonus Damage

**Context:** "**Bonus Damage** is added to a damage roll but *cannot exceed* the weapon's regular maximum damage." / "dealing **[sum] Bonus Damage** for the next **[dice]** attacks." (magic.md)

| Candidate | Rationale |
|---|---|
| Daño Extra | Short, clear; "extra" is universal in Spanish RPG parlance; capitalises cleanly. |
| Daño Adicional | Slightly more formal; equally valid; a touch longer. |
| Daño Bonificador | Clunky as a pre-modifier; "bonificación" exists but reads bureaucratic. |

**Recommendation:** Daño Extra — minimises friction, matches OSR Spanish convention.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised as game-term: *el Daño Extra*. Used in miracle descriptions: *infligen [sum] Daño Extra*.

---

## 4. Arcane Magic

### Proposed: Arcane Magic

**Context:** "**Arcane Magic** hurts and hinders opponents" / "Casting **arcane magic** requires **Magic Dice (d6)**." (magic.md)

| Candidate | Rationale |
|---|---|
| Magia Arcana | Direct; idiomatic fantasy register; capitalises cleanly. |
| Magia Oculta | Evokes hidden/occult rather than arcane-scholarly; changes nuance. |
| Hechicería | "Sorcery" — too narrow; excludes the academic flavour. |

**Recommendation:** Magia Arcana — standard and unambiguous.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised as game-term category: *la Magia Arcana*.

### Proposed: Magic Dice (d6)

**Context:** "Casting arcane magic requires **Magic Dice (d6)**. Magic Dice can be gained through **Skills** (Gifted) or worn **Equipment**." (magic.md)

| Candidate | Rationale |
|---|---|
| Dados de Magia (d6) | Direct; parallels *Dados de Fe (d6)* for Faith Dice; (d6) preserved. |
| Dados Mágicos (d6) | "Mágicos" shifts emphasis to the die being magical rather than *for* magic. |
| Dados Arcanos (d6) | Would break the Magic/Faith parallelism by introducing Arcane/Divine asymmetry. |

**Recommendation:** Dados de Magia (d6) — mirrors the Faith Dice structure.
**Gender/Number:** masc. plural (sing. *Dado de Magia*).
**Usage Note (proposed):** Capitalised: *los Dados de Magia*. Preserve *(d6)*.

### Proposed: MD

**✅ DEFER LIFTED (2026-04-17 — Cairn ES review complete).** Cairn ES (es.cairnrpg.com, Europa variant) provides **no precedent**: Cairn 1e uses scroll-based magic (*"Los libros de hechizos contienen un solo hechizo"*), with no dice pool, no Magic Dice, no MD-equivalent abbreviation. Cairn ES also keeps the role of *guardián* spelled out in full and never uses "DM" for it — the DM/Director collision concern is therefore minimal in the BDP+Cairn corpus. Recommendation falls through to the in-house default.

**Context:** "He uses his 3 **MD** to cast a spell... The total rolled MD can never exceed 4." (magic.md)

| Candidate | Rationale |
|---|---|
| DM (Dados de Magia) | Fully consistent with the Hispanicise-abbreviations policy. **Risk:** collides with DM = Director/Dungeon Master in Spanish RPG convention; misleads OSR-literate readers. |
| DdM (Dados de Magia) | Unambiguous 3-letter Hispanicised form. **Cost:** unusual shape; no precedent; reads oddly inline. |
| *(whatever Cairn uses)* | Default: adopt the Cairn fan translation's convention for continuity across BDP-as-Cairn-derivative. |

**Recommendation:** **DM (Dados de Magia)** — Hispanicised abbreviation per the locked policy (no English abbreviations for BDP-specific terms). Cairn ES gives no precedent, so we adopt the in-house default. The DM/*Director* collision is mild within the BDP corpus (Cairn ES uses *guardián* spelled out, BDP uses *Guardiana*).
**Gender/Number:** masc. plural.
**Usage Note (proposed):** First mention per page: *Dados de Magia (DM)*. Faith Dice mirror: **DF (Dados de Fe)**.
**Cairn 2e ES (es.cairnrpg.com):** not present — Cairn uses scroll-based casting (*libros de hechizos*, single use), no dice pool, no Magic Dice abbreviation. BDP's Magic Dice are a Knave-derived overlay not inherited from Cairn.

### Proposed: Spell Power

**Context:** Table header in Sculpt Energy table — rows are Damage, Range, Speed, Targets, Element, Damage Type. "| **Spell Power** | **1 MD** | **+1 MD** | **+2 MD** | **+3 MD** |" (magic.md)

| Candidate | Rationale |
|---|---|
| Propiedad del Hechizo | Most accurate: the table lists *properties* (damage, range, element, etc.); precise and clean. |
| Poder del Hechizo | Direct translation; evocative but semantically off (not all rows are "power"). |
| Atributo del Hechizo | "Attribute" — close to property; valid alternative. |

**Recommendation:** Propiedad del Hechizo — matches the table's function. If the user prefers evocative flavour over precision, *Poder del Hechizo* is an acceptable secondary choice.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Table-header term only; capitalise when referenced as a game-term: *la Propiedad del Hechizo*.

### Proposed: Arcane Feedback

**Context:** "The sum of the dice that show duplicate values are dealt as **damage to HP, then to WIL,** in the form of **Arcane Feedback**." (magic.md)

| Candidate | Rationale |
|---|---|
| Resonancia Arcana | Evocative; captures the feedback-loop-of-energy concept; idiomatic. |
| Retroalimentación Arcana | Literal; bureaucratic/technical register. |
| Retorno Arcano | "Backlash"; bland. |

**Recommendation:** Resonancia Arcana — best evocative match; avoids translationese.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Resonancia Arcana*.

### ~~Proposed: Flux Space~~ — REMOVED (2026-04-17)

**Status:** ❌ **Withdrawn from glossary.** User decision: the Flux Space reference doesn't earn its place in the localised version. **Action at translation time:** cut the Flux Space paragraph/reference from `dungeons.md` rather than translate it. Not an entry in `GLOSSARY.md`.

*(Original proposal preserved in git history.)*

### Proposed: Practical Magic

**Context:** "**Practical Magic** covers all other magic effects: those affecting the environment and allies." (magic.md)

| Candidate | Rationale |
|---|---|
| Magia Práctica | Direct; matches source register; capitalises cleanly. |
| Magia Utilitaria | "Utilitarian" — technocratic register. |
| Magia Común | Implies low-power; wrong. |

**Recommendation:** Magia Práctica — direct, unambiguous.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Magia Práctica*.

### Proposed: Spellcaster

**Context:** "**Spellcaster**. This foe can cast magic, either Arcane or Divine. Make note of their available MD or FD..." (friends-foes-monsters.md — monster property)

| Candidate | Rationale |
|---|---|
| Hechicería | Fits the monster-property noun pattern ("Infectious", "Mindless"); sidesteps gender; describes the capability. |
| Hechicero/a | Agent noun; gendered, which clashes with the file-gender alternation rule when used as a fixed label. |
| Lanzador de hechizos | Literal; clunky as a property label. |

**Recommendation:** Hechicería — matches the monster-property label pattern and sidesteps gender. When narrative prose refers to a specific NPC caster, use *hechicero/hechicera* by file gender.
**Gender/Number:** fem. sing. (as an ability label).
**Usage Note (proposed):** Capitalised as monster property: *Hechicería*. Narrative references apply file-gender rule.

### Proposed: Wands

**Context:** "**Wands** can be held in one's hand to grant +1 MD." (magic.md)

| Candidate | Rationale |
|---|---|
| Varitas | Standard Spanish fantasy term; recognisable; contrasts cleanly with Bastones for Staves. |
| Varas | Collides with other staff-like items. |
| Varitas mágicas | Redundant in magical context. |

**Recommendation:** Varitas — standard, short, unambiguous.
**Gender/Number:** fem. plural (sing. *Varita*).
**Usage Note (proposed):** Capitalised as equipment type: *Varitas*.

### Proposed: Staves

**Context:** "**Staves** (bulky) grant +2 MD when wielded and can double as a weapon." (magic.md)

| Candidate | Rationale |
|---|---|
| Bastones | Neutral wizard/arcane register; clear contrast with Varitas. |
| Báculos | More ceremonial/religious register; fits divine casters but less wizardly. |
| Cayados | Shepherd's-crook register; rustic/druidic. |

**Recommendation:** Bastones — best neutral fit for arcane staves.
**Gender/Number:** masc. plural (sing. *Bastón*).
**Usage Note (proposed):** Capitalised as equipment: *Bastones*.

### Proposed: Counterspell

**Context:** "**Counterspell** is a form of *defense against magic*." / "Anyone with Magic Dice at their disposal can, at the moment an enemy spell is cast, attempt a **counterspell**." (magic.md)

| Candidate | Rationale |
|---|---|
| Contrahechizo | Compact compound; established in Spanish fantasy translations. |
| Contraconjuro | Valid but "conjuro" pulls toward summoning. |
| Anulación de Hechizos | Descriptive; too long for repeated use. |

**Recommendation:** Contrahechizo — compact and established.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised: *el Contrahechizo*. Plural: *Contrahechizos*.

### Proposed: Empower — ✅ APPROVED + RECLASSIFIED to Divine Magic (2026-04-17)

**User decision:** move from **Arcane Magic** to **Divine Magic** in `GLOSSARY.md` (it's a miracle per `magic.md`). Spanish: **Potenciar**.

**Context:** "**Empower**. The caster targets **[sum]** allies. For the next battle..., they deal **[dice] Bonus Damage**." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Potenciar | Crisp verb; fits the miracle-naming pattern; standard RPG verb for offensive boosts. |
| Fortalecer | "Strengthen" — emphasises resilience over offense. |
| Empoderar | Anglicism feel with modern political connotation. |

**Recommendation:** Potenciar — offensive-boost semantics match the effect.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Potenciar*. Reclassify from Arcane to Divine Magic.

### Proposed: Sculpt Energy

**Context:** "**Sculpt Energy** covers *damaging spells* in a wide variety of variations." / "Any magic user can cast a bolt of arcane energy. This energy can be sculpted to the spellcaster's will." (magic.md)

| Candidate | Rationale |
|---|---|
| Esculpir Energía | Direct; preserves the sculpting metaphor; evokes creative shaping. |
| Modelar Energía | "Mold energy" — softer; less tactile than sculpt. |
| Canalizar Energía | Shifts toward pure channeling; loses the shape/sculpt nuance. |

**Recommendation:** Esculpir Energía — closest to source, keeps the metaphor.
**Gender/Number:** verb phrase used as category name.
**Usage Note (proposed):** Capitalised: *Esculpir Energía*.

---

## 5. Divine Magic

### Proposed: Divine Magic

**Context:** "**Divine Magic** heals and enhances allies." / "Divine magic is a bit more rigid as opposed to the more free-form arcane magic." (magic.md)

| Candidate | Rationale |
|---|---|
| Magia Divina | Direct; idiomatic; parallel to *Magia Arcana*. |
| Magia Sagrada | Narrower; emphasises sanctity over divinity. |
| Magia de los Dioses | Wordy; awkward for repeated use. |

**Recommendation:** Magia Divina — clean parallel to *Magia Arcana*.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *la Magia Divina*.

### Proposed: Faith Dice (d6)

**Context:** "The caster decides how many **Faith Dice (d6)** they want to invest, with a maximum of 4." (magic.md)

| Candidate | Rationale |
|---|---|
| Dados de Fe (d6) | Parallel to *Dados de Magia (d6)*; direct; clean. |
| Dados Sagrados (d6) | Shifts emphasis to sanctity. |
| Dados Divinos (d6) | Doubles up with "Magia Divina"; faith ≠ divinity. |

**Recommendation:** Dados de Fe (d6) — mirrors *Dados de Magia (d6)*.
**Gender/Number:** masc. plural (sing. *Dado de Fe*).
**Usage Note (proposed):** Capitalised: *los Dados de Fe*. Preserve *(d6)*. Abbreviation defaults to **DF** under the Hispanicise policy. Mirror the Magic Dice decision: if MD stays English, use **FD**; if Magic Dice becomes DM, use **DF**. No OSR collision exists for DF/FD.

### Proposed: Divine Protection

**Context:** "**Divine Protection**. The caster selects **[dice]** targets, who now have **3 Armor** for the next **[dice]** attacks they suffer." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Protección Divina | Direct; idiomatic miracle name. |
| Égida Divina | "Aegis" — evocative but archaic. |
| Bendición Protectora | Redundant in miracle context. |

**Recommendation:** Protección Divina — obvious, clean.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *Protección Divina*.

### Proposed: Higher Power

**Context:** "To cast **Miracles**, one needs to make a vow to a **Higher Power**. This Higher Power can be a god, a concept (vengeance, chaos), or an abstract construct (nature)." (magic.md)

| Candidate | Rationale |
|---|---|
| Poder Superior | Direct; neutral; inclusive of deity-or-concept scope. |
| Potencia Superior | "Poder" reads more natural in faith contexts. |
| Divinidad | Narrower (only gods) — source explicitly includes non-deity powers. |

**Recommendation:** Poder Superior — most inclusive of the described scope.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised: *el Poder Superior*. Plural: *Poderes Superiores*.

### Proposed: Prayer Book

**Context:** "Miracles are kept in a **Prayer Book** (or a similar item), which takes up 1 inventory slot." (magic.md)

| Candidate | Rationale |
|---|---|
| Libro de Oraciones | Direct, natural; culturally flexible. |
| Libro de Rezos | Synonymous; slightly more colloquial. |
| Breviario | Specific Christian/Catholic term — culturally loaded. |

**Recommendation:** Libro de Oraciones — neutral, widely understood.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised as equipment: *el Libro de Oraciones*.

### Proposed: Miracles

**Context:** "To cast **Miracles**, one needs to make a vow to a Higher Power." / "**Miracles** are kept in a **Prayer Book**." (magic.md)

| Candidate | Rationale |
|---|---|
| Milagros | Direct one-to-one; universal; capitalises cleanly. |
| Prodigios | "Prodigies/marvels" — loses the explicit religious framing. |
| Dones divinos | "Divine gifts" — longer; shifts structure. |

**Recommendation:** Milagros — obvious, zero friction.
**Gender/Number:** masc. plural (sing. *Milagro*).
**Usage Note (proposed):** Capitalised: *los Milagros*.

### Proposed: Bless

**Context:** "**Bless**. The caster declares the allies they want to bless and rolls FD. The total value of **[sum]** becomes a **Pool** of points..." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Bendecir | Infinitive; standard miracle-name form; direct. |
| Bendición | Noun form; possible but parallelism with *Purificar*, *Reponer* (infinitives) favours the verb. |
| Consagrar | "Consecrate" — narrower; adds sanctification nuance not in source. |

**Recommendation:** Bendecir — infinitive parallels other miracle names.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Bendecir*.

### Proposed: Purify

**Context:** "**Purify**. The caster touches a waterskin or single meal (or something equivalent in size) and purifies it of any toxins, making it safe to consume." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Purificar | Direct infinitive; parallel with other miracle-verb names. |
| Purificación | Noun form; breaks the verb-parallelism. |
| Limpiar | Too mundane; loses the sacred-cleansing nuance. |

**Recommendation:** Purificar — infinitive consistency.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Purificar*.

### Proposed: Smite

**Context:** "**Smite**. The caster charges their weapon with divine purpose, dealing **[sum] Bonus Damage** for the next **[dice]** attacks." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Fulminar | Most evocative of divine retribution ("strike down, blast"); biblical register. |
| Castigar | Direct "punish"; plainer; serviceable. |
| Azotar | "Scourge" — physical whipping register. |

**Recommendation:** Fulminar — best evokes divine striking-down; matches the "charges weapon with divine purpose" flavour. If the user prefers plainer register, *Castigar* is the fallback.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Fulminar*.

### Proposed: Rebuke

**Context:** "**Rebuke**. The caster targets **[sum] Enemies of Faith**. Each must make a WIL Save against **[dice]** difficulty... On a failure, they will flee in fear." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Amonestar | "Admonish/rebuke formally" — religious/stern register fitting divine scolding. |
| Increpar | "Rebuke sharply"; more confrontational; less religious. |
| Reprender | Standard "reprimand"; slightly softer. |

**Recommendation:** Amonestar — best religious/stern register for a miracle that causes Enemies of Faith to flee.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Amonestar*.

### Proposed: Replenish

**Context:** "**Replenish**. The caster targets **[dice]** allies, who regain **[sum] HP** each..." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Reponer | Direct infinitive; standard in healing contexts. |
| Restaurar | "Restore"; heavier; also works. |
| Revitalizar | Emphasises vital-force; longer. |

**Recommendation:** Reponer — crisp, standard, matches miracle-verb convention.
**Gender/Number:** verb used as miracle name.
**Usage Note (proposed):** Capitalised: *Reponer*.

### Proposed: Surge of Resilience

**Context:** "**Surge of Resilience**. For **[dice]** x 10 minutes, a single target gains a divine surge of power for one selected, damaged Ability." (magic.md — miracle)

| Candidate | Rationale |
|---|---|
| Oleada de Resiliencia | Preserves the "surge" wave metaphor; matches source length. |
| Arrebato de Fortaleza | "Outburst of fortitude" — evocative but shifts register. |
| Impulso de Resistencia | Flatter; loses the surge imagery. |

**Recommendation:** Oleada de Resiliencia — preserves the metaphor.
**Gender/Number:** fem. sing.
**Usage Note (proposed):** Capitalised: *Oleada de Resiliencia*.

### Proposed: Boost Morale

**⚠ Flag to user:** *Boost Morale* is listed in GLOSSARY.md under **Divine Magic** but in the source it is a **Wilderness Action**, not a miracle: "Share a riveting tale, sing a song, or otherwise inspire. Everyone recovers 1 WIL..." (wilderness.md). Recommend moving to the **Exploration and Travel** section of the glossary.

**Context:** "**Boost Morale**. Share a riveting tale, sing a song, or otherwise inspire. Everyone recovers 1 WIL, or 2 WIL if the performer has any relevant skills or background." (wilderness.md)

| Candidate | Rationale |
|---|---|
| Levantar la Moral | Idiomatic Spanish; matches the tale/song/inspire flavour. |
| Subir la Moral | Colloquial variant; casual. |
| Reforzar la Moral | More formal/military. |

**Recommendation:** Levantar la Moral — most natural Spanish idiom.
**Gender/Number:** verb phrase.
**Usage Note (proposed):** Capitalised as Wilderness Action: *Levantar la Moral*. Reclassify glossary section.

### Proposed: Enemies of Faith

**Context:** "A Higher Power also has **Enemies of Faith**: those deemed abhorrent, heretical or 'evil', such as *the unjust and criminal, the greedy, demons, the undead, abominations, dragons, or those harming nature*." (magic.md)

| Candidate | Rationale |
|---|---|
| Enemigos de la Fe | Direct; natural religious register; masc. plural (default). |
| Enemigos Impíos | Shifts meaning to "impious"; narrower. |
| Herejes | "Heretics" — source includes demons, undead, dragons; too narrow. |

**Recommendation:** Enemigos de la Fe — direct, broad, clean.
**Gender/Number:** masc. plural (default; file-gender rule may apply: *Enemigas de la Fe* in feminine files when referents are feminine).
**Usage Note (proposed):** Capitalised: *Enemigos de la Fe*.

### Proposed: Worship

**Context:** "They also have a preferred form of **Worship**: specific rituals, acts, prayers, and frequency." (magic.md)

| Candidate | Rationale |
|---|---|
| Culto | Short, direct; captures the "rituals, acts, prayers, frequency" scope. |
| Adoración | Slightly narrower (emphasises reverence). |
| Veneración | High-register/formal; less idiomatic. |

**Recommendation:** Culto — broadest fit for the described practices.
**Gender/Number:** masc. sing.
**Usage Note (proposed):** Capitalised as game-term: *el Culto*.

---

## 6. Cairn 2e ES — Additional Findings (parking lot for future sprints)

Findings from the alignment pass against `https://es.cairnrpg.com/cairn-srd/cairn-srd-europa/` for terms that are TBD in `GLOSSARY.md` but **not yet proposed** in the five sprint sections above. Recorded here so the next sprint that covers these categories can adopt them with one-line rationale.

| BDP English | Cairn ES verbatim | Source quote | BDP recommendation |
|---|---|---|---|
| Fatigue | *fatiga* (lowercase in body; capitalised in headings) | "Lanzar un hechizo agrega **fatiga** al inventario del **PJ**." | Adopt **Fatiga** (capitalised per BDP proper-noun rule); plural *Fatigas*; gender fem. sing. Aligns with Cairn while keeping BDP casing. |
| Deprived | *exhausto* / *Estar exhausto* (adjective, lowercase) | "Si un PJ no satisface sus necesidades básicas (como comer o descansar), queda **exhausto**, lo que le impedirá recuperar su PG o sus puntos de características." | Adopt **Exhausto** (capitalised as condition; agrees with subject — *exhausta* in fem. files). Direct lineage from Cairn; rejects the literal *Privado*. |
| Bulky | *voluminoso/a* (adjective) | "Los objetos **voluminosos** ocupan dos espacios..." | Adopt **Voluminoso** (capitalised as item property; agrees with the noun it qualifies). |
| Inventory slot | *espacio* (de inventario) | "Los personajes tienen un total de 10 **espacios** de inventario..." | Adopt **espacio de inventario** (lowercase in prose, capitalised when used as a stand-alone game-term: *Espacio*). Plural *espacios*. |
| Healing (basic) | *descanso*; "Descansar unos instantes y beber agua restablece la PG perdida" | (same) | Confirms *descanso* / *descansar* for rest mechanics (relevant to BDP's "Types of rest" section). |
| Spellbook | *libro de hechizos* (single-use scroll in Cairn) | "Los **libros de hechizos** contienen un solo hechizo y ocupan un espacio de objeto en el inventario." | Reference only — BDP's magic system differs (dice pool, not single-use). No direct adoption needed. |

### Sanity check on locked terms

| BDP English | BDP locked | Cairn ES | Verdict |
|---|---|---|---|
| STR / DEX / WIL | FUE / DES / VOL | FUE / DES / VOL | ✅ exact alignment |
| Strength / Dexterity / Willpower | Fuerza / Destreza / Voluntad | Fuerza / Destreza / Voluntad | ✅ exact alignment |
| Warden | *la Guardiana* (fem.) | *guardián* (masc.) | ⚠ deliberate divergence — BDP's `translation-rules.md` fixes Warden as feminine across the SRD; Cairn uses masculine default. Keep BDP's choice; record divergence. |
