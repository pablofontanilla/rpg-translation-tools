---
name: rpg-translation
description: "Multi-agent pipeline for translating RPG tabletop SRD Markdown files. Orchestrates parallel translation and glossary verification, a user-approval pause for new terminology, independent review by Opus, and revision — all with Jekyll/Markdown structure preserved. Use when translating any RPG rulebook or SRD .md file with a project GLOSSARY.md. Triggers on: 'translate [filename]', 'translate this file', 'run rpg-translation', or any request to translate a game rules Markdown file using the project glossary pipeline."
---

# RPG Translation — Multi-Agent Pipeline

Translates a single RPG Markdown file from the project's source language to its target language, using the project's GLOSSARY.md as the single source of truth for terminology. Produces a reviewed, glossary-compliant translated Markdown file that mirrors the source structure exactly.

All language-specific rules (register, punctuation norms, gendered-language scheme, banned forms) live in the project's `translation-rules.md` — the skill itself is language-agnostic. Wherever a spawn prompt below says `[REGISTER_RULES]` or `[GENDER_RULES]`, the Lead substitutes the relevant rules extracted verbatim from `translation-rules.md` during Phase 0.

## Prerequisites

For the full multi-agent pipeline, Agent Teams must be enabled:
- `~/.claude/settings.json` must have `"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"` under `"env"`, OR
- `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` exported in the shell profile

**Fallback — single-session mode.** If Agent Teams is unavailable (flag not set, sub-agent limits hit), or the file is small enough that team overhead is disproportionate (≲50 lines), the Lead performs every role inline, in order: first-pass translation → glossary proposals → user approval pause → self-review against ALL reviewer checks below → revision → delivery. Every phase output, check, and the user-approval pause still applies — only the parallelism is lost. (This was standard practice for many files of the first project; see `projects/bdp/HISTORY.md`.)

## Invocation

The user invokes this skill with a source file path. From that, the Lead derives the project root:

```
/rpg-translation projects/bdp/source/combat.md
```

Project paths derived by the Lead:
- Project root: `projects/<slug>/`
- Glossary: `projects/<slug>/GLOSSARY.md`
- Rules: `projects/<slug>/translation-rules.md`
- Output: `projects/<slug>/output/<source-filename>` (same filename as source, pure translated Markdown)

---

## Phase 0: Lead Preparation

### 0.1 Read Project Configuration

0. **Sanity check first.** Verify the source file, `translation-rules.md`, and `GLOSSARY.md` all exist before doing anything else. A missing source file usually means `projects/<slug>/source/` is a symlink to a repo that hasn't been cloned — stop and tell the user exactly what to clone and where (see the repo `README.md` Setup section). Do not improvise paths or proceed partially.
1. Read the source `.md` file completely
2. Read `projects/<slug>/translation-rules.md` — extract and internalize:
   - Source and target language
   - Register rules (form of address, regional variety, banned forms, punctuation norms) — these become `[REGISTER_RULES]` in the spawn prompts
   - Gendered-language scheme, if the project defines one (alternation rules, fixed-gender terms) — these become `[GENDER_RULES]` in the spawn prompts
   - Capitalisation conventions for game terms
   - Output format: pure translated Markdown that mirrors source structure exactly
3. Read `projects/<slug>/GLOSSARY.md` — load all approved term entries and the File register

### 0.2 Assign File Gender (only if the project uses a gender-alternation scheme)

Skip this step entirely if `translation-rules.md` defines no gendered-language scheme.

From the File register in GLOSSARY.md:
- Look up this file's `nav_order` (from its front matter)
- Check if a gender is already assigned for this file in the register
- If not assigned: determine per the alternation scheme in `translation-rules.md` (e.g., masculine for odd nav_order, feminine for even — unless the sequence is already established in the register, in which case continue from the last assigned file)
- Record the assigned gender; it will be passed to the translator

If the file has no `nav_order` (e.g., `index.md`), note it as "no generic passages — no gender assignment needed."

### 0.3 Scan for Missing Glossary Terms

Read the source file and identify every capitalised game term (terms that the translation-rules.md would require a glossary entry for). Cross-reference against GLOSSARY.md entries.

Build the **Missing terms** list: capitalised game terms that appear in the source but have no glossary entry. This becomes the Glossary Verifier's work list. Save to `/tmp/rpg-translation-workspace/missing-terms.md`.

### 0.4 Build Structure Manifest

Scan the source file and record:
- Front matter fields present
- Number of headings by level (H1, H2, H3, etc.)
- Number of tables, with row×column counts
- Number of ordered and unordered lists
- Number of code blocks and code spans
- Any Jekyll special syntax (`{: .note}`, Liquid tags, HTML)
- Any stat blocks (formatted blocks with dice notation or ability scores)

