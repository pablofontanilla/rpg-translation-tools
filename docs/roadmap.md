# Tooling Analysis & Automation Roadmap

*Written 2026-07-04, from a review of the skill, checker, template, and README. This is a
working document — strike items as they land, revise conclusions as evidence comes in.*

## Scope

The tool stays focused on **translating Markdown files to ease translating static webpages**
(Jekyll/SRD sites). Nothing below broadens that scope.

## Assessment

### Strong points (preserve these)

- **Glossary-first approval gate.** Terminology is decided before translation, with rationale
  and rejected alternatives recorded. This is what professional CAT workflows do, and it is
  built into the architecture rather than the prompt. The single best design decision.
- **Determinism lives in the right place.** `check_structure.py` moves structure fidelity
  (front matter, tables, dice notation, URLs, code spans) out of LLM judgment into a
  stdlib-only script with fixture self-tests. A translation cannot ship while it fails.
  Pattern to keep: non-deterministic generation gated by deterministic verification.
- **Clean separation of concerns.** Language rules in `translation-rules.md`, terminology in
  `GLOSSARY.md`, language-agnostic skill, one repo per project. Proven end-to-end (BDP 21/21,
  site live).
- **Resumability.** The per-file `.translation-work/` workspace lets an interrupted session
  resume mid-pipeline instead of restarting — load-bearing for automation (see usage limits
  below).

### Weak points

1. **The Phase 1 STOP is the automation blocker.** Every file requires a synchronous human
   mid-pipeline. Right call for quality; wrong place for automation — the gate is welded into
   the middle of the flow instead of hoisted to the front.
2. **Glossary compliance is checked by judgment, not script.** "Approved term X must appear
   as Y; banned regionalisms must not appear" is ~90% mechanically checkable, but currently a
   "major" item in the semantic review. A script would catch what the model misses and free
   review attention for fabrication/omission.
3. **Self-review by the context that produced the translation.** SKILL.md forbids delegating
   review ("review quality depends on accumulated context"). Accumulated context helps
   *glossary* consistency but hurts *fabrication/omission* detection — a model is
   systematically worse at catching its own errors in its own context. A fresh-context
   reviewer (source + translation + glossary + rules only) would likely catch more. Untested
   hypothesis — measurable against the BDP corpus.
4. **No retroactive consistency tooling.** A term approved while translating file 15 is never
   re-checked against files 1–14, which may have phrased it differently pre-approval. Real
   drift risk at ~500 glossary terms.
5. **No incremental-update story.** The pipeline is whole-file. Maintaining a site whose
   upstream SRD evolves needs "these 3 sections changed; retranslate just those" — otherwise
   every upstream fix costs a full file pass.
6. **No batch driver.** `PROGRESS.md` tracks state but nothing consumes it; "translate
   everything remaining" is a manual loop of manual invocations.

## Planned changes (priority order)

- [x] **1. Harvest mode — split terminology from translation.** A mode that scans *all*
      pending source files, produces one consolidated proposals document, and gets everything
      approved in a single interactive session. Afterwards, per-file translation runs against
      a complete glossary with no stops — the change that makes automation viable. Late
      discoveries keep using `[MISSING: term]` and queue for the next harvest. — landed 2026-07-05.
- [x] **2. `check_glossary.py` — deterministic glossary-compliance checker.** `GLOSSARY.md`
      is already a parseable Markdown table. Checks: every source-term occurrence maps to the
      approved translation (capitalisation included); banned forms absent; `[MISSING:]`
      placeholders flagged. Becomes a second ship-gate next to the structure check, and
      doubles as the retroactive-consistency scanner for weakness #4 (run it over `output/`
      after any glossary addition). — landed 2026-07-05.
- [x] **3. Batch driver.** Reads `PROGRESS.md`, picks the next pending file, runs the
      pipeline. This is the unit a cron/loop/headless invocation calls. — landed 2026-07-06
      as `next` mode (`/rpg-translation next projects/<slug>`, one file per invocation)
      backed by `next_file.py` (exit contract: 0 = picked, 3 = nothing pending,
      4 = only blocked — harvest needed, 2 = error).
- [x] **4. Fresh-context review as an option.** `review mode: in-session | subagent` in the
      skill. Cheap to implement; A/B it on already-translated BDP chapters to see which mode
      catches more seeded errors before making it the default. — option landed 2026-07-06;
      default unchanged pending the A/B protocol run, see
      `docs/research/review-mode-ab-protocol.md`.
- [ ] **5. (Later) Diff-aware retranslation.** Detect changed sections upstream (git diff of
      the source repo), retranslate only affected chunks, re-run both checkers on the
      reassembled file.

## Automation conclusions

**Feasibility:** the deterministic skeleton (checkers, gates, retry-until-pass) already
exists. The *workflow* can be deterministic — fixed phases, script-verified gates, bounded
retries — while the *generation* inside it never will be; that's fine because the gates
decide what ships. Item #1 above is the only prerequisite for unattended runs.

**Three ways to drive it** (after #1 and #3 land):

| Driver | How | Notes |
|---|---|---|
| Headless Claude Code | `claude -p "/rpg-translation next projects/x"` from cron/shell | Uses existing subscription auth and the skill as-is |
| `/loop` in-session | Self-paced "translate next pending file" loop in one long session | Simplest; machine must stay on |
| `/schedule` cloud agents | Cron-style scheduled runs | Fires without the local machine on |

**Cost per file:** roughly 4 model passes over the text (read, translate, review, revise)
plus glossary context each pass. A 200–400-line chapter is a modest single-run job; prompt
caching absorbs most of the repeated ~500-term glossary reads within a run.

### Personal-account usage limits (5-hour question)

- The limit on Pro/Max is a **rolling 5-hour usage window plus a weekly cap** — usage accrues
  per token; sessions don't die at 5 hours. Exact budgets shift over time; check
  <https://support.claude.com> before relying on specifics.
- Automation works on a personal account. Implications:
  - A back-to-back batch will hit the window ceiling. Workaround is **pacing, not evasion**:
    one or two files per window (cron every few hours, or `/loop` with long intervals),
    overnight runs spanning multiple windows, or Max for a bigger budget.
  - Interruption at the limit is already handled: `.translation-work/` holds partial
    progress; the next invocation resumes rather than re-spends.
  - **Escape hatch: the Anthropic API** — no 5-hour windows, pay-per-token, Batch API at 50%
    off for non-urgent bulk work. Separate billing and would mean rebuilding the pipeline
    outside Claude Code (or via the Agent SDK), so only if pacing genuinely becomes the
    bottleneck. For tens of files, a paced cron on the existing plan is the pragmatic answer.

## Next step

With #1–#3 landed the unattended loop is complete: harvest once, then any driver calls
`/rpg-translation next projects/<slug>` until nothing is pending. #4's `review=subagent`
option has landed; running the A/B protocol in `docs/research/review-mode-ab-protocol.md`
against the BDP corpus (once cloned) is next, followed by #5 (diff-aware retranslation)
if the default stays unchanged.
