# Roadmap #3 — Batch driver: `next` mode + `next_file.py`

## Context

The pipeline is fully automatable per-file (`unattended` runs, blocked delivery, harvest mode landed as roadmap #1–#2), but nothing consumes `PROGRESS.md`: "translate everything remaining" is still a manual loop of manual invocations (roadmap weakness #6). This change adds the missing unit — a driver that reads `PROGRESS.md`, picks the next actionable file, and runs the existing unattended pipeline on it — so `claude -p`, `/loop`, and `/schedule` all have one thing to call.

**Decisions made with the user:**
- Form: a `next` mode in the rpg-translation skill (`/rpg-translation next projects/<slug>`), backed by a deterministic stdlib-only `next_file.py` that owns the picking logic.
- Batch size: exactly **one file per invocation** — pacing lives outside (cron interval, /loop cadence), per the roadmap's "pacing, not evasion" guidance.
- `next` always runs the existing unattended pipeline unchanged; the driver only **reads** `PROGRESS.md` (Phase 5 / blocked delivery remain the sole writers).
- Pick order: first `in progress` row (resume via existing `.translation-work/`), else first `pending` row, in table order; `blocked …` / `complete` skipped; matching tolerant (trim, case-insensitive, prefix-match).

## Step 1 — New script `.claude/skills/rpg-translation/scripts/next_file.py`

CLI: `next_file.py PROJECT_ROOT` (e.g. `next_file.py projects/bdp`). Derives `PROJECT_ROOT/PROGRESS.md` and `PROJECT_ROOT/source/`. Follow the existing checkers' conventions: stdlib-only, shebang + docstring documenting usage and exit codes, `main(argv) -> int`, `sys.exit(main(sys.argv[1:]))`.

**Parsing** — reuse the table idioms from `check_glossary.py` (`TABLE_DELIM_RE` at check_glossary.py:52, `table_cells` :63, `strip_markup` :72; copy them — the scripts are standalone, no imports between them). Find the first table whose first header cell contains `file` (case-insensitive), followed by a delimiter row. Rows → `(filename, status)` from cells 0 and 1; skip rows with an empty filename cell (template ships `| | |`).

**Pick logic:**
```python
def norm(status):
    return " ".join(strip_markup(status).lower().split())
# pass 1: first row where norm(st).startswith("in progress")  -> resume
# pass 2: first row where norm(st).startswith("pending")      -> fresh pick
# skip:   startswith("blocked") or startswith("complete")
# unknown/empty status on a named file: warn to stderr, skip (never guess)
```
Normalize whitespace/case only — do NOT touch dashes (real statuses contain an em-dash: `blocked — awaiting…`); prefix match makes it irrelevant.

**Output contract / exit codes** (0/2 match existing scripts; 3/4 are new "clean nothing" signals):

| Exit | Meaning | Output |
|---|---|---|
| 0 | file picked | stdout: **exactly one line**, the resolved path `PROJECT_ROOT/source/<file>`; human notes ("resuming in-progress file", "N pending remain after this") go to stderr so stdout stays machine-parseable |
| 3 | nothing pending (all complete / empty table) | stdout: `NOTHING TO DO — no pending or in-progress files in <PROGRESS.md path>` |
| 4 | only blocked rows remain actionable | stdout: `ONLY BLOCKED FILES REMAIN — run /rpg-translation harvest <PROJECT_ROOT>`, listing the blocked filenames |
| 2 | error | stderr: missing PROGRESS.md; no File/Status table; or picked file absent on disk |

Deciding 3 vs 4: after both passes fail, exit 4 if any row's status prefix-matches `blocked`, else 3.

**Edge case:** picked file missing on disk (dangling `source/` symlink — SRD repo not cloned): `os.path.isfile()` after picking → exit 2 with a message mirroring SKILL.md Phase 0 guidance ("likely a symlink to an uncloned repo — see README Setup"). Deterministic failure instead of burning a model turn.

## Step 2 — Tests (`tests/run-tests.sh` + one fixture)

- New fixture `tests/fixture/PROGRESS.md` with a real table: `| sample-chapter.md | pending |` — makes the fixture project drivable and covers the happy path with a tracked file.
- New test group in `tests/run-tests.sh` (script runs `cd "$(dirname "$0")/.."`, so use repo-root-relative paths; scratch projects via `mktemp -d` + `mkdir source` + `touch` + `printf` a PROGRESS.md, same style as existing tests). Exit codes 3/4 need explicit `rc=$?` numeric checks, not plain `if cmd` — add a comment noting why. Cases:
  1. Happy path on `tests/fixture`: exit 0, stdout exactly `tests/fixture/source/sample-chapter.md`, one line.
  2. Table order: two `pending` rows → picks the first.
  3. Resume first: `a.md pending`, `b.md in progress` → picks `b.md`.
  4. Tolerant statuses: `Complete`, `  PENDING  `, `blocked — awaiting 3 glossary terms (next harvest)` → picks the pending row.
  5. All complete → exit 3.
  6. Blocked + complete mix → exit 4, output mentions `harvest` and the project path.
  7. Empty table (`| | |`) → exit 3.
  8. Missing PROGRESS.md → exit 2; PROGRESS.md without a File table → exit 2.
  9. Listed file absent from `source/` → exit 2, message names the path.

## Step 3 — `SKILL.md` changes

File: `.claude/skills/rpg-translation/SKILL.md`.
1. **Invocation section** (after the `unattended` paragraph ending ~line 47): one-line pointer that `next` mode exists for batch driving.
2. **New section `## Next Mode (batch driver — one file per invocation)`** right after Harvest Mode (which ends ~line 103), pattern-matched to its style, ~10 lines:
   - Invocation: `/rpg-translation next projects/<slug>`.
   - Step 1: run `python3 .claude/skills/rpg-translation/scripts/next_file.py projects/<slug>`; interpret exit code: **0** → stdout is the source path; run the full pipeline exactly as if invoked `/rpg-translation <path> unattended` (all unattended rules apply unchanged). **3** → report all files done, end. **4** → relay the message (harvest is interactive; cannot be driven unattended), end. **2** → relay the error verbatim, end.
   - Rules: the script's pick is authoritative — never choose a file by reading PROGRESS.md yourself; exactly one file per invocation (pacing belongs to the outer driver); `next` only reads PROGRESS.md — Phase 5 / blocked delivery remain the sole writers.
3. **Frontmatter `description`**: add triggers `'translate the next pending file'`, `'/rpg-translation next'`, `'batch translate'`.

## Step 4 — Docs

- **README.md**: extend the batch paragraph (line 26) — after a harvest, `/rpg-translation next projects/<slug>` translates the next pending file unattended (resuming an interrupted file first); it is the unit a `claude -p`, `/loop`, or scheduled run invokes, one file per invocation. Add `next_file.py` to the Repository tour (section at line 84).
- **docs/roadmap.md**: tick item #3 as `- [x] … — landed 2026-07-06.` with a one-line summary (`next` mode + `next_file.py`, exit-code contract 0/2/3/4), matching #1/#2 style. Update the "Three ways to drive it" table's headless example to `claude -p "/rpg-translation next projects/x"`.
- **projects/_template/**: no changes — the status vocabulary comment in the template PROGRESS.md is already the contract the script parses.

## Step 5 — Verification

1. `bash tests/run-tests.sh` — all existing groups plus the new next_file group pass.
2. Manual sanity from repo root: `python3 .claude/skills/rpg-translation/scripts/next_file.py tests/fixture` → prints `tests/fixture/source/sample-chapter.md`, exit 0, exactly one stdout line. Scratch dir cycling each status mix confirms 0/2/3/4.
3. Commit in **this repo** (tooling change). Sequencing: script → tests (pin the contract) → SKILL.md → docs.

Nothing may depend on `projects/bdp` — it is not cloned locally; everything runs against `tests/fixture` and scratch dirs.