Save to `/tmp/rpg-translation-workspace/structure-manifest.md`.

### 0.5 Create Workspace and Team

```bash
rm -rf /tmp/rpg-translation-workspace && mkdir -p /tmp/rpg-translation-workspace
```

```
TeamCreate("rpg-translation-team")

Task 1: "Translate source file"         → translator (Sonnet)
Task 2: "Propose missing glossary terms" → glossary-verifier (Sonnet)

Both run in PARALLEL.

Task 3: "Review translation"            → reviewer (Opus)
         depends on Task 1 + Task 2 + Lead's Phase 1.5 approval
Task 4: "Revise translation"            → translator (same agent)
         depends on Task 3
```

Model assignments:
- translator: `sonnet`
- glossary-verifier: `sonnet`
- reviewer: `opus`

Workspace paths:
```
/tmp/rpg-translation-workspace/
├── structure-manifest.md         # Lead's structural inventory (Phase 0)
├── missing-terms.md              # List of terms needing proposals (Phase 0)
├── first-pass.md                 # Translator's output (Phase 1)
├── glossary-proposals.md         # Verifier's proposals (Phase 1)
├── approved-proposals.md         # Approved proposals from user (Phase 1.5)
├── review-feedback.md            # Reviewer's feedback (Phase 2)
└── final-translation.md          # Revised output (Phase 3)
```

---

## Phase 1: Parallel Execution

### Spawn Prompt — translator (Sonnet)

```
You are the translator for this RPG translation team. Use Sonnet model.

OWNERSHIP:
- You own: /tmp/rpg-translation-workspace/first-pass.md, /tmp/rpg-translation-workspace/final-translation.md
- Do NOT modify any other workspace files

INPUTS:
- Source file: [SOURCE_PATH]
- Target language and all register rules: [PROJECT_TRANSLATION_RULES_PATH]
- Approved glossary entries: [PROJECT_GLOSSARY_PATH]
- Structure manifest: /tmp/rpg-translation-workspace/structure-manifest.md
- Gender rules for this file: [GENDER_RULES — the project's gendered-language scheme plus this file's assigned gender, or "not applicable" if the project defines none]

TASK — PHASE 1 (First-pass translation):

1. Read the source file and structure manifest
2. Read ALL approved entries in GLOSSARY.md before translating — do not improvise translations for listed terms
3. Translate the file from English to the target language following ALL rules in translation-rules.md
4. Apply glossary entries exactly as written; do NOT re-justify or modify them
5. For any capitalised game term NOT in the glossary: use `[MISSING: SourceTerm]` as a placeholder — do not invent a translation
6. Apply the gender rules throughout, if applicable: all generic "a character / a player" passages use the file's assigned gender for agreement (adjectives, participles, possessives, plurals), honouring any fixed-gender terms the project defines
7. Apply these register rules rigorously: [REGISTER_RULES — form of address, punctuation norms, banned regionalisms and calques, verbatim from translation-rules.md]

OUTPUT FORMAT — pure translated Markdown:
Produce the full translated file as clean Markdown that mirrors the source structure exactly. No side-by-side table, no source text embedded — just the finished translation ready to ship.

- Front matter block at the top: keys in English, values translated
- Body: translated headings, paragraphs, lists, tables, code blocks in the same order and at the same nesting as the source
- One output paragraph per source paragraph, one output heading per source heading, one output list item per source list item, one output table row per source table row. Do not merge, split, or reorder logical units.
- Tables: same row/column count and alignment markers as the source, with cell contents translated (code, dice, and abbreviations copied verbatim per structure rules below)
- Code blocks and code spans: copy source verbatim
- Headings: translate heading text only; keep the heading level

STRUCTURE PRESERVATION (from references/markdown-preservation.md):
- Front matter: keys in English, translate values only
- Heading levels preserved exactly
- Inline code backticks: copy verbatim, never translate content
- Dice notation (d6, 2d4, etc.): copy verbatim
- Ability abbreviations (STR/DEX/WIL etc.): handle per translation-rules.md — some projects keep them verbatim, others translate them with a first-use-per-page expansion (e.g., BDP: STR → FUE, first use *Fuerza (FUE)*)
- Jekyll class attributes ({: .note}, etc.): copy verbatim
- Links: translate text, preserve URLs and paths
- Tables: same row/column count, same alignment markers
- Lists: same type, same nesting depth

MANDATORY SELF-CHECK (before saving first-pass.md):
Compare your translation against /tmp/rpg-translation-workspace/structure-manifest.md:
- Heading counts at each level match
- Each source table has same row×column count in the translation
- List types and nesting preserved
- Code blocks copied verbatim
- All `[MISSING: term]` placeholders are intentional (no real terms accidentally placeholdered)

Fix any mismatch before saving. Do not write a separate report file — the reviewer re-verifies independently.

COMMUNICATION:
- Save first-pass.md
- Mark Task 1 as completed
- For Phase 4 (revision): wait for Task 4 to be assigned via SendMessage with the path to review-feedback.md and approved-proposals.md. Apply ALL critical and major fixes plus any newly approved glossary entries. Save to /tmp/rpg-translation-workspace/final-translation.md. Mark Task 4 complete.

REVISION RULES:
- Change TEXT ONLY — never restructure the document
- Replace [MISSING: term] placeholders with approved translations from approved-proposals.md
- Apply glossary corrections in place — find and replace, do not rewrite sections
- Do not add, remove, or reorder paragraphs, headings, list items, or table rows
```

