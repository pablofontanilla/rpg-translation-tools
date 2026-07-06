# Glossary Integration — RPG Translation

Covers: GLOSSARY.md entry format, the proposal protocol, and the File register.

---

## GLOSSARY.md Entry Format

Each entry is a Markdown table row under a section header grouping terms alphabetically or by category.

### Term Entry Format

Column headers name the actual language pair (examples below are from the EN→ES BDP project):

```markdown
| English Term | Spanish Term | Rejected Alternatives | Gender/Number | Usage Notes |
|---|---|---|---|---|
| Block | Bloqueo | Bloque (rejected: too generic, loses verb/noun duality) | masc. sing. | Capitalised as proper noun: *el Bloqueo* |
| Save | Salvación | Salvar (rejected: bare infinitive, wrong register); Tirada de Salvación (rejected: verbose) | fem. sing. | Capitalised: *la Salvación*; plural *las Salvaciones* |
```

Fields:
- **Source Term** — the source term exactly as it appears (capitalised if a proper-noun game term)
- **Target Term** — the approved translation; capitalised to match source convention if applicable
- **Rejected Alternatives** — 1-3 alternatives considered, each with a one-line rationale;
  separate multiple alternatives with semicolons (`;`) — `check_glossary.py` splits this
  cell on `;`, so comma-separated alternatives would silently parse as one entry
- **Gender/Number** — grammatical gender and default number (for agreement)
- **Usage Notes** — capitalisation convention, plural form if irregular, special contexts, dice notation passthrough, etc. May also carry the `no-leak-check` marker (see "Homographs and the Leak Check" below).

---

## Banned Terms Section (optional)

A project may add a `## Banned terms` section to GLOSSARY.md listing forms that must
never appear in the translation regardless of context — regionalisms, calques, register
violations. `check_glossary.py` treats any hit as a hard failure (rejected alternatives,
by contrast, only produce warnings). Matching is whole-word and case-insensitive; list
each inflected form you want banned as its own row.

```markdown
## Banned terms

| Banned form | Reason |
|---|---|
| chequear | Latin American regionalism — use *comprobar* |
```

After ANY glossary addition or ban, the retroactive consistency scan re-checks every
already-translated file:

```
python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md --scan projects/<slug>/source projects/<slug>/output
```

---

## Homographs and the Leak Check

`check_glossary.py` hard-fails any occurrence of an approved *source* term in the
translation prose (a "leak" — the term was left untranslated). When a source term is
also an ordinary word of the target language (a cross-language homograph — EN "Dice"
vs ES *dice*, "says"; EN "Once" vs ES *once*, "eleven"), every legitimate use of the
target-language word would fail. For such an entry, add the marker `no-leak-check`
anywhere in its Usage Notes cell:

```markdown
| Dice | Dados | — | masc. pl. | no-leak-check — *dice* is everyday Spanish ("says") |
```

The marker disables only the leak check for that entry; every other check (target
presence, capitalisation, rejected alternatives) still applies. An exemption is a
glossary decision like any other: it goes through the proposal → approval protocol and
is never added silently. When the checker reports a leak, read the context excerpts in
the `[FAIL]` line to adjudicate: genuine leak → fix the translation; homograph →
propose the exemption.

After a new term is added, the retroactive scan (command above) may report leak
failures in already-delivered files. Adjudicate their contexts the same way before
treating them as regressions — when hits are many, a cheap subagent can batch-triage
the excerpts and return one consolidated verdict per term for the user to approve.

---

## File Register Format

The File register tracks the active grammatical gender assignment per `.md` file, following the alternation scheme in `translation-rules.md`. Only needed if the project defines a gendered-language scheme — skip it otherwise.

Add a section to GLOSSARY.md:

```markdown
## File Register

| File | nav_order | Assigned Gender |
|---|---|---|
| index.md | — | — |
| introduction.md | 1 | masculine |
| basic-principles.md | 2 | feminine |
| rules.md | 3 | masculine |
| ... | ... | ... |
```

Rules:
- The alternation scheme itself (what alternates, in what order) and any fixed-gender terms are defined in the project's `translation-rules.md` (BDP example: alternation in `nav_order` sequence starting masculine; **Warden** always *la Guardiana* regardless of file gender)
- Files with no nav_order / no generic passages are assigned — (no gender needed)
- Once assigned, a file's gender does not change
- When translating a file, check this register first and apply its gender throughout

---

## Proposal Protocol

When a game term has no GLOSSARY.md entry (found during the skill's Phase 1 scan, or as a late discovery during translation), it gets a **proposal**, NOT a committed entry.

### Proposal Format

```markdown
### Proposed: [English Term]

**Context:** "...quote showing the term in context from the source..."

| Candidate | Rationale |
|---|---|
| [Option 1] | [Why it works, gender, register fit] |
| [Option 2] | [Why it works, tradeoffs] |
| [Option 3 — if relevant] | [Why it works, tradeoffs] |

**Recommendation:** Option N — [one-sentence reason]
**Gender/Number:** [grammatical gender and default number]
**Usage Note (proposed):** [capitalisation, plural, etc.]
```

Rules for proposals:
- Always provide 2–3 candidates. Do not propose a single option without alternatives.
- The recommendation must be one specific candidate, not "either works."
- Do not commit the entry to GLOSSARY.md until the user approves it.
- After approval, add it to GLOSSARY.md in the standard entry format above.
- Flag if the term appears in other files not yet translated — consistent use across the whole SRD is required.

Harvest-mode proposals (skill's Harvest Mode) use this same format with one addition —
a `**Files:**` line after **Context** listing every pending file the term appears in,
e.g. `**Files:** combat.md, equipment.md, magic.md`. One representative context quote
is enough; do not quote every file.

---

## Glossary Query Process (during translation)

Most terms are settled in the skill's Phase 1, before translation starts. While translating:

1. Search GLOSSARY.md for the source term (case-insensitive search, but honour capitalisation in output)
2. If found: use the approved target term exactly as written
3. If not found (a **late discovery** the Phase 1 scan missed): use `[MISSING: term]` as a placeholder in the translation AND add the term to the late-discoveries list — proposals for these are drafted and presented for user mini-approval during review (skill Phase 3), then filled in during revision
4. Never improvise a translation for an unlisted game term

Do not re-justify or re-discuss existing glossary entries unless flagging a proposed revision (see below).

---

## Proposing a Revision to an Existing Entry

If you believe an approved entry is wrong:

1. Do NOT silently deviate — use the approved entry in the translation
2. Flag explicitly: `[REVISION PROPOSAL: Block → ?]` in a separate note, not in the translation itself
3. Provide the same proposal format as above
4. Wait for user approval before changing the entry or the translation

---

## Session Glossary Summary (for Lead, Phase 4)

At the end of each translation session, output:

```markdown
## Session Glossary Summary — [filename] — [date]

### New Entries Approved This Session
| Source | Target | Gender |
|---|---|---|
| ... | ... | ... |

### Pending Proposals (awaiting approval)
| Source | Recommendation | Status |
|---|---|---|
| ... | ... | awaiting |

### Revision Proposals
| Source | Current Entry | Proposed Change | Status |
|---|---|---|---|

### File Register Updates
| File | nav_order | Assigned Gender |
|---|---|---|
| [this file] | [N] | [gender] |
```

If no new entries, approved proposals, or register updates occurred this session, state: "No glossary changes this session."
