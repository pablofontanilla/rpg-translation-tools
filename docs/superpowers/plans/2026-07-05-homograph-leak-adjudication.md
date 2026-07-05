# Homograph Leak-Check Adjudication Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> **On execution start:** this file already lives at `docs/superpowers/plans/2026-07-05-homograph-leak-adjudication.md`; include it in Task 1's commit.

**Goal:** Give the glossary leak check an adjudication path for cross-language homographs: context excerpts in leak reports, a per-entry `no-leak-check` exemption marker, and skill-doc protocol so exemptions go through approval (agent as proposer, marker as decision record, regex as enforcer).

**Architecture:** `check_glossary.py` stays a deterministic gate — it gains context excerpts on leak `[FAIL]` lines (so a reader can adjudicate), a one-line exemption hint, and a `no-leak-check` marker parsed from the entry's Usage Notes column that skips only the leak check for that entry. All judgment lives in the skill layer: SKILL.md tells the Lead to adjudicate each leak hit from its excerpts; a homograph verdict becomes an exemption *proposal* (mini-approval interactive, harvest queue + blocked delivery unattended). No LLM call ever enters the checker.

**Tech Stack:** Python 3 stdlib only; bash test harness (`tests/run-tests.sh`) with fixtures; Markdown skill/reference docs.

## Context

The leak check hard-fails any whole-word, case-insensitive hit of an approved source term in the translation prose. When a source term is also an ordinary target-language word (EN "Dice" vs ES *dice* = "says"), every correct use of the target-language word fails, and an unattended run deadlocks: the failure is not a `[MISSING:]` failure, so it can't route to blocked delivery, and the model can't "fix" a correct translation. Design agreed with the user (2026-07-05): the checker reports context and honors a persistent per-entry exemption; the skill adjudicates and proposes; the human approves.

## Global Constraints

