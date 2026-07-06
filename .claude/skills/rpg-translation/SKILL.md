---
name: rpg-translation
description: "Glossary-driven pipeline for translating RPG tabletop SRD Markdown files. Terminology is proposed and user-approved BEFORE translating; structure is verified deterministically by script; semantic review runs in-session by default (or via a fresh-context subagent with review=subagent) and revision always happens in-session — all with Jekyll/Markdown structure preserved exactly. Use when translating any RPG rulebook or SRD .md file with a project GLOSSARY.md. Triggers on: 'translate [filename]', 'translate this file', 'run rpg-translation', 'harvest terminology', 'run a glossary harvest', 'translate the next pending file', '/rpg-translation next', 'batch translate', 'fresh-context review', 'review=subagent', or any request to translate a game rules Markdown file using the project glossary pipeline."
---

# RPG Translation — Glossary-First Pipeline

Translates a single RPG Markdown file from the project's source language to its target
language, using the project's GLOSSARY.md as the single source of truth for terminology.
Produces a reviewed, glossary-compliant translated Markdown file that mirrors the source
structure exactly.

The pipeline runs **in this session** — you (the Lead) perform every phase yourself. Subagents
have two optional uses: parallel chunk translation for long files (see Phase 2), and — only
when the invocation sets `review=subagent` — a single fresh-context reviewer for Phase 3 (see
below). By default, review stays in-session: the session's accumulated context optimises for
glossary consistency. A fresh-context subagent trades that away to optimise for catching
fabrication and omission, since a model is systematically worse at catching its own errors
inside the context that produced them. Revision (Phase 4) always runs in-session, regardless
of review mode.

All language-specific rules (register, punctuation norms, gendered-language scheme, banned
forms, term-detection criteria) live in the project's `translation-rules.md` — the skill
itself is language-agnostic.

