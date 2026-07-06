#!/usr/bin/env bash
# Self-test for the rpg-translation structure checker.
# Run from anywhere: bash tests/run-tests.sh
set -u
cd "$(dirname "$0")/.."

CHECK=.claude/skills/rpg-translation/scripts/check_structure.py
SRC=tests/fixture/source/sample-chapter.md
GOOD=tests/fixture/translated-good.md
BROKEN=tests/fixture/translated-broken.md
fails=0

note() { printf '%s\n' "$*"; }
fail() { note "FAIL: $*"; fails=$((fails + 1)); }

# 1. Faithful translation must pass.
if python3 "$CHECK" "$SRC" "$GOOD" > /tmp/check-good.out 2>&1; then
  note "ok: good translation passes"
else
  fail "good translation was rejected:"
  cat /tmp/check-good.out
fi

# 2. Broken translation must fail, naming each planted violation.
if python3 "$CHECK" "$SRC" "$BROKEN" > /tmp/check-broken.out 2>&1; then
  fail "broken translation was accepted"
else
  note "ok: broken translation rejected"
fi
for expected in "Table 1 dimensions" "Code spans" "Dice notation" "URLs"; do
  if grep -q "$expected" /tmp/check-broken.out; then
    note "ok: report names violation: $expected"
  else
    fail "report does not name violation: $expected"
    cat /tmp/check-broken.out
  fi
done

# 3. Usage error path.
if python3 "$CHECK" only-one-arg.md > /dev/null 2>&1; then
  fail "usage error not reported"
else
  note "ok: usage error exits non-zero"
fi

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

# 11. A correctly-capitalised multi-word target wrapped across a line break must not
# be reported as a capitalisation variant (whitespace-normalised comparison).
WRAP=/tmp/gcheck-wrap.md
cp "$GOOD" "$WRAP"
printf '\nSuperar una Tirada de\nSalvación evita el efecto.\n' >> "$WRAP"
if python3 "$GCHECK" "$GLOS" "$SRC" "$WRAP" --strict > /tmp/gcheck-wrap.out 2>&1; then
  note "ok: line-wrapped multi-word target passes --strict"
else
  fail "line-wrapped multi-word target was rejected under --strict:"
  cat /tmp/gcheck-wrap.out
fi
if grep -q "Tirada" /tmp/gcheck-wrap.out; then
  fail "line-wrapped multi-word target spuriously named as a variant:"
  cat /tmp/gcheck-wrap.out
else
  note "ok: line-wrapped multi-word target not named as a capitalisation variant"
fi
rm -f "$WRAP"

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

# 13b. The marker disables only the leak check for its entry — other checks (here,
# capitalisation) still fire on the same marked entry.
printf 'Al final los dados deciden.\n' >> "$HOMO"
if python3 "$GCHECK" "$GLOS" "$SRC" "$HOMO" > /tmp/gcheck-homo-scope.out 2>&1; then
  note "ok: marked entry still passes (no leak failure) after an unrelated lowercase hit"
else
  fail "marked entry unexpectedly failed after an unrelated lowercase hit:"
  cat /tmp/gcheck-homo-scope.out
fi
if grep -q "dados" /tmp/gcheck-homo-scope.out; then
  note "ok: capitalisation check still fires for the marked entry (dados variant flagged)"
else
  fail "marker incorrectly suppressed the capitalisation check for the same entry:"
  cat /tmp/gcheck-homo-scope.out
fi
rm -f "$HOMO"

NEXT=.claude/skills/rpg-translation/scripts/next_file.py

# next_file.py exits 0/2/3/4, so tests capture rc=$? and compare numbers
# instead of relying on plain if/else truthiness.
next_case() { # next_case "label" expected_rc project_root
  local label=$1 want=$2 dir=$3 rc=0
  NEXT_OUT=$(python3 "$NEXT" "$dir" 2> /tmp/next-err.out) || rc=$?
  if [ "$rc" -eq "$want" ]; then
    note "ok: $label (exit $rc)"
  else
    fail "$label: expected exit $want, got $rc"
    printf '%s\n' "$NEXT_OUT"
    cat /tmp/next-err.out
  fi
}

