# Fresh-Context Review Mode — Design (roadmap #4)

*Approved 2026-07-06. Scope: the `review=subagent` option plus a written A/B protocol.
The default review mode stays in-session until the A/B experiment decides otherwise.*

## Problem

SKILL.md forbids delegating Phase 3 review because "review quality depends on the
session's accumulated context." That context helps glossary consistency but plausibly
hurts fabrication/omission detection: a model is systematically worse at catching its
own errors inside the context that produced them (roadmap weakness #3). A fresh-context
reviewer — seeing only source, translation, glossary, and rules — may catch more. This
is an untested hypothesis, so it lands as an *option*, measurable against the BDP corpus.

## Design

### Mode selection: invocation keyword

`review=subagent` is a position-independent invocation keyword, parsed like `unattended`:

```
/rpg-translation projects/bdp/source/combat.md review=subagent
/rpg-translation projects/bdp/source/combat.md unattended review=subagent
/rpg-translation next projects/bdp review=subagent      # next mode forwards it
```

Absent the keyword, review runs in-session exactly as today. `review=in-session` is
accepted and means the default. The keyword works in unattended runs — a subagent
review needs no user.

### Subagent review (clean replacement — Approach A)

When `review=subagent` is set, the Lead does NOT perform the Phase 3 pass itself.
Instead it dispatches **one** fresh-context subagent whose prompt contains, verbatim:

- the full source text,
- the full translation (`first-pass.md`),
- ALL approved glossary entries,
- the register rules and the file's gender assignment from `translation-rules.md`,
- the Phase 3 checklist (priority order, severity levels) and the
  `review-feedback.md` output format,
- the `[WARN]` lines from the Phase 2 glossary-check run (the subagent recommends
  fix/dismiss per line),
- an explicit instruction that it is reviewing someone else's translation and must
  flag, not fix — it returns feedback only.

The subagent returns the `review-feedback.md` content; the Lead saves it to the
workspace unchanged.

**Lead verification duty:** before applying fixes in Phase 4, the Lead re-reads the
location of every *critical* finding and confirms it against the source — a fresh
reviewer can hallucinate findings too. Findings that don't survive verification are
struck from `review-feedback.md` with a one-line note, not silently dropped.

**What never delegates** (inherently session-bound, both modes): late-discovery
proposal drafting and mini-approvals, glossary edits, Phase 4 revision, both
checker re-runs, delivery.

### SKILL.md edits

- Intro (¶ "The pipeline runs in this session…", ~line 15): reword "review never
  delegates" to state both modes and the rationale each optimises for (accumulated
  context → glossary consistency; fresh context → fabrication/omission detection).
- Invocation section: document the keyword next to `unattended`.
- Phase 2 chunking note ("Review (Phase 3) is never delegated."): reword to point at
  the review-mode option.
- Phase 3: retitle to drop "(in-session…)"; add a **Subagent review** subsection with
  the dispatch prompt contents and the Lead verification duty above.
- Next Mode: note that `review=subagent` is forwarded to the per-file run.
- Frontmatter description: add trigger phrases ('fresh-context review',
  'review=subagent').

### A/B protocol doc: `docs/research/review-mode-ab-protocol.md`

A runnable-later experiment protocol (BDP repo required, not currently cloned):

1. **Corpus:** N already-delivered BDP chapters (suggest 6, spanning short/long,
   table-heavy/prose-heavy).
2. **Seeding:** into a copy of each delivered translation, plant K known errors
   (suggest 8–10 per file) across the Phase 3 categories: fabrication, omission,
   number/fact drift, wrong-term-for-concept, register violation, gender-agreement
   break. Record a per-file answer key (location, category). Seeded files must still
   pass `check_structure.py` (plant semantic errors, not structural ones) so the
   review pass is the only thing being tested.
3. **Runs:** each seeded file is reviewed twice — once in-session, once via
   `review=subagent` — in separate sessions, review phase only (no revision).
4. **Scoring:** per mode: recall per category (seeded errors found / planted),
   false-positive count (findings not in the key and not genuine pre-existing
   issues), and wall-clock/token cost. Genuine pre-existing issues found along the
   way are scored for neither mode but recorded.
5. **Decision rule:** flip the skill default to `subagent` iff it beats in-session
   on critical-category recall (fabrication + omission + number drift) without a
   materially worse false-positive rate; otherwise keep in-session and record the
   result in the roadmap.
6. **Confound, stated honestly:** true in-session review context — the session that
   *just translated* the file — cannot be recreated for already-delivered chapters.
   The in-session arm approximates it (a session that has read rules, glossary, and
   source, then reviews). The experiment therefore measures the fresh-context effect
   conservatively; a live A/B on future new translations would be the confirmatory
   follow-up.

### Docs

- `docs/roadmap.md`: tick #4 as "option landed 2026-07-06; default unchanged pending
  the A/B protocol run" and link the protocol doc.
- README: one sentence in the batch paragraph area is NOT needed (review mode is a
  pipeline detail, not a workflow change); leave README alone.

### Testing

No script changes — nothing for `tests/run-tests.sh`. Verification is by inspection:
SKILL.md instructions are consistent (no surviving "never delegates" contradiction),
and the protocol doc contains no placeholders.