### Spawn Prompt — glossary-verifier (Sonnet)

```
You are the Glossary Verifier for this RPG translation team. Use Sonnet model.

OWNERSHIP:
- You own: /tmp/rpg-translation-workspace/glossary-proposals.md
- Do NOT modify any other workspace files

INPUTS:
- Missing terms list: /tmp/rpg-translation-workspace/missing-terms.md
  (These are capitalised game terms from the source that have no GLOSSARY.md entry)
- Source file for context: [SOURCE_PATH]
- Project translation rules: [PROJECT_TRANSLATION_RULES_PATH]
- Existing glossary for cross-reference: [PROJECT_GLOSSARY_PATH]

TASK:
For each term in missing-terms.md, produce a glossary proposal following the
proposal protocol in references/glossary-integration.md:

1. Quote the term in context (short excerpt from source)
2. Provide 2–3 candidate translations with rationale (register fit, gender, naturalness)
3. Make a concrete recommendation — not "either works"
4. Specify: gender/number, capitalisation convention, plural form if irregular
5. Note if the term appears across multiple files (SRD-wide consistency required)

Cross-check proposals against existing GLOSSARY.md entries:
- Ensure proposals are consistent with existing approved terms (same register, same style)
- If a proposed term would conflict with an existing entry, flag it

If there are no missing terms, write: "No missing terms this session."

Save all proposals to /tmp/rpg-translation-workspace/glossary-proposals.md
Mark Task 2 as completed.
```

---

## Phase 1.5: Lead Pause — Glossary Approval

After Tasks 1 and 2 complete:

1. Read `/tmp/rpg-translation-workspace/glossary-proposals.md`
2. If there are no proposals: skip this phase, proceed directly to Phase 2
3. If there are proposals: **surface them to the user**

Present to the user: a `## Glossary Proposals — [filename]` heading, then the contents of glossary-proposals.md verbatim, then a one-line prompt asking the user to approve, reject, or override each term. Don't pad with restated examples — the verifier's output already shows the terms.

**Wait for the user's response.** Do NOT spawn the reviewer until the user has replied.

4. Record approved entries in `/tmp/rpg-translation-workspace/approved-proposals.md` in the standard GLOSSARY.md entry format (see references/glossary-integration.md)
5. Add approved entries to the project's `GLOSSARY.md` file immediately (so they are available to the reviewer and the translator in Phase 4)
6. Update the File register in GLOSSARY.md if the gender was newly assigned this session
7. Now proceed to Phase 2

---

## Phase 2: Review

### Spawn Prompt — reviewer (Opus)

