# Markdown Preservation Rules — RPG Translation

These rules apply to every translator and reviewer. Violations are CRITICAL issues.

## Jekyll Front Matter

Front matter is the YAML block between `---` delimiters at the top of the file.

- **Preserve ALL keys in the source language** (`title:`, `nav_order:`, `parent:`, `layout:`, `has_children:`, `grand_parent:`, etc.)
- **Translate only the VALUES** of `title:` and `parent:` (and `grand_parent:` if present)
- **Never translate or modify**: `nav_order:`, `layout:`, `has_children:`, `permalink:`, numeric values, boolean values

Example — correct:
```yaml
---
title: Principios Básicos
nav_order: 2
parent: Inicio
layout: default
---
```

## Headings

- Match heading level exactly: `#` → `#`, `##` → `##`, `###` → `###`
- Do not add, remove, or reorder headings
- Preserve anchor IDs if present: `## Combat {#combat}` → `## Combate {#combat}` (translate label, keep ID)

## Inline Formatting

- `**bold**` stays `**bold**` — translate content inside, keep delimiters
- `*italic*` or `_italic_` stays as-is
- `` `code span` `` — **never translate** content inside backticks; copy exactly
- `~~strikethrough~~` — preserve as-is

## Links and References

- `[link text](url)` — translate `link text`, **never modify `url`**
- `[link text](../relative/path.md)` — translate text, preserve path exactly
- `[ref][id]` style links — translate the visible text only
- Image paths `![alt](path)` — translate `alt` text if descriptive, **never modify `path`**

## Code Blocks

- Triple-backtick blocks: **copy exactly**, no translation
- Indented code blocks: **copy exactly**

## Lists

- Ordered lists (`1.`, `2.`, etc.) stay ordered with same numbering scheme
- Unordered lists (`-`, `*`, `+`) stay unordered with the same marker
- Nesting depth must be preserved exactly — do not flatten or add levels
- Do not convert lists to prose or prose to lists

## Tables

- Same number of columns in the same order
- Same number of rows with 1:1 row correspondence
- Column header row preserved (translate header text)
- Alignment markers (`:---`, `:---:`, `---:`) preserved exactly
- Never convert a table to a list or a list to a table

## Stat Blocks

RPG stat blocks are formatted sections with ability scores, weapon entries, or monster stats. They appear as definition lists, tables, or indented blocks. Rules:

- Preserve the format (table stays a table, definition list stays a definition list)
- Translate labels and flavour text; **never translate** dice notation, numeric values, or ability abbreviations
- Preserve: `d4`, `d6`, `d8`, `d10`, `d12`, `d20`, `2d6`, etc. — copy exactly
- Ability abbreviations (`STR`, `DEX`, `WIL`, …): follow the project's `translation-rules.md` — either copy exactly or use the project's translated abbreviations, surfacing the full target-language name on **first use per page** only, in parentheses (BDP example: STR → FUE, first use *Fuerza (FUE)*)

## Jekyll / Just the Docs Special Syntax

- Block attributes: `{: .note}`, `{: .warning}`, `{: .highlight}`, `{: .label}` — **copy exactly**, do not translate class names
- Callout blocks (if used): preserve the opening/closing syntax, translate only the prose content inside
- `{% include %}` or `{% if %}` Liquid tags — **copy exactly**
- HTML comments `<!-- comment -->` — copy exactly
- Bare HTML tags inside Markdown — copy exactly, translate text nodes only

## Paragraph Order and Completeness

- Every source paragraph must have a corresponding translated paragraph
- Paragraph order must be preserved exactly
- Do not merge or split paragraphs
- Do not add paragraphs not in the source

## Verification

Compliance with these rules is verified deterministically — not by re-reading:

```
python3 .claude/skills/rpg-translation/scripts/check_structure.py SOURCE.md TRANSLATION.md
```

The script checks front matter keys and invariant values, heading levels and anchor IDs,
table dimensions and alignment markers, list types and nesting, code blocks and code spans,
dice notation, Jekyll/Liquid syntax, HTML comments, link/image URLs, and per-section
paragraph counts. Any `[FAIL]` is a critical issue — fix and re-run until it passes. These
prose rules remain the specification the script implements; consult them when a failure
needs interpreting.
