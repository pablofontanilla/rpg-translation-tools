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

if [ "$fails" -eq 0 ]; then
  note "ALL TESTS PASSED"
else
  note "$fails TEST(S) FAILED"
  exit 1
fi