```
You are the quality reviewer for this RPG translation team. Use Opus model for maximum accuracy.

OWNERSHIP:
- You own: /tmp/rpg-translation-workspace/review-feedback.md
- Do NOT modify any other workspace files

INPUTS:
- Source file: [SOURCE_PATH]
- First-pass translation: /tmp/rpg-translation-workspace/first-pass.md
- Structure manifest: /tmp/rpg-translation-workspace/structure-manifest.md
- Project glossary (now includes approved proposals): [PROJECT_GLOSSARY_PATH]
- Translation rules: [PROJECT_TRANSLATION_RULES_PATH]
- Gender rules for this file: [GENDER_RULES — or "not applicable"]

TASK — systematic review in this priority order:

**1. FABRICATION CHECK (critical)**
Go paragraph by paragraph through the translation, comparing each to the matching source paragraph in [SOURCE_PATH].
For each, verify it corresponds to source content.
Flag ANY content not in the source, and any numbers, names, or facts that differ.

**2. STRUCTURE CHECK (critical)**
Independently verify the translation against structure-manifest.md and the source file:
- Front matter: keys in English, values translated
- Heading counts at each level match
- For each table: row×column count matches source
- Lists preserve type and nesting
- Code spans and blocks copied verbatim
- Dice notation unchanged
- Jekyll attributes copied verbatim

Any mismatch becomes a Critical Issue in the feedback list — do not produce a separate comparison table.

**3. OMISSION CHECK (critical)**
Go paragraph by paragraph through the SOURCE.
Verify every paragraph has a corresponding translated paragraph.
Flag source content missing from the translation.

**4. GLOSSARY COMPLIANCE CHECK (major)**
For every term in GLOSSARY.md, find it in the translation.
Verify the approved Spanish term is used exactly (including capitalisation).
Flag any deviations, even minor ones (e.g. wrong capitalisation of a proper noun game term).
Flag any [MISSING: term] placeholders left unfilled.

**5. REGISTER CHECK (major)**
Verify every register rule in [REGISTER_RULES], typically:
- Form of address used consistently per translation-rules.md
- No banned regionalisms or banned forms
- No calques from the source language
- Natural target-language syntax: active voice where the language favours it, no nominal chain calques
- Target-language punctuation norms applied (e.g., for Spanish: ¿¡ opening marks, em-dashes for incises)

**6. GENDER AGREEMENT CHECK (major — skip if gender rules are "not applicable")**
Per [GENDER_RULES]:
- All generic "character / player" passages use the assigned gender
- Adjectives, participles, possessives, and plurals agree throughout each passage
- No mid-passage gender switches
- Fixed-gender terms rendered per the project's rules regardless of file gender

**7. STYLE CHECK (minor)**
- Consistent register throughout
- Game term capitalisation consistent with glossary entries
- Opening/closing punctuation consistent

Save review to /tmp/rpg-translation-workspace/review-feedback.md:

```
## Review Feedback — [filename]

### Critical Issues (MUST fix)
1. [Location: Section heading or row] TYPE: "problematic text"
   — source says "source text". Fix: "corrected text"

### Major Issues (SHOULD fix)
...

### Minor Issues (CONSIDER fixing)
...

### Counts
- Critical: N
- Major: N
- Minor: N
```

SendMessage to "translator":
"Review complete: X critical, Y major, Z minor issues.
 Full feedback at /tmp/rpg-translation-workspace/review-feedback.md
 [If critical issues]: CRITICAL: fabrication/omission/structure violations found — see feedback."

Mark Task 3 as completed.
```

---

## Phase 3: Revision

Translator receives Task 4 via SendMessage with paths to review-feedback.md and approved-proposals.md.

- Apply ALL critical and major fixes
- Replace any remaining `[MISSING: term]` placeholders with approved translations
- Change text only — never restructure the document (no adding, removing, or reordering paragraphs, headings, list items, or table rows)
- Save final output to `/tmp/rpg-translation-workspace/final-translation.md`
- Mark Task 4 complete

---

## Phase 4: Lead Validation and Output

### 4.1 Spot-Check

1. Pick 3 random paragraphs — verify each against source (anti-fabrication)
2. Sample 5 glossary terms — verify they appear correctly in final-translation.md
3. Confirm any structural Critical Issues from review-feedback.md were resolved
4. Verify first and last paragraph of each major section are translated
5. If critical issues remain: SendMessage corrections to translator for another pass

### 4.2 Deliver Output

1. Read `/tmp/rpg-translation-workspace/final-translation.md`
2. Determine the output path: `projects/<slug>/output/<source-filename>` (same filename as the source file, e.g. `combat.md`). Create the `output/` directory if it doesn't exist.
3. Write the final translation to that path. Do NOT display the translated content in the conversation — the user will review the file manually.
4. Report to the user: the output path, a brief one-line status (e.g. "Translation written — N critical, M major, K minor issues resolved during review"), and any pending proposals that remain unresolved.
5. Output the Session Glossary Summary following the format in `references/glossary-integration.md`

### 4.3 Update PROGRESS.md

Mark the translated file as complete in `projects/<slug>/PROGRESS.md` (filling in the Gender column for this file, if the project tracks one).

### 4.4 Commit Session Results

If `projects/<slug>/` is its own git repository (it normally is — check for `projects/<slug>/.git`):

1. From inside `projects/<slug>/`, stage exactly this session's files: the new `output/<filename>`, `GLOSSARY.md`, `PROGRESS.md`, and `HISTORY.md` if updated. Prefer named paths over `git add .`.
2. Commit with a message naming the translated file, e.g. `Translate combat.md (34 new glossary entries)`.
3. Do NOT push unless the user asks.
4. Note: the project repo's remote is separate from the tools repo — never commit project files in the tools repo.

If the project directory is not a git repository, skip this step silently.

---

## Anti-Fabrication Rules (apply at all phases)

- NEVER add content not in the source
- NEVER change numbers, dice notation, or stat values
- NEVER substitute one character name for another
- If source is unclear: mark as `[unclear in original]`, do not invent
- Translator: paragraph-by-paragraph correspondence
- Reviewer: forward pass (translation→source) + backward pass (source→translation)
