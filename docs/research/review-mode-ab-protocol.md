# A/B protocol: in-session vs. subagent review (roadmap #4)

*Written 2026-07-06, alongside the `review=subagent` design spec
(`docs/superpowers/specs/2026-07-06-fresh-context-review-design.md`). Not yet run —
this document specifies the experiment so it can be executed later without
re-deriving the design.*

## Prerequisite

This protocol runs against the BDP corpus (`bdp-translation-es`), which is **not
currently cloned** into `projects/bdp/`. Before running any step below, clone it per
`README.md` Setup so `projects/bdp/source/` and `projects/bdp/output/` resolve.

## Why this experiment exists

SKILL.md's default review mode runs in the session that just translated the file,
on the theory that accumulated context helps glossary consistency. The competing
hypothesis (roadmap weakness #3) is that the same accumulated context hurts
fabrication/omission detection — a model is systematically worse at catching its own
errors inside the context that produced them. `review=subagent` implements the
alternative; this protocol decides whether it should become the default.

## 1. Corpus

Select **6** already-delivered BDP chapters from `projects/bdp/output/`, chosen to
span:

- short and long files (roughly half under 150 lines, half over 250 — long enough
  that at least two selections exercise the chunked-translation path described in
  SKILL.md's Chunking section);
- table-heavy and prose-heavy content (at least one chapter dominated by stat
  blocks/tables, at least one that is mostly running rules text).

Record the 6 filenames chosen at run time in this document's changelog (see
"Running this protocol" below) — they are not fixed in advance because the corpus
isn't cloned as of writing.

## 2. Seeding

For each of the 6 chapters, copy the delivered translation (never edit the original
under `output/`) and plant **8–10** known errors in the copy, distributed across the
Phase 3 categories from SKILL.md:

1. **Fabrication** — insert a sentence, name, or number not present in the source.
2. **Omission** — delete a source paragraph's corresponding translated paragraph.
3. **Number/fact drift** — change a die size, distance, duration, or other stated
   fact so it no longer matches the source.
4. **Wrong-term-for-concept** — swap an approved glossary term into a sentence where
   it names the wrong game concept (the term itself is in the glossary; its use here
   is incorrect).
5. **Register violation** — introduce a banned form, a regionalism excluded by
   `translation-rules.md`, or a calque from the source language.
6. **Gender-agreement break** — mismatch an adjective, participle, possessive, or
   plural against the file's assigned gender, or switch gender mid-passage (skip
   this category for any project without a gender-alternation scheme).

Aim for every category represented at least once per file; spread the remainder by
judgment. Each seed must be a **semantic** change only — after seeding, run
`scripts/check_structure.py` (this skill's directory) against the seeded copy and
confirm it still passes. If a seed trips the structure checker, revise it (e.g. an
omission that deletes a whole table row will fail structurally; delete prose within
a paragraph instead, or replace content rather than removing a Markdown unit). The
structure checker must never be the thing that catches a seed — only the review
pass is under test.

For each file, record a **per-file answer key** before any review run: one line per
seed with its location (section heading or nearest anchor) and its category from the
list above. Keep the answer key out of both review runs' inputs.

## 3. Runs

Each of the 6 seeded files is reviewed twice, in separate sessions, review phase
only (no Phase 4 revision in either run):

- **In-session arm:** a session that has read `translation-rules.md`, `GLOSSARY.md`,
  and the source file, then performs Phase 3 review on the seeded copy exactly as
  SKILL.md describes for the default mode. This approximates rather than
  reproduces true in-session review — see the confound below.
- **Subagent arm:** invoke with `review=subagent` so a single fresh-context
  subagent performs the Phase 3 pass per SKILL.md's Subagent review subsection,
  receiving only the source, the seeded translation, the glossary, the rules, and
  the Phase 3 checklist — no memory of translating the file.

That is 12 review runs total (6 files x 2 modes). Save each run's
`review-feedback.md` output alongside the answer key for scoring; do not let one
mode's output influence the other's run.

## 4. Scoring

For each of the 12 runs, compare `review-feedback.md` findings against that file's
answer key and compute, per mode (aggregated across the 6 files):

- **Recall per category:** seeded errors found / seeded errors planted, computed
  separately for each of the six categories in section 2. A seed counts as found if
  the review flags the same location with a description matching the planted
  category (exact wording need not match).
- **False-positive count:** findings that correspond to neither a seeded error nor
  a genuine pre-existing issue in the original delivered translation. Genuine
  pre-existing issues (real problems in the file that predate seeding) are excluded
  from both the false-positive count and the recall count for either mode — they
  are not part of what this experiment measures — but note them below so they can
  be fixed separately.
- **Wall-clock and token cost:** time and token usage for each review run, so a
  recall improvement can be weighed against its cost.

Maintain a running list of genuine pre-existing issues surfaced by either arm,
tagged with file and location, for follow-up outside this experiment.

## 5. Decision rule

Flip the skill's default review mode to `subagent` **if and only if** the subagent
arm beats the in-session arm on combined recall across the critical categories —
fabrication, omission, and number/fact drift — **without** a materially worse
false-positive rate. Otherwise, keep in-session as the default and record the result
(including the recall/false-positive numbers) in `docs/roadmap.md` item #4.
"Materially worse" is a judgment call to be made when the numbers are in hand; record
the reasoning alongside the decision, not just the verdict.

## 6. Confound, stated honestly

True in-session review — the same session that just produced the translation,
reviewing its own fresh output — cannot be recreated for chapters that were
translated and delivered in a past session. The in-session arm in this protocol is
an approximation: a session that has read the rules, glossary, and source, then
reviews a translation it did not itself write. That approximation likely
**understates** whatever advantage true in-session context has for glossary
consistency (there is no accumulated context from having just made those specific
choices) while still being a reasonable proxy for the fabrication/omission question
the experiment cares most about. In other words, this experiment measures the
fresh-context effect conservatively with respect to the subagent arm's competing
strength, not favorably. A live A/B run on future new translations — comparing true
in-session review against a subagent dispatched immediately after — is the
confirmatory follow-up once this offline protocol has produced a first-pass result.

## Running this protocol

When this protocol is actually executed:

1. Clone `bdp-translation-es` into `projects/bdp/` if not already present.
2. List the candidate chapters in `projects/bdp/output/`, pick 6 per section 1, and
   append their filenames plus the pick rationale to a changelog entry below.
3. Follow sections 2–5 in order; keep seeded copies and answer keys out of the BDP
   repo's tracked output (a scratch location, or a clearly-named untracked directory
   inside the project, works — never overwrite a delivered file under `output/`).
4. Record the outcome in `docs/roadmap.md` item #4, linking back to this document.

### Changelog

- 2026-07-06: protocol written; not yet run. No corpus selected yet.
