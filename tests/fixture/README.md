# Test Fixture

A miniature EN→ES translation project used two ways:

1. **Checker self-test.** `tests/run-tests.sh` runs
   `.claude/skills/rpg-translation/scripts/check_structure.py` against two prepared
   translations of `source/sample-chapter.md`:
   - `translated-good.md` — structure-faithful; the checker must pass it.
   - `translated-broken.md` — plants four violations (dropped table row, translated code
     span, changed dice value, modified URL); the checker must fail and name each one.

   The same suite also runs `.claude/skills/rpg-translation/scripts/check_glossary.py` against
   the glossary fixtures:
   - `translated-glossary-broken.md` — plants three hard glossary failures (leaked "Armor",
     banned "chequear", a `[MISSING:]` placeholder); the checker must fail and name each one.
   - `translated-glossary-warnings.md` — plants three warnings (rejected "Blindaje", lowercase
     "acción", missing "Espada") and must stay failure-free without `--strict`; with `--strict`
     warnings are promoted to failures.

2. **Skill smoke test.** To validate the `rpg-translation` skill works in your setup
   without cloning a real project, run it against the fixture:

   ```
   /rpg-translation tests/fixture/source/sample-chapter.md
   ```

   The fixture's `translation-rules.md` and `GLOSSARY.md` are real (if minimal), and the
   source deliberately contains unglossed terms (Morale, Hit Protection) so the proposal
   and approval phases get exercised. Output lands in `tests/fixture/output/` — it is
   gitignored; delete it freely.

The source chapter exercises every structural feature the checker verifies: front matter,
H1–H3 headings (one with an anchor ID), a table with mixed alignment, ordered and nested
unordered lists, a code span, a fenced code block, dice notation, a Jekyll `{: .note}`
attribute, a relative link, and an HTML comment.