# 14. Happy path on the fixture project: picks the tracked pending file,
# stdout is exactly one line, the source path.
next_case "fixture project picks sample chapter" 0 tests/fixture
if [ "$NEXT_OUT" = "tests/fixture/source/sample-chapter.md" ]; then
  note "ok: stdout is exactly the picked source path"
else
  fail "unexpected stdout: $NEXT_OUT"
fi

# 15. Table order: first pending row wins.
NDIR=$(mktemp -d)
mkdir "$NDIR/source"
touch "$NDIR/source/a.md" "$NDIR/source/b.md" "$NDIR/source/c.md"
printf '| File | Status |\n|---|---|\n| a.md | pending |\n| b.md | pending |\n' > "$NDIR/PROGRESS.md"
next_case "two pending rows" 0 "$NDIR"
case "$NEXT_OUT" in
  */a.md) note "ok: first pending row picked (a.md)" ;;
  *) fail "expected a.md, got: $NEXT_OUT" ;;
esac

# 16. An in-progress row is resumed before any pending row, wherever it sits.
printf '| File | Status |\n|---|---|\n| a.md | pending |\n| b.md | in progress |\n' > "$NDIR/PROGRESS.md"
next_case "resume in-progress first" 0 "$NDIR"
case "$NEXT_OUT" in
  */b.md) note "ok: in-progress row resumed before earlier pending (b.md)" ;;
  *) fail "expected b.md, got: $NEXT_OUT" ;;
esac

# 17. Status matching is trimmed, case-insensitive, and prefix-based
# (real blocked statuses carry an em-dash suffix).
printf '| File | Status |\n|---|---|\n| a.md | Complete |\n| b.md | blocked — awaiting 3 glossary terms (next harvest) |\n| c.md |   PENDING   |\n' > "$NDIR/PROGRESS.md"
next_case "tolerant status matching" 0 "$NDIR"
case "$NEXT_OUT" in
  */c.md) note "ok: complete/blocked skipped, padded PENDING picked (c.md)" ;;
  *) fail "expected c.md, got: $NEXT_OUT" ;;
esac

# 18. All complete: clean "nothing to do".
printf '| File | Status |\n|---|---|\n| a.md | complete |\n| b.md | complete |\n' > "$NDIR/PROGRESS.md"
next_case "all rows complete" 3 "$NDIR"

# 19. Only blocked rows actionable: distinct exit, message says to harvest.
printf '| File | Status |\n|---|---|\n| a.md | complete |\n| b.md | blocked — awaiting 3 glossary terms (next harvest) |\n' > "$NDIR/PROGRESS.md"
next_case "blocked rows remain" 4 "$NDIR"
if printf '%s' "$NEXT_OUT" | grep -q "harvest $NDIR" && printf '%s' "$NEXT_OUT" | grep -q "b.md"; then
  note "ok: blocked report names the harvest command and the blocked file"
else
  fail "blocked report incomplete: $NEXT_OUT"
fi

# 20. Template placeholder row (empty cells) is not a file: nothing to do.
printf '| File | Status |\n|------|--------|\n| | |\n' > "$NDIR/PROGRESS.md"
next_case "empty template table" 3 "$NDIR"

# 21. Error paths: missing PROGRESS.md; no File table; picked file not on disk.
rm "$NDIR/PROGRESS.md"
next_case "missing PROGRESS.md" 2 "$NDIR"
printf 'no tables here\n' > "$NDIR/PROGRESS.md"
next_case "no File/Status table" 2 "$NDIR"
printf '| File | Status |\n|---|---|\n| ghost.md | pending |\n' > "$NDIR/PROGRESS.md"
next_case "picked file absent from source/" 2 "$NDIR"
if grep -q "ghost.md" /tmp/next-err.out; then
  note "ok: absent-file error names the path"
else
  fail "absent-file error does not name the path:"
  cat /tmp/next-err.out
fi
rm -rf "$NDIR"

if [ "$fails" -eq 0 ]; then
  note "ALL TESTS PASSED"
else
  note "$fails TEST(S) FAILED"
  exit 1
fi