- `check_glossary.py` stays **stdlib only — no dependencies**; no network, no LLM calls inside the checker.
- Exit codes unchanged: `0` all clear (warnings allowed unless `--strict`), `1` any failure, `2` usage error.
- The `no-leak-check` marker disables **only** the source-term leak check for its entry; target-presence, capitalisation, and rejected-alternative checks still apply.
- Exemptions are glossary decisions: the skill docs must require proposal → user approval before the marker is added — never added silently, especially not by an unattended run.
- The skill and script stay **language-agnostic** (fixtures are EN→ES, that's fine; the marker name is language-neutral).
- `tests/run-tests.sh` must end `ALL TESTS PASSED` after every task.
- Existing fixture guarantees hold: `translated-good.md` stays warning-free under `--strict`; the broken/warnings fixtures keep exactly their planted violations.

## File Map

| File | Change |
|---|---|
| `.claude/skills/rpg-translation/scripts/check_glossary.py` | Context excerpts, hint line, `no-leak-check` marker (Task 1) |
| `tests/fixture/GLOSSARY.md` | Add marked homograph entry `Dice / Dados` (Task 1) |
| `tests/run-tests.sh` | New test blocks 12–13 (Task 1) |
| `.claude/skills/rpg-translation/SKILL.md` | Adjudication protocol; blocked-delivery routing for homograph verdicts (Task 2) |
| `.claude/skills/rpg-translation/references/glossary-integration.md` | Marker documentation + scan-triage guidance (Task 2) |

---

### Task 1: Checker — context excerpts, exemption hint, `no-leak-check` marker

**Files:**
- Modify: `.claude/skills/rpg-translation/scripts/check_glossary.py`
- Modify: `tests/fixture/GLOSSARY.md`
- Modify: `tests/run-tests.sh`

**Interfaces:**
- Consumes: existing `Entry`, `parse_glossary`, `word_pattern`, `check_file`, `main` in `check_glossary.py`; fixtures `tests/fixture/GLOSSARY.md`, `tests/fixture/translated-glossary-broken.md`, `tests/fixture/translated-good.md`.
- Produces: `Entry.leak_check: bool` (False when the entry's Usage Notes cell contains `no-leak-check`); `excerpts(matches, text, limit=2, span=30) -> list[str]`; leak `[FAIL]` details now end with ` · `-joined context excerpts; `main` prints one `note: … no-leak-check …` hint line per file that has leak failures. Task 2's docs reference the marker name `no-leak-check` and the excerpts verbatim.

- [ ] **Step 1: Add the homograph entry to the fixture glossary.** In `tests/fixture/GLOSSARY.md`, add this row to the `## Terms` table, after the `Saving Throw` row:

```markdown
| Dice | Dados | — | masc. pl. | no-leak-check — *dice* is everyday Spanish ("says") |
```

(Verified against the current fixtures: neither `dice` nor `Dados` appears as a standalone word in `sample-chapter.md`, `translated-good.md`, or the broken/warnings fixtures, so blocks 4–11 are unperturbed.)

- [ ] **Step 2: Add failing tests.** In `tests/run-tests.sh`, insert immediately after block 11 (`rm -f "$WRAP"`) and before the final `if [ "$fails" -eq 0 ]; then` summary:

```bash
# 12. Leak failures carry context excerpts and the homograph exemption hint.
python3 "$GCHECK" "$GLOS" "$SRC" "$GBROKEN" > /tmp/gcheck-ctx.out 2>&1
if grep -q "resta el Armor del objetivo" /tmp/gcheck-ctx.out; then
  note "ok: leak failure includes a context excerpt"
else
  fail "leak failure lacks a context excerpt:"
  cat /tmp/gcheck-ctx.out
fi
if grep -q "no-leak-check" /tmp/gcheck-ctx.out; then
  note "ok: leak failure prints the homograph exemption hint"
else
  fail "homograph exemption hint missing:"
  cat /tmp/gcheck-ctx.out
fi

# 13. no-leak-check exempts a homograph entry; removing the marker restores the failure.
HOMO=/tmp/gcheck-homograph.md
cp "$GOOD" "$HOMO"
printf '\nEl texto dice que los Dados deciden el resultado.\n' >> "$HOMO"
if python3 "$GCHECK" "$GLOS" "$SRC" "$HOMO" --strict > /tmp/gcheck-homo.out 2>&1; then
  note "ok: marked homograph entry passes despite Spanish 'dice'"
else
  fail "no-leak-check marker did not exempt the homograph:"
  cat /tmp/gcheck-homo.out
fi
sed 's/no-leak-check//' "$GLOS" > /tmp/gcheck-glos-nomarker.md
if python3 "$GCHECK" /tmp/gcheck-glos-nomarker.md "$SRC" "$HOMO" > /tmp/gcheck-homo-leak.out 2>&1; then
  fail "unmarked homograph entry was not flagged as a leak"
else
  note "ok: without the marker the same hit fails as a leak"
fi
if grep -q "Dice" /tmp/gcheck-homo-leak.out; then
  note "ok: leak report names the homograph term"
else
  fail "leak report does not name Dice:"
  cat /tmp/gcheck-homo-leak.out
fi
rm -f "$HOMO"
```

- [ ] **Step 3: Run tests to verify the new ones fail** — `bash tests/run-tests.sh`. Expected: blocks 1–11 still pass (the new glossary row is inert against existing fixtures); block 12 fails both greps (no excerpts, no hint yet); block 13 fails its first check (marker not yet honored, so the appended Spanish *dice* is reported as a leaked "Dice" and exit is 1) while its last two checks pass. Summary `N TEST(S) FAILED`.

- [ ] **Step 4: Implement the checker changes.** Four edits in `.claude/skills/rpg-translation/scripts/check_glossary.py`:

**4a — docstring.** Replace the source-term-leakage bullet:

```
  - Source-term leakage: an approved source term appearing untranslated in
    the translation prose (skipped when the approved translation keeps the
    source term)
```

with:

```
  - Source-term leakage: an approved source term appearing untranslated in
    the translation prose (skipped when the approved translation keeps the
    source term, or when the entry's Usage Notes contain the no-leak-check
    marker — for cross-language homographs). Leak reports include context
    excerpts for adjudication.
```

**4b — `Entry` and `parse_glossary`.** Replace the `Entry` class:

```python
class Entry:
    def __init__(self, source, target, rejected, leak_check=True):
        self.source = source
        self.target = target
        self.rejected = rejected
        self.leak_check = leak_check
```

and in `parse_glossary`, replace the line `entries.append(Entry(cells[0], cells[1], rejected))` with:

```python
                    notes = cells[4] if len(cells) >= 5 else ""
                    entries.append(Entry(cells[0], cells[1], rejected,
                                         leak_check="no-leak-check" not in notes))
```

**4c — excerpts helper + leak branch.** Add after `word_pattern` (before `target_present`):

```python
def excerpts(matches, text, limit=2, span=30):
    """Whitespace-collapsed context excerpts around the first `limit` matches."""
    out = []
    for m in matches[:limit]:
        lo, hi = max(0, m.start() - span), min(len(text), m.end() + span)
        out.append("…" + " ".join(text[lo:hi].split()) + "…")
    return out
```

and in `check_file`, replace the leak branch:

```python
        if s_plain != t_plain and s_plain not in t_plain:
            hits = word_pattern(e.source, ignore_case=True).findall(dst)
            if hits:
                failures.append((f"Source term “{e.source}” leaked untranslated",
                                 f"{len(hits)} occurrence(s); approved translation is “{e.target}”"))
```

with:

```python
        if e.leak_check and s_plain != t_plain and s_plain not in t_plain:
            hits = list(word_pattern(e.source, ignore_case=True).finditer(dst))
            if hits:
                failures.append((f"Source term “{e.source}” leaked untranslated",
                                 f"{len(hits)} occurrence(s); approved translation is "
                                 f"“{e.target}”; " + " · ".join(excerpts(hits, dst))))
```

**4d — hint line in `main`.** In the per-pair reporting loop, immediately after the `for label, detail in warnings:` print loop, add:

```python
        if any(label.startswith("Source term") for label, _ in failures):
            print("note: a hit on an ordinary target-language word (a homograph) can be "
                  "exempted per entry — add no-leak-check to its Usage Notes "
                  "(see references/glossary-integration.md)")
```

- [ ] **Step 5: Run tests to verify they pass** — `bash tests/run-tests.sh`. Expected: `ALL TESTS PASSED` (blocks 1–13; block 5's grep for "Armor" still matches the longer detail line).

- [ ] **Step 6: Commit**

```bash
git add .claude/skills/rpg-translation/scripts/check_glossary.py \
        tests/fixture/GLOSSARY.md tests/run-tests.sh \
        docs/superpowers/plans/2026-07-05-homograph-leak-adjudication.md
git commit -m "Add leak-hit context excerpts and no-leak-check homograph exemption"
```

---

### Task 2: Skill docs — adjudication protocol and exemption approval flow

**Files:**
- Modify: `.claude/skills/rpg-translation/SKILL.md`
- Modify: `.claude/skills/rpg-translation/references/glossary-integration.md`

**Interfaces:**
- Consumes: Task 1's marker name `no-leak-check` (Usage Notes cell), excerpt-bearing leak `[FAIL]` lines, and the hint note — quote them exactly as implemented.
- Produces: nothing downstream; this closes the feature.

All SKILL.md edits are exact old → new replacements. The `>`-quoted text below is quoting convention — insert as normal prose matching the file's style.

- [ ] **Step 1: Phase 2 — adjudication protocol.** In SKILL.md's "Glossary check (mandatory)" subsection, replace:

> `--allow-missing` downgrades `[MISSING: term]` placeholders to warnings — they are
> legitimate until revision. Fix every other `[FAIL]` (leaked source terms, banned forms)
> and re-run until it passes. Only then proceed to review.

with:

> `--allow-missing` downgrades `[MISSING: term]` placeholders to warnings — they are
> legitimate until revision. Fix every other `[FAIL]` (leaked source terms, banned forms)
> and re-run until it passes. Only then proceed to review.
>
> **Adjudicating leak hits:** a leaked-source-term `[FAIL]` includes context excerpts.
> Read each one: if the hit really is the source term left untranslated, fix the
> translation. If it is an ordinary target-language word that merely spells like the
> source term (a cross-language homograph — e.g. EN "Dice" vs ES *dice*, "says"), the
> translation is correct and the entry needs a `no-leak-check` exemption (see
> `references/glossary-integration.md`). An exemption is a glossary change: in an
> interactive session, present it as a mini-approval (same protocol as late discoveries)
> and add the marker to the entry's Usage Notes on approval; in an unattended run, save
> an exemption proposal to the workspace `proposals.md` (it queues for the next harvest)
> and expect blocked delivery (Phase 5). Never add the marker without approval.

- [ ] **Step 2: Phase 4 step 5 — extend the unattended exception.** Replace:

> Fix every `[FAIL]` and re-run until it passes — with one exception: `[MISSING:]`
> failures in an unattended run cannot be fixed without approval and route the file to
> blocked delivery (Phase 5). Read the `[WARN]` lines and fix what judgement agrees with.

with:

> Fix every `[FAIL]` and re-run until it passes — with one exception: in an unattended
> run, `[MISSING:]` failures and leak hits adjudicated as homographs (Phase 2 protocol)
> cannot be fixed without approval and route the file to blocked delivery (Phase 5).
> Read the `[WARN]` lines and fix what judgement agrees with.

- [ ] **Step 3: Phase 5 — extend the blocked-delivery precondition.** Replace:

> Delivery requires both checkers passing on `revised.md`. If the glossary check fails
> only on `[MISSING:]` placeholders in an unattended run, execute **Blocked delivery**
> (below) instead of steps 1–6.

with:

> Delivery requires both checkers passing on `revised.md`. If, in an unattended run, the
> glossary check fails only on `[MISSING:]` placeholders and/or leak hits adjudicated as
> homographs (Phase 2 protocol), execute **Blocked delivery** (below) instead of steps 1–6.

- [ ] **Step 4: Blocked delivery — exemptions count as queued terms.** Replace:

> 2. Update `PROGRESS.md`: mark the file `blocked — awaiting N glossary terms (next harvest)`.
> 3. Append a `HISTORY.md` entry naming the queued terms.

with:

> 2. Update `PROGRESS.md`: mark the file `blocked — awaiting N glossary terms (next harvest)`
>    (proposed `no-leak-check` exemptions count toward N — they are glossary decisions too).
> 3. Append a `HISTORY.md` entry naming the queued terms and exemptions.

- [ ] **Step 5: Harvest Mode step 5 — record exemptions.** Replace the phrase `add approved entries to `GLOSSARY.md`;` (in Harvest Mode step 5) with `add approved entries (and any approved `no-leak-check` exemptions) to `GLOSSARY.md`;`.

- [ ] **Step 6: Usage Notes field — name the marker.** In `references/glossary-integration.md`, replace:

> - **Usage Notes** — capitalisation convention, plural form if irregular, special contexts, dice notation passthrough, etc.

with:

> - **Usage Notes** — capitalisation convention, plural form if irregular, special contexts, dice notation passthrough, etc. May also carry the `no-leak-check` marker (see "Homographs and the Leak Check" below).

- [ ] **Step 7: New reference section.** In `references/glossary-integration.md`, insert after the Banned Terms section's `--scan` code block and before the `---` preceding `## File Register Format`:

````markdown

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
````

- [ ] **Step 8: Verify** — `bash tests/run-tests.sh` → `ALL TESTS PASSED`. Then re-read SKILL.md's Phase 2 → Phase 4 → Phase 5 → Blocked delivery chain end-to-end: the homograph route must be unambiguous in both interactive and unattended modes, and every quoted name (`no-leak-check`, `proposals.md`, blocked status string) must match Task 1's implementation and the existing docs exactly.

- [ ] **Step 9: Commit**

```bash
git add .claude/skills/rpg-translation/SKILL.md \
        .claude/skills/rpg-translation/references/glossary-integration.md
git commit -m "Document homograph adjudication and no-leak-check approval flow"
```

---

## Verification (end-to-end)

1. `bash tests/run-tests.sh` → `ALL TESTS PASSED` (blocks 1–11 untouched, 12–13 green).
2. Manual smoke, from the repo root:
   - `python3 .claude/skills/rpg-translation/scripts/check_glossary.py tests/fixture/GLOSSARY.md tests/fixture/source/sample-chapter.md tests/fixture/translated-glossary-broken.md` → the `Armor` `[FAIL]` line ends with a `…y resta el Armor del objetivo…` excerpt, and a `note: … no-leak-check …` line appears; exit 1.
   - Append `El texto dice que los Dados deciden el resultado.` to a copy of `translated-good.md`; run the checker on it with `--strict` → `GLOSSARY OK`, exit 0 (marker honored).
   - Same file against a glossary copy with the marker sed-stripped → `[FAIL] Source term “Dice” leaked untranslated: 1 occurrence(s); … “…El texto dice que los Dados…”`-style excerpt, exit 1.
3. Skill dry-read: follow SKILL.md as if an unattended run hits a leak `[FAIL]` whose excerpt shows a homograph — the document must route, without ambiguity, to: exemption proposal saved to workspace `proposals.md` → blocked delivery → next harvest approves the exemption → resumed run passes.

## Execution

Per superpowers, execute task-by-task with subagent-driven development (fresh subagent per task, review between tasks). Tasks are ordered: 1 → 2.
