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

if [ "$fails" -eq 0 ]; then
  note "ALL TESTS PASSED"
else
  note "$fails TEST(S) FAILED"
  exit 1
fi
