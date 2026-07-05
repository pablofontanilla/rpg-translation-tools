# Harvest Mode + Glossary Checker Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

> **On execution start:** this file already lives at `docs/superpowers/plans/2026-07-04-harvest-mode-and-glossary-checker.md`; include it in Task 1's commit.

**Goal:** Land roadmap items #1 (harvest mode — all terminology approved up front, in one session) and #2 (`check_glossary.py` — deterministic glossary-compliance ship-gate), converting the pipeline from "supervised tool" to "automatable tool".

**Architecture:** A new stdlib-only Python checker (`check_glossary.py`) mirrors the existing `check_structure.py` pattern — parse GLOSSARY.md, strip non-prose regions, run deterministic checks, exit 0/1/2 — and becomes the second ship-gate wired into SKILL.md. Harvest mode and the `unattended` invocation are pure SKILL.md/reference-doc additions: harvest consolidates all Phase-1 approvals into one session; unattended runs never stop and end in "blocked delivery" if unapproved terms survive to Phase 5.

**Tech Stack:** Python 3 stdlib only (re, argparse, unicodedata, os); bash test harness (`tests/run-tests.sh`) with fixture files; Markdown skill/reference docs.

## Context

The pipeline's Phase 1 STOP (user approves terminology mid-pipeline, per file) blocks automation, and glossary compliance is currently checked only by model judgement. Decisions confirmed with the user (2026-07-04):

1. **Late discoveries in unattended runs → block delivery.** Never ship placeholders to `output/`; mark file `blocked — awaiting N glossary terms` in PROGRESS.md, queue terms for the next harvest, resume from the workspace after approval.
2. **Banned forms come from both sources:** Rejected Alternatives parsed from glossary rows (→ warnings), plus an optional explicit `## Banned terms` table in GLOSSARY.md (→ hard failures).
3. **Gate strictness: FAIL exact, WARN fuzzy.** Hard failures: source-term leakage, `[MISSING:]` placeholders, explicit banned terms. Warnings: target term absent, capitalisation variants, rejected alternatives. `--strict` promotes warnings to failures.

## Global Constraints