Structure correctness is not a judgement call: it is verified by
`scripts/check_structure.py` (this skill's directory), which compares source and translation
against every invariant in `references/markdown-preservation.md`. Glossary compliance is
likewise gated by `scripts/check_glossary.py`, which verifies approved terms, banned forms,
and `[MISSING:]` placeholders against the project's GLOSSARY.md. Run each checker whenever
this document says so; a translation is never delivered while either fails.

## Invocation

The user invokes this skill with a source file path:

```
/rpg-translation projects/bdp/source/combat.md
```

An unattended run (headless, cron, or loop driver — no user available to answer
questions) is marked by appending `unattended`:

```
/rpg-translation projects/bdp/source/combat.md unattended
```

Unattended runs never stop to ask anything: missing terms are carried as
`[MISSING: term]` placeholders and, if any survive to delivery, the file ends in
**blocked delivery** (Phase 5) instead of shipping. Run Harvest Mode first so the
glossary is already complete.

By default, Phase 3 review runs in-session. Append `review=subagent` — position-independent,
parsed the same way as `unattended` — to dispatch a single fresh-context subagent for the
Phase 3 pass instead (see Phase 3: Subagent review). `review=in-session` is also accepted and
is equivalent to the default. The keyword works in unattended runs too — a subagent review
needs no user:

```
/rpg-translation projects/bdp/source/combat.md review=subagent
/rpg-translation projects/bdp/source/combat.md unattended review=subagent
```

Batch drivers don't name a file at all — Next Mode (below) picks it from `PROGRESS.md`.

Paths the Lead derives from it:

- Project root: the directory containing `translation-rules.md` — normally `projects/<slug>/`
  (the test fixture at `tests/fixture/` also qualifies)
- Glossary: `projects/<slug>/GLOSSARY.md`
- Rules: `projects/<slug>/translation-rules.md`
- Output: `projects/<slug>/output/<source-filename>` (same filename as source)
- Workspace: `projects/<slug>/.translation-work/<source-stem>/` (e.g. `.translation-work/combat/`)
  holding `proposals.md`, `first-pass.md`, `review-feedback.md`, `revised.md`. The workspace
  lives inside the project so intermediate work survives the session and is namespaced per
  file; it is gitignored in the project repo. Never use a global temp directory and never
  delete an existing workspace wholesale — overwrite individual files as you produce them.

## Harvest Mode (terminology for many files in one session)

Harvest mode splits terminology from translation: ALL pending files are scanned and every
missing term is approved in a single interactive session, so subsequent per-file runs —
interactive or unattended — find a complete glossary and never stop. Invocation:

```
/rpg-translation harvest projects/<slug>
```

Scope defaults to every file in `PROGRESS.md` not marked complete (including `blocked`
files — a harvest is how they get unblocked). The user may instead name explicit files:
`/rpg-translation harvest projects/<slug> intro.md combat.md`.

1. **Setup:** run Phase 0 steps 1, 3 and 4 (there is no single source file — instead
   verify every in-scope source resolves; a missing file stops the run exactly as in
   Phase 0 step 1). Build the pending list from `PROGRESS.md`. Also collect any queued
   proposals left in `.translation-work/*/proposals.md` by earlier blocked runs.
2. **Scan every pending file** with the Phase 1 detection criteria from
   `translation-rules.md`. Deduplicate across files; for each missing term record every
   file it appears in and one representative context quote.
   *Optional parallel acceleration:* subagents may each scan a disjoint subset of files
   (same mechanism as Phase 2 chunking); each returns candidate terms with quotes and
   file lists, and the Lead deduplicates, cross-references GLOSSARY.md, and drafts every
   proposal itself.
3. **Draft one consolidated proposals document** at
   `projects/<slug>/.translation-work/_harvest/proposals.md`, using the proposal protocol
   from `references/glossary-integration.md` plus a `**Files:**` line per term. Group
   related terms by category.
4. **Present and STOP** — this is the single approval session for the whole batch.
   Present in batches of ~20 proposals so each can actually be read; wait for decisions
   on each batch before presenting the next.
5. **Record:** add approved entries (and any approved `no-leak-check` exemptions) to
   `GLOSSARY.md`; if the project uses a gender-alternation scheme, assign File-register
   genders for every pending file now;
   append a `HISTORY.md` entry (`Harvest: N terms approved across M files`); update any
   `blocked` rows in `PROGRESS.md` back to pending; commit in the project repo
   (`Harvest N glossary terms`). Then run the retroactive consistency scan
   (`check_glossary.py --scan`, see `references/glossary-integration.md`) over any
   already-delivered files and report drift it finds.
6. After a harvest, per-file translation runs are expected to be stop-free end to end;
   genuinely new late discoveries still use `[MISSING: term]` and queue for the next
   harvest.

## Next Mode (batch driver — one file per invocation)

Next mode translates the next actionable file from `PROGRESS.md` without the caller
naming it — the unit a `claude -p`, `/loop`, or scheduled run invokes. Invocation:

```
/rpg-translation next projects/<slug>
```

1. Run `python3 .claude/skills/rpg-translation/scripts/next_file.py projects/<slug>`
   and branch on its exit code:
   - **0** — stdout is the source path. Run the full pipeline on it exactly as if
     invoked `/rpg-translation <path> unattended`; every unattended rule (no stops,
     `[MISSING:]` placeholders, blocked delivery) applies unchanged. If the next-mode
     invocation itself included `review=subagent`, forward that keyword unchanged to
     this per-file run.
   - **3** — nothing pending or in progress: report that all files are done and end.
   - **4** — only blocked files remain: relay the script's message and end. Harvest
     is interactive; it cannot be run from here.
   - **2** — relay the script's error verbatim and end.
2. The script's pick is authoritative — never choose a file by reading `PROGRESS.md`
   yourself. Translate exactly **one** file per invocation; pacing across files belongs
   to the outer driver (cron interval, `/loop` cadence, `/schedule`).
3. Next mode only reads `PROGRESS.md`; Phase 5 and blocked delivery remain its sole
   writers, which is what makes repeated invocations converge on "nothing to do".

---

## Phase 0: Setup

1. **Sanity check first.** Verify the source file, `translation-rules.md`, and `GLOSSARY.md`
   all exist before doing anything else. A missing source file usually means
   `projects/<slug>/source/` is a symlink to a repo that hasn't been cloned — stop and tell
   the user exactly what to clone and where (see the repo `README.md` Setup section). Do not
   improvise paths or proceed partially.
2. Read the source `.md` file completely.
3. Read `projects/<slug>/translation-rules.md` — internalize: source and target language,
   register rules, terminology and term-detection rules, capitalisation conventions, and the
   gendered-language scheme if the project defines one.
4. Read `projects/<slug>/GLOSSARY.md` — load all approved entries and the File register.
5. **Assign file gender** (only if the project uses a gender-alternation scheme; skip
   otherwise). Check the File register for this file; if unassigned, determine it per the
   scheme in `translation-rules.md` and record it. Files with no `nav_order` / no generic
   passages get "—" (no gender needed).
6. Create the workspace directory.

## Phase 1: Terminology — Propose, Then WAIT for Approval

Terminology is settled **before** translating, so the translation runs once against a
complete glossary.

1. **Scan the source for glossary-needing terms** using the detection criteria in
   `translation-rules.md`. Default for English sources, if the project defines none:
   capitalised game terms. Watch for multi-word terms and recurring mechanics vocabulary
   the project's criteria flag.
2. Cross-reference against GLOSSARY.md. Terms already approved need nothing.
3. For each missing term, draft a proposal per the protocol in
   `references/glossary-integration.md`: context quote, 2–3 candidates with rationale, one
   concrete recommendation, gender/number, usage note. Check proposals for consistency with
   existing entries; flag conflicts. Save to the workspace `proposals.md`.
4. **Present the proposals to the user** under a `## Glossary Proposals — [filename]`
   heading and ask them to approve, reject, or override each term. Don't pad with restated
   examples — the proposals already show the terms.
5. **STOP and wait for the user's response. Do not begin translating until they reply.**
6. Record the decisions: add approved entries to the project's `GLOSSARY.md` in the standard
   entry format, and update the File register if a gender was newly assigned this session.
7. If there were no missing terms, note "No missing terms this session" and continue.
8. **Unattended runs skip the stop:** do not execute steps 4–6. Save `proposals.md` as
   usual (the next harvest consumes it), treat every missing term as a late discovery
   (`[MISSING: term]` during translation), and continue straight to Phase 2.

## Phase 2: Translation

Translate the full file following ALL rules in `translation-rules.md`, every approved
GLOSSARY.md entry exactly as written, and every structural invariant in
`references/markdown-preservation.md`. Core discipline:

- Apply glossary entries exactly; do not re-justify or modify them. If you believe an entry
  is wrong, use it anyway and flag a revision proposal (see
  `references/glossary-integration.md`).
- For a game term discovered mid-translation that has no entry (a **late discovery** the
  Phase 1 scan missed): use `[MISSING: SourceTerm]` as a placeholder — never improvise — and
  keep a list for Phase 3.
- Apply the file's assigned gender throughout generic passages, honouring fixed-gender
  terms, if the project uses the scheme.
- One output paragraph per source paragraph, one heading per heading, one list item per list
  item, one table row per table row. Never merge, split, or reorder logical units.
- If the source is unclear: mark `[unclear in original]`, do not invent.

Save the result to the workspace `first-pass.md`.

### Chunking (files over ~250 lines)

Long single-pass translations degrade toward the end. For files over ~250 lines:

1. Split at `##` (H2) boundaries into chunks of roughly 100–250 lines; front matter and any
   preamble belong to the first chunk. Never split inside a table, list, or code block.
2. Translate the chunks **in order, one at a time**, each under the full discipline above.
3. Reassemble in order into `first-pass.md`. The structure check below runs on the whole
   reassembled file — never on chunks alone.

**Optional parallel acceleration:** chunks may be translated by parallel subagents (the
standard Task/Agent mechanism — no special configuration). Each chunk prompt must contain,
verbatim: the chunk's source text, ALL approved glossary entries, the register rules and
gender assignment from `translation-rules.md`, the structure-preservation rules (or the
content of `references/markdown-preservation.md`), and the `[MISSING: term]` rule. Each
subagent returns only its translated chunk; the Lead reassembles and remains responsible
for everything else. Review (Phase 3) has its own, separate delegation option — see
Phase 3: Subagent review.

### Structure check (mandatory)

```
python3 .claude/skills/rpg-translation/scripts/check_structure.py <source> <workspace>/first-pass.md
```

Fix every `[FAIL]` and re-run until it passes.

### Glossary check (mandatory)

```
python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md <source> <workspace>/first-pass.md --allow-missing
```

`--allow-missing` downgrades `[MISSING: term]` placeholders to warnings — they are
legitimate until revision. Fix every other `[FAIL]` (leaked source terms, banned forms)
and re-run until it passes — with one exception: in an unattended run, a leak `[FAIL]`
adjudicated as a homograph (below) may stand; carry it forward and expect blocked
delivery (Phase 5). Only then proceed to review.

**Adjudicating leak hits:** a leaked-source-term `[FAIL]` includes context excerpts.
Read each one: if the hit really is the source term left untranslated, fix the
translation. If it is an ordinary target-language word that merely spells like the
source term (a cross-language homograph — e.g. EN "Dice" vs ES *dice*, "says"), the
translation is correct and the entry needs a `no-leak-check` exemption (see
`references/glossary-integration.md`). An exemption is a glossary change: in an
interactive session, present it as a mini-approval (same protocol as late discoveries)
and add the marker to the entry's Usage Notes on approval; in an unattended run, save
an exemption proposal to the workspace `proposals.md` (it queues for the next harvest)
and expect blocked delivery (Phase 5). Never add the marker without approval.

## Phase 3: Review

Structure is already verified by script — spend the review entirely on what only judgement
can catch. Work in this priority order:

1. **FABRICATION (critical):** go paragraph by paragraph through the *translation*; verify
   each corresponds to source content. Flag anything not in the source, and any numbers,
   names, or facts that differ.
2. **OMISSION (critical):** go paragraph by paragraph through the *source*; verify every
   paragraph has a corresponding translated paragraph.
3. **GLOSSARY COMPLIANCE (major):** the mechanical part is already gated by
   `check_glossary.py` — spend judgement only on what the script cannot see: correct
   inflection of approved terms in context, an approved term used for the wrong concept,
   and glossary-worthy terms the scan missed. Review the checker's `[WARN]` lines and fix
   or consciously dismiss each one.
4. **REGISTER (major):** verify every register rule in `translation-rules.md` — form of
   address, banned forms and regionalisms, calques from the source language, natural
   target-language syntax and punctuation norms.
5. **GENDER AGREEMENT (major — skip if the project defines no scheme):** generic passages
   use the assigned gender; adjectives, participles, possessives, and plurals agree; no
   mid-passage switches; fixed-gender terms rendered per the rules regardless of file gender.
6. **STYLE (minor):** consistent register, consistent game-term capitalisation, consistent
   punctuation.

Save findings to the workspace `review-feedback.md`:

````
## Review Feedback — [filename]

### Critical Issues (MUST fix)
1. [Location: section heading] TYPE: "problematic text"
   — source says "source text". Fix: "corrected text"

### Major Issues (SHOULD fix)
...

### Minor Issues (CONSIDER fixing)
...

### Counts
- Critical: N — Major: N — Minor: N
````

**Late discoveries:** if the translation contains `[MISSING: term]` placeholders, draft
proposals for them now (same protocol as Phase 1). Interactive session: present them to
the user for a mini-approval before revising, then add approved entries to GLOSSARY.md.
Unattended run: no mini-approval — save the proposals to the workspace `proposals.md`
(they queue for the next harvest), leave the placeholders in place, and expect blocked
delivery in Phase 5.

### Subagent review

When the invocation set `review=subagent`, the Lead does NOT perform the pass above itself.
Instead it dispatches **one** fresh-context subagent whose prompt contains, verbatim:

- the full source text,
- the full translation (`first-pass.md`),
- ALL approved glossary entries,
- the register rules and the file's gender assignment from `translation-rules.md`,
- the priority-order checklist above (severity levels) and the `review-feedback.md` output
  format,
- the `[WARN]` lines from the Phase 2 glossary-check run — the subagent recommends
  fix/dismiss per line,
- an explicit instruction that it is reviewing someone else's translation and must flag,
  not fix: feedback only.

The subagent returns the `review-feedback.md` content; the Lead saves it to the workspace
unchanged.

**Lead verification duty:** before applying fixes in Phase 4, re-read the location of every
*critical* finding and confirm it against the source — a fresh-context reviewer can
hallucinate findings too. Findings that don't survive verification are struck from
`review-feedback.md` with a one-line note, not silently dropped.

**What never delegates, in either mode:** late-discovery proposal drafting and
mini-approvals, glossary edits, Phase 4 revision, both checker re-runs, delivery.

## Phase 4: Revision + Re-verify

1. Apply ALL critical and major fixes from `review-feedback.md`; apply minor fixes at your
   judgement. Replace every `[MISSING: term]` placeholder with its newly approved entry
   (interactive runs; in unattended runs placeholders remain — see step 5).
2. **Change text only — never restructure.** No adding, removing, or reordering paragraphs,
   headings, list items, or table rows. Glossary corrections are applied in place.
3. Save to the workspace `revised.md`.
4. **Re-run the structure check** against `revised.md`. Fix and re-run until it passes.
5. **Re-run the glossary check**, now without `--allow-missing`:

   ```
   python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md <source> <workspace>/revised.md
   ```

   Fix every `[FAIL]` and re-run until it passes — with one exception: in an unattended
   run, `[MISSING:]` failures and leak hits adjudicated as homographs (Phase 2 protocol)
   cannot be fixed without approval and route the file to blocked delivery (Phase 5).
   Read the `[WARN]` lines and fix what judgement agrees with.
6. Re-read each location named in a critical issue and confirm the fix actually landed.

## Phase 5: Delivery

Delivery requires both checkers passing on `revised.md`. If, in an unattended run, the
glossary check fails only on `[MISSING:]` placeholders and/or leak hits adjudicated as
homographs (Phase 2 protocol), execute **Blocked delivery** (below) instead of steps 1–6.

1. Write `revised.md` to `projects/<slug>/output/<source-filename>` (create `output/` if
   needed). Do NOT display the translated content in the conversation — the user reviews
   the file.
2. Report to the user: the output path, a one-line status (e.g. "Translation written —
   N critical, M major, K minor issues resolved; structure check passed"), and any pending
   proposals that remain unresolved.
3. Output the Session Glossary Summary per `references/glossary-integration.md`.
4. Update `projects/<slug>/PROGRESS.md`: mark the file complete (and fill the Gender column
   if the project tracks one).
5. Append a session entry to `projects/<slug>/HISTORY.md`:

   ```
   ## [date] — [filename]
   [N] terms approved ([list or "none"]); [one line: notable decisions, revision proposals, or "no incidents"].
   ```

6. **Commit in the project repo** (check for `projects/<slug>/.git`; if the project is not
   its own repo, skip silently):
   - From inside `projects/<slug>/`, stage exactly this session's files by name —
     `output/<filename>`, `GLOSSARY.md`, `PROGRESS.md`, `HISTORY.md`. Never `git add .`.
   - Commit message names the file, e.g. `Translate combat.md (12 new glossary entries)`.
   - Do NOT push unless the user asks.
   - The project repo's remote is separate from the tools repo — never commit project files
     in the tools repo.

### Blocked delivery (unattended run, unapproved terms remain)

Do NOT write anything to `output/`. Instead:

1. Keep the workspace intact — `revised.md` (placeholders included) is the resume point.
2. Update `PROGRESS.md`: mark the file `blocked — awaiting N glossary terms (next harvest)`
   (proposed `no-leak-check` exemptions count toward N — they are glossary decisions too).
3. Append a `HISTORY.md` entry naming the queued terms and exemptions.
4. Commit `PROGRESS.md` and `HISTORY.md` in the project repo (message e.g.
   `Block combat.md on 3 unapproved terms`), following the same commit rules as step 6.
5. Report: the file is blocked, which terms are queued, and that after the next harvest
   re-invoking the skill on the same file resumes from the workspace — replace any
   placeholders in `revised.md` (a file blocked only on an exemption has none), re-run
   both checkers, deliver normally.

---

## Anti-Fabrication Rules (apply at all phases)

- NEVER add content not in the source
- NEVER change numbers, dice notation, or stat values
- NEVER substitute one character name for another
- If source is unclear: mark as `[unclear in original]`, do not invent
- Translation: paragraph-by-paragraph correspondence
- Review: forward pass (translation→source) + backward pass (source→translation)
