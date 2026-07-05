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
| Saving Throw | Tirada de Salvación | — | fem. sing. | Capitalised: *la Tirada de Salvación* |
| Dice | Dados | — | masc. pl. | no-leak-check — *dice* is everyday Spanish ("says") |

## Banned terms

Forms that must never appear in the translation, whatever the context (regionalisms,
calques). Parsed by `check_glossary.py`; hits are hard failures.

| Banned form | Reason |
|---|---|
| chequear | Latin American regionalism — use *comprobar* |