- `check_glossary.py` is **stdlib only — no dependencies** (same as `check_structure.py`).
- Exit codes: `0` all clear (warnings allowed unless `--strict`), `1` any failure, `2` usage error.
- The skill stays **language-agnostic** — no Spanish/English specifics in SKILL.md or the script (fixtures are EN→ES, that's fine).
- Only prose is checked: front matter, fenced code blocks, code spans, HTML comments, Liquid tags, Jekyll attributes, link/image URLs are excluded (those regions belong to `check_structure.py`).
- All changes are tooling → committed in THIS repo (never in `projects/<slug>/`).
- `tests/run-tests.sh` must end `ALL TESTS PASSED` after every task.
- Roadmap wording preserved: late discoveries keep using `[MISSING: term]` and queue for the next harvest.

## File Map

| File | Change |
|---|---|
| `.claude/skills/rpg-translation/scripts/check_glossary.py` | **Create** — the checker (Tasks 1–3) |
| `tests/fixture/GLOSSARY.md` | Add `Sword/Espada` row + `## Banned terms` section (Task 1) |
| `tests/fixture/translated-glossary-broken.md` | **Create** — hard failures planted (Task 1) |
| `tests/fixture/translated-glossary-warnings.md` | **Create** — warnings planted (Task 2) |
| `tests/fixture/README.md` | Document the two new fixtures (Task 2) |
| `tests/run-tests.sh` | New test blocks 4–8 (Tasks 1–3) |
| `.claude/skills/rpg-translation/SKILL.md` | Glossary gate + `unattended` + blocked delivery (Task 4); Harvest Mode (Task 5) |
| `.claude/skills/rpg-translation/references/glossary-integration.md` | Banned-terms format (Task 4); harvest proposal format (Task 5) |
| `projects/_template/GLOSSARY.md` | Commented Banned-terms stub (Task 4) |
| `projects/_template/PROGRESS.md` | Status vocabulary incl. `blocked` (Task 5) |
| `README.md` | Checker in phase table + structure listing; harvest paragraph (Task 6) |
| `docs/roadmap.md` | Tick items #1 and #2 (Task 6) |

---

### Task 1: `check_glossary.py` — parser, prose extraction, hard-failure checks, CLI

**Files:**
- Create: `.claude/skills/rpg-translation/scripts/check_glossary.py`
- Create: `tests/fixture/translated-glossary-broken.md`
- Modify: `tests/fixture/GLOSSARY.md`
- Modify: `tests/run-tests.sh`

**Interfaces:**
- Consumes: existing fixtures `tests/fixture/source/sample-chapter.md`, `tests/fixture/translated-good.md`; GLOSSARY.md table format (`| Source Term | Target Term | Rejected Alternatives | Gender/Number | Usage Notes |`).
- Produces: CLI `check_glossary.py GLOSSARY.md SOURCE.md TRANSLATION.md [--strict] [--allow-missing]`; functions `parse_glossary(path) -> (entries, banned)` where `entries` is a list of `Entry(source, target, rejected)` and `banned` a list of strings; `prose(path) -> str`; `check_file(entries, banned, source_path, translation_path, allow_missing) -> (failures, warnings)` each a list of `(label, detail)` tuples; `word_pattern(term, ignore_case=False)`, `deaccent(s)`, `target_present(target, text)`. Tasks 2–3 extend this file; Task 4 references the CLI from SKILL.md.

- [ ] **Step 1: Update the fixture glossary** — overwrite `tests/fixture/GLOSSARY.md` with:

```markdown
# Glossary — Fixture Project (EN → ES)

Single source of truth for the fixture's terminology. Seeded with a few approved entries;
`sample-chapter.md` also contains terms that are deliberately *not* listed here (e.g.
**Morale**, **Hit Protection**), so the skill's proposal phase has something to do.

## Terms

| English Term | Spanish Term | Rejected Alternatives | Gender/Number | Usage Notes |
|---|---|---|---|---|
| Action | Acción | — | fem. sing. | Capitalised: *la Acción* |
| Armor | Armadura | Blindaje (rejected: sci-fi register) | fem. sing. | Capitalised: *la Armadura* |
| Sword | Espada | — | fem. sing. | Capitalised in weapon tables |
| Warden | Guardiana | Guardián (rejected: fixed feminine per rules) | fem. sing. | Always *la Guardiana*, regardless of context |

## Banned terms

Forms that must never appear in the translation, whatever the context (regionalisms,
calques). Parsed by `check_glossary.py`; hits are hard failures.

| Banned form | Reason |
|---|---|
| chequear | Latin American regionalism — use *comprobar* |
```

- [ ] **Step 2: Create the hard-failures fixture** `tests/fixture/translated-glossary-broken.md` — `translated-good.md` with exactly three planted violations: leaked `Armor` (line 14–15 area), banned `chequear` (list item 3), `[MISSING: Hit Protection]` (last paragraph). Full content:

````markdown
---
title: Fundamentos del Combate
nav_order: 3
parent: Inicio
layout: default
---

# Fundamentos del Combate

Cuando estalla una pelea, cada bando tira `1d20` para la iniciativa. La
Guardiana describe la escena; las jugadoras actúan en el orden que acuerden.

Todos los ataques infligen daño automáticamente: no hay tiradas de ataque.
Tira el dado de tu arma (por ejemplo, 2d6 para un mandoble) y resta el
Armor del objetivo.

Este capítulo da por hecho que has leído las [reglas básicas](../core/rules.md).
{: .note}

## Ataque y Daño {#combat}

| Arma | Dado | Notas |
|:-----|:----:|------:|
| Daga | d4 | Ocultable |
| Espada | d6 | Equipo estándar |
| Mandoble | 2d6 | A dos manos |

## Orden del Turno

1. Declara tu Acción.
2. Resuelve el daño:
   - Tira el dado del arma.
   - Resta la Armadura del total.
3. Tienes que chequear la Moral si un bando pierde a la mitad de los suyos.

### Ronda de Ejemplo

<!-- keep this example in sync with the table above -->

```text
Kara attacks with a Sword: d6 roll of 4, minus Armor 1 = 3 damage.
```

Un personaje que queda a 0 de [MISSING: Hit Protection] recibe el daño directamente en FUE.
````

(The `Armor` inside the code fence and the `Sword` in the source's fence must NOT be flagged — they verify prose-only scoping.)

- [ ] **Step 3: Add failing tests to `tests/run-tests.sh`** — insert this block immediately before the final `if [ "$fails" -eq 0 ]; then` block:

```bash
GCHECK=.claude/skills/rpg-translation/scripts/check_glossary.py
GLOS=tests/fixture/GLOSSARY.md
GBROKEN=tests/fixture/translated-glossary-broken.md

# 4. Faithful translation must pass the glossary check.
if python3 "$GCHECK" "$GLOS" "$SRC" "$GOOD" > /tmp/gcheck-good.out 2>&1; then
  note "ok: good translation passes glossary check"
else
  fail "good translation was rejected by glossary check:"
  cat /tmp/gcheck-good.out
fi

# 5. Hard violations must fail, each named in the report.
if python3 "$GCHECK" "$GLOS" "$SRC" "$GBROKEN" > /tmp/gcheck-broken.out 2>&1; then
  fail "glossary-broken translation was accepted"
else
  note "ok: glossary-broken translation rejected"
fi
for expected in "Armor" "MISSING" "chequear"; do
  if grep -q "$expected" /tmp/gcheck-broken.out; then
    note "ok: glossary report names violation: $expected"
  else
    fail "glossary report does not name violation: $expected"
    cat /tmp/gcheck-broken.out
  fi
done

# 6. --allow-missing downgrades [MISSING:] to a warning (for first-pass drafts).
sed 's/de Protección/de [MISSING: Hit Protection]/' "$GOOD" > /tmp/gcheck-missing.md
if python3 "$GCHECK" "$GLOS" "$SRC" /tmp/gcheck-missing.md > /dev/null 2>&1; then
  fail "[MISSING:] placeholder was not a failure by default"
else
  note "ok: [MISSING:] placeholder fails by default"
fi
if python3 "$GCHECK" "$GLOS" "$SRC" /tmp/gcheck-missing.md --allow-missing > /dev/null 2>&1; then
  note "ok: --allow-missing downgrades [MISSING:] to a warning"
else
  fail "--allow-missing still rejected the [MISSING:] placeholder"
fi

# 7. Glossary checker usage error path.
if python3 "$GCHECK" "$GLOS" only-one-file.md > /dev/null 2>&1; then
  fail "glossary checker usage error not reported"
else
  note "ok: glossary checker usage error exits non-zero"
fi
```

- [ ] **Step 4: Run tests to verify they fail** — `bash tests/run-tests.sh`. Expected: tests 1–3 still pass; new tests fail with `python3: can't open file ... check_glossary.py` (script missing), summary `N TEST(S) FAILED`.

- [ ] **Step 5: Write the checker** — create `.claude/skills/rpg-translation/scripts/check_glossary.py`:

```python
#!/usr/bin/env python3
"""Deterministic glossary-compliance checker for the rpg-translation skill.

Verifies a translated Markdown file against the project's GLOSSARY.md.

FAILURES (block delivery, exit 1):
  - [MISSING: term] placeholders left in the translation (downgraded to
    warnings by --allow-missing, for pre-revision drafts)
  - Source-term leakage: an approved source term appearing untranslated in
    the translation prose (skipped when the approved translation keeps the
    source term)
  - Banned terms (rows of the table under a "Banned" section in GLOSSARY.md)
    appearing in the translation

WARNINGS (reported, exit 0 — promoted to failures by --strict):
  - Approved target term absent from the translation although its source
    term occurs in the source file (inflection-tolerant, accent-insensitive)
  - Target term occurring with different capitalisation than approved
  - A rejected alternative appearing in the translation (matched
    case-sensitively, exactly as written in the glossary)

Only prose is checked: front matter, fenced code blocks, code spans, HTML
comments, Liquid tags, Jekyll attributes, and link/image URLs are removed
first (those regions belong to check_structure.py).

Usage:
    check_glossary.py GLOSSARY.md SOURCE.md TRANSLATION.md [options]
    check_glossary.py GLOSSARY.md --scan SOURCE_DIR OUTPUT_DIR [options]

Exit status: 0 = compliant (warnings allowed unless --strict),
             1 = failures found, 2 = usage error.
Stdlib only — no dependencies.
"""

import argparse
import os
import re
import sys
import unicodedata

FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
CODE_SPAN_RE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
LIQUID_RE = re.compile(r"\{%.*?%\}|\{\{.*?\}\}")
JEKYLL_ATTR_RE = re.compile(r"\{:\s*[^}]*\}")
LINK_RE = re.compile(r"(!?)\[([^\]]*)\]\([^)]*\)")
REF_DEF_RE = re.compile(r"^\s*\[[^\]]+\]:\s+\S+.*$", re.MULTILINE)
MISSING_RE = re.compile(r"\[MISSING:\s*([^\]]*)\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
TABLE_DELIM_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")


class Entry:
    def __init__(self, source, target, rejected):
        self.source = source
        self.target = target
        self.rejected = rejected


def table_cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return line.split("|")


def strip_markup(cell):
    return cell.replace("**", "").replace("*", "").strip()


def parse_glossary(path):
    """Return (entries, banned): term entries from any table whose first
    header cell contains 'Term'; banned forms from any table under a section
    whose heading contains 'banned' (or whose first header cell does)."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    entries, banned = [], []
    section = ""
    i = 0
    while i < len(lines):
        h = HEADING_RE.match(lines[i])
        if h:
            section = h.group(2).strip().lower()
            i += 1
            continue
        if "|" in lines[i] and i + 1 < len(lines) and TABLE_DELIM_RE.match(lines[i + 1]):
            header = [strip_markup(c).lower() for c in table_cells(lines[i])]
            if "banned" in section or (header and "banned" in header[0]):
                kind = "banned"
            elif header and "term" in header[0]:
                kind = "terms"
            else:
                kind = None  # e.g. the File register
            j = i + 2
            while j < len(lines) and "|" in lines[j] and lines[j].strip():
                cells = [strip_markup(c) for c in table_cells(lines[j])]
                if kind == "banned" and cells and cells[0] and cells[0] != "—":
                    banned.append(cells[0])
                elif (kind == "terms" and len(cells) >= 2 and cells[0]
                        and cells[1] and cells[0] != "—" and cells[1] != "—"):
                    rejected = []
                    if len(cells) >= 3:
                        for part in cells[2].split(";"):
                            alt = part.split("(")[0].strip()
                            if alt and alt != "—":
                                rejected.append(alt)
                    entries.append(Entry(cells[0], cells[1], rejected))
                j += 1
            i = j
            continue
        i += 1
    return entries, banned


def prose(path):
    """File content with every non-prose region removed."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                lines = lines[i + 1:]
                break
    kept, in_fence = [], None
    for line in lines:
        fence = FENCE_RE.match(line)
        if in_fence:
            if (fence and fence.group(2)[0] == in_fence[0]
                    and len(fence.group(2)) >= len(in_fence) and not fence.group(3).strip()):
                in_fence = None
        elif fence:
            in_fence = fence.group(2)
        else:
            kept.append(line)
    text = "\n".join(kept)
    text = HTML_COMMENT_RE.sub(" ", text)
    text = LIQUID_RE.sub(" ", text)
    text = JEKYLL_ATTR_RE.sub(" ", text)
    text = CODE_SPAN_RE.sub(" ", text)
    text = LINK_RE.sub(r"\2", text)   # keep link text, drop the URL
    text = REF_DEF_RE.sub(" ", text)
    return text


def deaccent(s):
    return "".join(c for c in unicodedata.normalize("NFD", s)
                   if unicodedata.category(c) != "Mn")


def word_pattern(term, ignore_case=False):
    parts = [re.escape(w) for w in term.split()]
    return re.compile(r"(?<!\w)" + r"\s+".join(parts) + r"(?!\w)",
                      re.IGNORECASE if ignore_case else 0)


def target_present(target, text):
    """True if the approved target term occurs, tolerating inflection of the
    last word (accent-insensitive stem of all but its final 3 characters)."""
    if word_pattern(target, ignore_case=True).search(text):
        return True
    words = deaccent(target).split()
    stem = words[-1][: max(4, len(words[-1]) - 3)]
    if len(stem) < 4:
        return False
    parts = [re.escape(w) for w in words[:-1]] + [re.escape(stem) + r"\w*"]
    pat = re.compile(r"(?<!\w)" + r"\s+".join(parts) + r"(?!\w)", re.IGNORECASE)
    return bool(pat.search(deaccent(text)))


def check_file(entries, banned, source_path, translation_path, allow_missing):
    """Return (failures, warnings), each a list of (label, detail)."""
    failures, warnings = [], []
    src = prose(source_path)
    dst = prose(translation_path)

    for m in MISSING_RE.finditer(dst):
        item = (f"[MISSING: {m.group(1).strip()}] placeholder left in translation", "")
        (warnings if allow_missing else failures).append(item)
    # Strip placeholders so the source term inside them isn't also a "leak".
    dst = MISSING_RE.sub(" ", dst)

    for term in banned:
        hits = word_pattern(term, ignore_case=True).findall(dst)
        if hits:
            failures.append((f"Banned term “{term}” in translation",
                             f"{len(hits)} occurrence(s)"))

    for e in entries:
        s_plain, t_plain = deaccent(e.source.lower()), deaccent(e.target.lower())
        if s_plain != t_plain and s_plain not in t_plain:
            hits = word_pattern(e.source, ignore_case=True).findall(dst)
            if hits:
                failures.append((f"Source term “{e.source}” leaked untranslated",
                                 f"{len(hits)} occurrence(s); approved translation is “{e.target}”"))
        if (word_pattern(e.source, ignore_case=True).search(src)
                and not target_present(e.target, dst)):
            warnings.append((f"Approved term “{e.target}” not found",
                             f"source uses “{e.source}” but the translation never uses it"))
        variants = {}
        for m in word_pattern(e.target, ignore_case=True).finditer(dst):
            if m.group(0) != e.target:
                variants[m.group(0)] = variants.get(m.group(0), 0) + 1
        for variant, n in sorted(variants.items()):
            warnings.append((f"Capitalisation of “{e.target}”",
                             f"appears as “{variant}” {n} time(s)"))
        for alt in e.rejected:
            hits = word_pattern(alt).findall(dst)  # case-sensitive, as written
            if hits:
                warnings.append((f"Rejected alternative “{alt}” in translation",
                                 f"{len(hits)} occurrence(s); approved is “{e.target}”"))
    return failures, warnings


def main(argv):
    ap = argparse.ArgumentParser(
        prog="check_glossary.py",
        usage="%(prog)s GLOSSARY.md SOURCE.md TRANSLATION.md [options]\n"
              "       %(prog)s GLOSSARY.md --scan SOURCE_DIR OUTPUT_DIR [options]")
    ap.add_argument("glossary")
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--scan", nargs=2, metavar=("SOURCE_DIR", "OUTPUT_DIR"))
    ap.add_argument("--strict", action="store_true",
                    help="promote warnings to failures")
    ap.add_argument("--allow-missing", action="store_true",
                    help="downgrade [MISSING:] placeholders to warnings")
    args = ap.parse_args(argv[1:])

    try:
        entries, banned = parse_glossary(args.glossary)
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    if not entries:
        print(f"warning: no term entries parsed from {args.glossary}", file=sys.stderr)

    pairs = []
    if args.scan:
        if args.paths:
            ap.print_usage(sys.stderr)
            return 2
        src_dir, out_dir = args.scan
        try:
            names = sorted(os.listdir(out_dir))
        except OSError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        for name in names:
            if name.endswith(".md") and os.path.isfile(os.path.join(src_dir, name)):
                pairs.append((os.path.join(src_dir, name), os.path.join(out_dir, name)))
        if not pairs:
            print(f"error: no .md files in {out_dir} have a matching source in {src_dir}",
                  file=sys.stderr)
            return 2
    elif len(args.paths) == 2:
        pairs.append((args.paths[0], args.paths[1]))
    else:
        ap.print_usage(sys.stderr)
        return 2

    total_fail = total_warn = 0
    for source_path, translation_path in pairs:
        try:
            failures, warnings = check_file(entries, banned, source_path,
                                            translation_path, args.allow_missing)
        except OSError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        if args.strict:
            failures, warnings = failures + warnings, []
        if len(pairs) > 1:
            print(f"== {translation_path}")
        for label, detail in failures:
            print(f"[FAIL] {label}" + (f": {detail}" if detail else ""))
        for label, detail in warnings:
            print(f"[WARN] {label}" + (f": {detail}" if detail else ""))
        total_fail += len(failures)
        total_warn += len(warnings)

    print(f"\n{len(entries)} glossary entries checked against {len(pairs)} file(s): "
          f"{total_fail} failure(s), {total_warn} warning(s)")
    if total_fail:
        print("GLOSSARY VIOLATIONS — fix every [FAIL] above before delivery.")
        return 1
    print("GLOSSARY OK" + (" (warnings above are advisory)" if total_warn else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

Note: `--scan` is declared here (argparse plumbing included) but its behaviour is verified in Task 3; the warning checks are exercised by Task 2's fixture. This task's tests cover parsing, hard failures, `--allow-missing`, and the usage path.

- [ ] **Step 6: Run tests to verify they pass** — `bash tests/run-tests.sh`. Expected: `ALL TESTS PASSED` (tests 1–7).

- [ ] **Step 7: Commit**

```bash
git add .claude/skills/rpg-translation/scripts/check_glossary.py \
        tests/fixture/GLOSSARY.md tests/fixture/translated-glossary-broken.md \
        tests/run-tests.sh docs/superpowers/plans/2026-07-04-harvest-mode-and-glossary-checker.md
git commit -m "Add deterministic glossary checker: parser + hard-failure gates"
```

---

### Task 2: Warning checks + `--strict` verification

**Files:**
- Create: `tests/fixture/translated-glossary-warnings.md`
- Modify: `tests/run-tests.sh`
- Modify: `tests/fixture/README.md`

**Interfaces:**
- Consumes: Task 1's `check_glossary.py` (warning checks and `--strict` are already implemented there; this task pins their behaviour with fixtures — if any warning check misbehaves, fix it in `check_file`/`target_present`).
- Produces: fixture guarantees relied on by Task 3's scan test (a warnings-only file exits 0 without `--strict`).

- [ ] **Step 1: Create the warnings-only fixture** `tests/fixture/translated-glossary-warnings.md` — `translated-good.md` with exactly three planted warnings and zero failures: rejected alternative `Blindaje` (replaces one `Armadura`), lowercase `acción` (capitalisation variant), `Espada` replaced by `Hoja` in the weapon table (approved term absent). Full content:

````markdown
---
title: Fundamentos del Combate
nav_order: 3
parent: Inicio
layout: default
---

# Fundamentos del Combate

Cuando estalla una pelea, cada bando tira `1d20` para la iniciativa. La
Guardiana describe la escena; las jugadoras actúan en el orden que acuerden.

Todos los ataques infligen daño automáticamente: no hay tiradas de ataque.
Tira el dado de tu arma (por ejemplo, 2d6 para un mandoble) y resta el
Blindaje del objetivo.

Este capítulo da por hecho que has leído las [reglas básicas](../core/rules.md).
{: .note}

## Ataque y Daño {#combat}

| Arma | Dado | Notas |
|:-----|:----:|------:|
| Daga | d4 | Ocultable |
| Hoja | d6 | Equipo estándar |
| Mandoble | 2d6 | A dos manos |

## Orden del Turno

1. Declara tu acción.
2. Resuelve el daño:
   - Tira el dado del arma.
   - Resta la Armadura del total.
3. Comprueba la Moral si un bando pierde a la mitad de los suyos.

### Ronda de Ejemplo

<!-- keep this example in sync with the table above -->

```text
Kara attacks with a Sword: d6 roll of 4, minus Armor 1 = 3 damage.
```

Un personaje que queda a 0 de Protección recibe el daño directamente en FUE.
````

- [ ] **Step 2: Add failing tests** — insert into `tests/run-tests.sh` after the block added in Task 1 (still before the final summary `if`):

```bash
GWARN=tests/fixture/translated-glossary-warnings.md

# 8. Warnings-only file: passes by default, each warning named, fails with --strict.
if python3 "$GCHECK" "$GLOS" "$SRC" "$GWARN" > /tmp/gcheck-warn.out 2>&1; then
  note "ok: warnings-only translation passes without --strict"
else
  fail "warnings-only translation was rejected without --strict:"
  cat /tmp/gcheck-warn.out
fi
for expected in "Blindaje" "acción" "Espada"; do
  if grep -q "$expected" /tmp/gcheck-warn.out; then
    note "ok: warning named: $expected"
  else
    fail "warning not named: $expected"
    cat /tmp/gcheck-warn.out
  fi
done
if python3 "$GCHECK" "$GLOS" "$SRC" "$GWARN" --strict > /dev/null 2>&1; then
  fail "--strict did not promote warnings to failures"
else
  note "ok: --strict promotes warnings to failures"
fi

# 9. Good translation is warning-free even under --strict.
if python3 "$GCHECK" "$GLOS" "$SRC" "$GOOD" --strict > /tmp/gcheck-good-strict.out 2>&1; then
  note "ok: good translation passes glossary check with --strict"
else
  fail "good translation has unexpected warnings:"
  cat /tmp/gcheck-good-strict.out
fi
```

- [ ] **Step 3: Run tests** — `bash tests/run-tests.sh`. Expected: `ALL TESTS PASSED` (Task 1 already implemented the warning logic; if any of block 8/9 fails, fix `check_file`/`target_present` until green — do not weaken the fixtures).

- [ ] **Step 4: Document the fixtures** — in `tests/fixture/README.md`, add a short paragraph: `translated-glossary-broken.md` plants three hard glossary failures (leaked "Armor", banned "chequear", a `[MISSING:]` placeholder); `translated-glossary-warnings.md` plants three warnings (rejected "Blindaje", lowercase "acción", missing "Espada") and must stay failure-free. Match the file's existing prose style.

- [ ] **Step 5: Commit**

```bash
git add tests/fixture/translated-glossary-warnings.md tests/fixture/README.md tests/run-tests.sh
git commit -m "Pin glossary-checker warning checks and --strict with fixtures"
```

---

### Task 3: `--scan` mode (retroactive consistency scanner)

**Files:**
- Modify: `tests/run-tests.sh`
- Modify (only if a test fails): `.claude/skills/rpg-translation/scripts/check_glossary.py`

**Interfaces:**
- Consumes: `check_glossary.py GLOSSARY.md --scan SOURCE_DIR OUTPUT_DIR` (pairs every `OUTPUT_DIR/*.md` with a same-named file in `SOURCE_DIR`; per-file `== path` headers; aggregate exit code).
- Produces: the command Task 4 documents in SKILL.md/reference docs as the "after any glossary addition" retroactive scan.

- [ ] **Step 1: Add failing tests** — insert into `tests/run-tests.sh` after Task 2's block:

```bash
# 10. --scan mode pairs output files with sources and aggregates results.
SCAN_OUT=$(mktemp -d)
cp "$GOOD" "$SCAN_OUT/sample-chapter.md"
if python3 "$GCHECK" "$GLOS" --scan tests/fixture/source "$SCAN_OUT" > /tmp/gcheck-scan.out 2>&1; then
  note "ok: --scan accepts a clean output directory"
else
  fail "--scan rejected a clean output directory:"
  cat /tmp/gcheck-scan.out
fi
cp "$GBROKEN" "$SCAN_OUT/sample-chapter.md"
if python3 "$GCHECK" "$GLOS" --scan tests/fixture/source "$SCAN_OUT" > /tmp/gcheck-scan.out 2>&1; then
  fail "--scan accepted a directory containing violations"
else
  note "ok: --scan rejects a directory containing violations"
fi
rm -rf "$SCAN_OUT"
```

- [ ] **Step 2: Run tests** — `bash tests/run-tests.sh`. Expected: `ALL TESTS PASSED` (the `--scan` plumbing shipped in Task 1; fix `main` if either scan test fails).

- [ ] **Step 3: Commit**

```bash
git add tests/run-tests.sh
git commit -m "Cover check_glossary --scan retroactive-consistency mode"
```

---

### Task 4: Wire the glossary gate into the skill (+ `unattended` runs, blocked delivery)

**Files:**
- Modify: `.claude/skills/rpg-translation/SKILL.md`
- Modify: `.claude/skills/rpg-translation/references/glossary-integration.md`
- Modify: `projects/_template/GLOSSARY.md`

**Interfaces:**
- Consumes: the Task 1–3 CLI exactly as implemented (`--allow-missing` for first-pass, bare invocation for revised, `--scan` for retroactive).
- Produces: the `unattended` invocation keyword and the `blocked — awaiting N glossary terms (next harvest)` PROGRESS.md status that Task 5's harvest mode and any batch driver rely on.

All edits below are exact old → new replacements in SKILL.md unless stated otherwise.

- [ ] **Step 1: Intro paragraph — declare the second gate.** Replace:

> Structure correctness is not a judgement call: it is verified by
> `scripts/check_structure.py` (this skill's directory), which compares source and translation
> against every invariant in `references/markdown-preservation.md`. Run it whenever this
> document says so; a translation is never delivered while the checker fails.

with:

> Structure correctness is not a judgement call: it is verified by
> `scripts/check_structure.py` (this skill's directory), which compares source and translation
> against every invariant in `references/markdown-preservation.md`. Glossary compliance is
> likewise gated by `scripts/check_glossary.py`, which verifies approved terms, banned forms,
> and `[MISSING:]` placeholders against the project's GLOSSARY.md. Run each checker whenever
> this document says so; a translation is never delivered while either fails.

- [ ] **Step 2: Invocation — add the `unattended` marker.** After the existing invocation code block (`/rpg-translation projects/bdp/source/combat.md`) and before "Paths the Lead derives from it:", insert:

> An unattended run (headless, cron, or loop driver — no user available to answer
> questions) is marked by appending `unattended`:
>
> ```
> /rpg-translation projects/bdp/source/combat.md unattended
> ```
>
> Unattended runs never stop to ask anything: missing terms are carried as
> `[MISSING: term]` placeholders and, if any survive to delivery, the file ends in
> **blocked delivery** (Phase 5) instead of shipping. Run Harvest Mode first so the
> glossary is already complete.

- [ ] **Step 3: Phase 1 — unattended bypass.** Append a step 8 after step 7 ("If there were no missing terms…"):

> 8. **Unattended runs skip the stop:** do not execute steps 4–6. Save `proposals.md` as
>    usual (the next harvest consumes it), treat every missing term as a late discovery
>    (`[MISSING: term]` during translation), and continue straight to Phase 2.

- [ ] **Step 4: Phase 2 — glossary check after the structure check.** Replace:

> ```
> python3 .claude/skills/rpg-translation/scripts/check_structure.py <source> <workspace>/first-pass.md
> ```
>
> Fix every `[FAIL]` and re-run until it passes. Only then proceed to review.

with:

> ```
> python3 .claude/skills/rpg-translation/scripts/check_structure.py <source> <workspace>/first-pass.md
> ```
>
> Fix every `[FAIL]` and re-run until it passes.
>
> ### Glossary check (mandatory)
>
> ```
> python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md <source> <workspace>/first-pass.md --allow-missing
> ```
>
> `--allow-missing` downgrades `[MISSING: term]` placeholders to warnings — they are
> legitimate until revision. Fix every other `[FAIL]` (leaked source terms, banned forms)
> and re-run until it passes. Only then proceed to review.

- [ ] **Step 5: Phase 3 — narrow item 3 to what scripts can't see.** Replace:

> 3. **GLOSSARY COMPLIANCE (major):** for every glossary term appearing in this file, verify
>    the approved target term is used exactly, including capitalisation. Flag any
>    `[MISSING: term]` placeholders.

with:

> 3. **GLOSSARY COMPLIANCE (major):** the mechanical part is already gated by
>    `check_glossary.py` — spend judgement only on what the script cannot see: correct
>    inflection of approved terms in context, an approved term used for the wrong concept,
>    and glossary-worthy terms the scan missed. Review the checker's `[WARN]` lines and fix
>    or consciously dismiss each one.

- [ ] **Step 6: Phase 3 — late discoveries, unattended branch.** Replace:

> **Late discoveries:** if the translation contains `[MISSING: term]` placeholders, draft
> proposals for them now (same protocol as Phase 1) and present them to the user for a
> mini-approval before revising. Add approved entries to GLOSSARY.md.

with:

> **Late discoveries:** if the translation contains `[MISSING: term]` placeholders, draft
> proposals for them now (same protocol as Phase 1). Interactive session: present them to
> the user for a mini-approval before revising, then add approved entries to GLOSSARY.md.
> Unattended run: no mini-approval — save the proposals to the workspace `proposals.md`
> (they queue for the next harvest), leave the placeholders in place, and expect blocked
> delivery in Phase 5.

- [ ] **Step 7: Phase 4 — re-run both checkers.** Replace steps 4–5:

> 4. **Re-run the structure check** against `revised.md`. Fix and re-run until it passes.
> 5. Re-read each location named in a critical issue and confirm the fix actually landed.

with:

> 4. **Re-run the structure check** against `revised.md`. Fix and re-run until it passes.
> 5. **Re-run the glossary check**, now without `--allow-missing`:
>
>    ```
>    python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md <source> <workspace>/revised.md
>    ```
>
>    Fix every `[FAIL]` and re-run until it passes — with one exception: `[MISSING:]`
>    failures in an unattended run cannot be fixed without approval and route the file to
>    blocked delivery (Phase 5). Read the `[WARN]` lines and fix what judgement agrees with.
> 6. Re-read each location named in a critical issue and confirm the fix actually landed.

- [ ] **Step 8: Phase 5 — delivery precondition + blocked delivery.** Insert as the first line of Phase 5, before step 1:

> Delivery requires both checkers passing on `revised.md`. If the glossary check fails
> only on `[MISSING:]` placeholders in an unattended run, execute **Blocked delivery**
> (below) instead of steps 1–6.

and append after step 6:

> ### Blocked delivery (unattended run, unapproved terms remain)
>
> Do NOT write anything to `output/`. Instead:
>
> 1. Keep the workspace intact — `revised.md` (placeholders included) is the resume point.
> 2. Update `PROGRESS.md`: mark the file `blocked — awaiting N glossary terms (next harvest)`.
> 3. Append a `HISTORY.md` entry naming the queued terms.
> 4. Commit `PROGRESS.md` and `HISTORY.md` in the project repo (message e.g.
>    `Block combat.md on 3 unapproved terms`), following the same commit rules as step 6.
> 5. Report: the file is blocked, which terms are queued, and that after the next harvest
>    re-invoking the skill on the same file resumes from the workspace — replace the
>    placeholders in `revised.md`, re-run both checkers, deliver normally.

- [ ] **Step 9: Document the Banned-terms format.** In `references/glossary-integration.md`, insert a new section between "GLOSSARY.md Entry Format" and "File Register Format":

> ## Banned Terms Section (optional)
>
> A project may add a `## Banned terms` section to GLOSSARY.md listing forms that must
> never appear in the translation regardless of context — regionalisms, calques, register
> violations. `check_glossary.py` treats any hit as a hard failure (rejected alternatives,
> by contrast, only produce warnings). Matching is whole-word and case-insensitive; list
> each inflected form you want banned as its own row.
>
> ```markdown
> ## Banned terms
>
> | Banned form | Reason |
> |---|---|
> | chequear | Latin American regionalism — use *comprobar* |
> ```
>
> After ANY glossary addition or ban, the retroactive consistency scan re-checks every
> already-translated file:
>
> ```
> python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/<slug>/GLOSSARY.md --scan projects/<slug>/source projects/<slug>/output
> ```

- [ ] **Step 10: Template stub.** In `projects/_template/GLOSSARY.md`, append after the category-sections comment:

```markdown
<!-- Optional: hard-banned forms (regionalisms, calques). check_glossary.py fails any
translation containing them. Uncomment to use:
## Banned terms

| Banned form | Reason |
|---|---|
| | |
-->
```

- [ ] **Step 11: Verify** — `bash tests/run-tests.sh` still prints `ALL TESTS PASSED`; then re-read the four Phase transitions in SKILL.md end-to-end and confirm every `check_glossary.py` invocation shown is copy-paste-runnable (correct relative paths, flags matching the Task 1 CLI).

- [ ] **Step 12: Commit**

```bash
git add .claude/skills/rpg-translation/SKILL.md \
        .claude/skills/rpg-translation/references/glossary-integration.md \
        projects/_template/GLOSSARY.md
git commit -m "Gate delivery on check_glossary.py; add unattended runs with blocked delivery"
```

---

### Task 5: Harvest Mode

**Files:**
- Modify: `.claude/skills/rpg-translation/SKILL.md`
- Modify: `.claude/skills/rpg-translation/references/glossary-integration.md`
- Modify: `projects/_template/PROGRESS.md`

**Interfaces:**
- Consumes: Task 4's `unattended` keyword, blocked-delivery status string, and Banned-terms/retroactive-scan documentation.
- Produces: the `/rpg-translation harvest projects/<slug>` invocation that the future batch driver (roadmap #3) will call before per-file runs.

- [ ] **Step 1: Frontmatter description — add harvest triggers.** In SKILL.md's YAML `description:`, replace the final sentence

> Triggers on: 'translate [filename]', 'translate this file', 'run rpg-translation', or any request to translate a game rules Markdown file using the project glossary pipeline."

with:

> Triggers on: 'translate [filename]', 'translate this file', 'run rpg-translation', 'harvest terminology', 'run a glossary harvest', or any request to translate a game rules Markdown file using the project glossary pipeline."

- [ ] **Step 2: Add the Harvest Mode section.** Insert into SKILL.md immediately after the Invocation section (after the "Paths the Lead derives from it" list) and before the `---` preceding Phase 0:

> ## Harvest Mode (terminology for many files in one session)
>
> Harvest mode splits terminology from translation: ALL pending files are scanned and every
> missing term is approved in a single interactive session, so subsequent per-file runs —
> interactive or unattended — find a complete glossary and never stop. Invocation:
>
> ```
> /rpg-translation harvest projects/<slug>
> ```
>
> Scope defaults to every file in `PROGRESS.md` not marked complete (including `blocked`
> files — a harvest is how they get unblocked). The user may instead name explicit files:
> `/rpg-translation harvest projects/<slug> intro.md combat.md`.
>
> 1. **Setup:** run Phase 0 steps 1, 3 and 4 (there is no single source file — instead
>    verify every in-scope source resolves; a missing file stops the run exactly as in
>    Phase 0 step 1). Build the pending list from `PROGRESS.md`. Also collect any queued
>    proposals left in `.translation-work/*/proposals.md` by earlier blocked runs.
> 2. **Scan every pending file** with the Phase 1 detection criteria from
>    `translation-rules.md`. Deduplicate across files; for each missing term record every
>    file it appears in and one representative context quote.
>    *Optional parallel acceleration:* subagents may each scan a disjoint subset of files
>    (same mechanism as Phase 2 chunking); each returns candidate terms with quotes and
>    file lists, and the Lead deduplicates, cross-references GLOSSARY.md, and drafts every
>    proposal itself.
> 3. **Draft one consolidated proposals document** at
>    `projects/<slug>/.translation-work/_harvest/proposals.md`, using the proposal protocol
>    from `references/glossary-integration.md` plus a `**Files:**` line per term. Group
>    related terms by category.
> 4. **Present and STOP** — this is the single approval session for the whole batch.
>    Present in batches of ~20 proposals so each can actually be read; wait for decisions
>    on each batch before presenting the next.
> 5. **Record:** add approved entries to `GLOSSARY.md`; if the project uses a
>    gender-alternation scheme, assign File-register genders for every pending file now;
>    append a `HISTORY.md` entry (`Harvest: N terms approved across M files`); update any
>    `blocked` rows in `PROGRESS.md` back to pending; commit in the project repo
>    (`Harvest N glossary terms`). Then run the retroactive consistency scan
>    (`check_glossary.py --scan`, see `references/glossary-integration.md`) over any
>    already-delivered files and report drift it finds.
> 6. After a harvest, per-file translation runs are expected to be stop-free end to end;
>    genuinely new late discoveries still use `[MISSING: term]` and queue for the next
>    harvest.

- [ ] **Step 3: Harvest proposal format.** In `references/glossary-integration.md`, at the end of the "Proposal Protocol" section, append:

> Harvest-mode proposals (skill's Harvest Mode) use this same format with one addition —
> a `**Files:**` line after **Context** listing every pending file the term appears in,
> e.g. `**Files:** combat.md, equipment.md, magic.md`. One representative context quote
> is enough; do not quote every file.

- [ ] **Step 4: PROGRESS.md template — status vocabulary.** In `projects/_template/PROGRESS.md`, replace the comment `<!-- One row per source file, in the order you plan to translate them. -->` with:

```markdown
<!-- One row per source file, in the order you plan to translate them.
Status values the tooling understands: pending · in progress ·
blocked — awaiting N glossary terms (next harvest) · complete -->
```

- [ ] **Step 5: Verify** — re-read SKILL.md top to bottom once: Invocation → Harvest Mode → Phases 0–5 must be coherent (harvest references Phase 0/1 steps by number — confirm those numbers still match after Task 4's edits). `bash tests/run-tests.sh` → `ALL TESTS PASSED`.

- [ ] **Step 6: Commit**

```bash
git add .claude/skills/rpg-translation/SKILL.md \
        .claude/skills/rpg-translation/references/glossary-integration.md \
        projects/_template/PROGRESS.md
git commit -m "Add harvest mode: batch terminology approval before translation"
```

---

### Task 6: Documentation sync + roadmap tick

**Files:**
- Modify: `README.md`
- Modify: `docs/roadmap.md`

**Interfaces:**
- Consumes: everything landed in Tasks 1–5 (names, paths, and invocations must be quoted exactly as implemented).
- Produces: nothing downstream; this closes the roadmap items.

- [ ] **Step 1: README pipeline table.** In the phase table (~line 17), update the Phase 2 row's description from "…then verified by `check_structure.py` — headings, tables, dice notation, URLs and a dozen other invariants must match the source exactly" to also name the second gate: "…then verified by `check_structure.py` (headings, tables, dice notation, URLs and a dozen other invariants must match the source exactly) and `check_glossary.py` (approved terms used, banned forms absent)".

- [ ] **Step 2: README harvest paragraph.** Immediately after the phase table, insert:

> For batch work, run a **harvest** first: `/rpg-translation harvest projects/<slug>` scans
> every pending file and consolidates all terminology proposals into one approval session,
> filling the glossary up front. After that, per-file translations run without stopping —
> append `unattended` for headless/cron runs; a file that still hits an unapproved term is
> blocked (nothing ships to `output/`) and queued for the next harvest.

- [ ] **Step 3: README structure listing.** Under `.claude/skills/rpg-translation/` (~line 86), after the `check_structure.py` line, add (aligning the comment column with the neighbouring lines):

```
  scripts/check_glossary.py       Deterministic glossary-compliance checker (second ship-gate)
```

- [ ] **Step 4: Tick the roadmap.** In `docs/roadmap.md`, change items 1 and 2 from `- [ ]` to `- [x]`, appending ` — landed 2026-07-05.` (use the actual date of execution) to the end of each item's text. Leave weakness #4's text alone (the `--scan` mode addresses it; the Assessment section is a record, not a checklist).

- [ ] **Step 5: Final verification** — `bash tests/run-tests.sh` → `ALL TESTS PASSED`; `git status` shows only intended files; skim README.md rendered locally for table formatting.

- [ ] **Step 6: Commit**

```bash
git add README.md docs/roadmap.md
git commit -m "Document glossary gate and harvest mode; tick roadmap #1 and #2"
```

Note: `docs/roadmap.md` is currently untracked — this commit adds it to the repo for the first time, which is intended (it's a tooling doc).

---

## Verification (end-to-end)

1. `bash tests/run-tests.sh` → `ALL TESTS PASSED` (structure tests 1–3 untouched, glossary tests 4–10 green).
2. Manual smoke of every documented CLI form, from the repo root:
   - `python3 .claude/skills/rpg-translation/scripts/check_glossary.py tests/fixture/GLOSSARY.md tests/fixture/source/sample-chapter.md tests/fixture/translated-good.md` → `GLOSSARY OK`, exit 0
   - same with `translated-glossary-broken.md` → three `[FAIL]` lines, exit 1
   - same with `translated-glossary-warnings.md` → three `[WARN]` lines, exit 0; add `--strict` → exit 1
   - `--scan tests/fixture/source <tmpdir with translated-good.md copied as sample-chapter.md>` → exit 0
3. Template robustness: `python3 .claude/skills/rpg-translation/scripts/check_glossary.py projects/_template/GLOSSARY.md tests/fixture/source/sample-chapter.md tests/fixture/translated-good.md` must not crash — expect the `no term entries parsed` stderr warning and `GLOSSARY OK` (empty glossary ⇒ nothing to violate).
4. Skill dry-read: follow SKILL.md as if translating `tests/fixture/source/sample-chapter.md` in unattended mode with `Morale` unapproved — the document must route you, without ambiguity, to blocked delivery with `Morale` queued.
5. (Optional, later) Real-world retroactive scan on the BDP repo once cloned: `check_glossary.py projects/bdp/GLOSSARY.md --scan projects/bdp/source projects/bdp/output` — expect warnings (drift finder), treat failures as genuine findings, not tool bugs.

## Execution

Per superpowers, execute task-by-task with either subagent-driven development (fresh subagent per task, review between tasks) or inline executing-plans with checkpoints. Tasks are strictly ordered: 1 → 2 → 3 → 4 → 5 → 6.
