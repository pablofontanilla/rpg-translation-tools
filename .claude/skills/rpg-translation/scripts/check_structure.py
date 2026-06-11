#!/usr/bin/env python3
"""Deterministic structure checker for the rpg-translation skill.

Compares a source Markdown file against its translation and verifies that
every structural invariant from references/markdown-preservation.md holds:

  - Front matter: same keys in the same order; values of nav_order, layout,
    has_children and permalink unchanged
  - Headings: same count and level sequence; anchor IDs ({#id}) preserved
  - Tables: same count; per-table row/column counts and alignment markers
  - Lists: same sequence of items (type, marker, nesting depth)
  - Fenced code blocks: copied verbatim, in order
  - Code spans: identical multiset (content inside backticks never translated)
  - Dice notation (d6, 2d20, ...): identical multiset
  - Jekyll attributes ({: .note}), Liquid tags, HTML comments: identical multiset
  - Link and image URLs: identical multiset (link text may change, targets may not)
  - Paragraphs: same count per section

Usage:
    check_structure.py SOURCE.md TRANSLATION.md

Exit status: 0 if all checks pass, 1 if any check fails, 2 on usage error.
Stdlib only — no dependencies.
"""

import re
import sys
from collections import Counter

FRONT_MATTER_INVARIANT_KEYS = ("nav_order", "layout", "has_children", "permalink")

HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*$")
ANCHOR_RE = re.compile(r"\{#([^}]+)\}\s*$")
LIST_ITEM_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+\S")
TABLE_ROW_RE = re.compile(r"^\s*\|?.*\|.*$")
TABLE_DELIM_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})(.*)$")
CODE_SPAN_RE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
DICE_RE = re.compile(r"\b(\d*[dD]\d+)\b")
JEKYLL_ATTR_RE = re.compile(r"\{:\s*[^}]*\}")
LIQUID_RE = re.compile(r"\{%.*?%\}|\{\{.*?\}\}")
HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
URL_RE = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]*>|[^)\s]+)(?:\s+\"[^\"]*\")?\s*\)")
REF_DEF_RE = re.compile(r"^\s*\[[^\]]+\]:\s+(\S+)")


class Profile:
    """Structural inventory of one Markdown file."""

    def __init__(self):
        self.front_matter_keys = []     # keys in order
        self.front_matter = {}          # key -> raw value
        self.headings = []              # (level, anchor_or_None, text)
        self.tables = []                # (rows_excl_delim, cols, alignments)
        self.list_items = []            # (depth, kind, marker)
        self.code_blocks = []           # verbatim block content incl. info string
        self.code_spans = Counter()
        self.dice = Counter()
        self.jekyll_attrs = Counter()
        self.liquid = Counter()
        self.html_comments = Counter()
        self.urls = Counter()
        self.section_paragraphs = []    # (heading_label, paragraph_count)


def split_front_matter(lines):
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return lines[1:i], lines[i + 1:]
    return [], lines


def alignment(cell):
    cell = cell.strip()
    left, right = cell.startswith(":"), cell.endswith(":")
    if left and right:
        return "center"
    if right:
        return "right"
    if left:
        return "left"
    return "default"


def table_cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return line.split("|")


def parse(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    p = Profile()
    fm_lines, body = split_front_matter(text.split("\n"))

    for line in fm_lines:
        m = re.match(r"^(\S[^:]*):\s*(.*)$", line)
        if m:
            key = m.group(1).strip()
            p.front_matter_keys.append(key)
            p.front_matter[key] = m.group(2).strip()

    # First pass: strip fenced code blocks (recording them verbatim) so that
    # nothing inside a fence is parsed as a heading, table, or list.
    prose = []          # (lineno, line) pairs outside code fences
    in_fence = None     # (fence_string, indent) while inside a block
    block = []
    for line in body:
        fence = FENCE_RE.match(line)
        if in_fence:
            block.append(line)
            if fence and fence.group(2)[0] == in_fence[0] and len(fence.group(2)) >= len(in_fence) and not fence.group(3).strip():
                p.code_blocks.append("\n".join(block))
                in_fence = None
                block = []
        elif fence:
            in_fence = fence.group(2)
            block = [line]
        else:
            prose.append(line)
    if in_fence:  # unterminated fence — keep what we saw
        p.code_blocks.append("\n".join(block))

    prose_text = "\n".join(prose)
    for cs in CODE_SPAN_RE.finditer(prose_text):
        p.code_spans[cs.group(2)] += 1
    # Dice, attributes, Liquid, comments, and URLs are counted on prose only;
    # fenced blocks are already compared verbatim as wholes.
    spanless = CODE_SPAN_RE.sub(" ", prose_text)
    p.dice.update(DICE_RE.findall(spanless))
    p.jekyll_attrs.update(JEKYLL_ATTR_RE.findall(prose_text))
    p.liquid.update(LIQUID_RE.findall(prose_text))
    p.html_comments.update(HTML_COMMENT_RE.findall(prose_text))
    for m in URL_RE.finditer(spanless):
        p.urls[m.group(1)] += 1
    for line in prose:
        m = REF_DEF_RE.match(line)
        if m:
            p.urls[m.group(1)] += 1

    # Second pass over prose lines: headings, tables, lists, paragraphs.
    section_label = "(before first heading)"
    para_count = 0
    in_para = False
    i = 0
    while i < len(prose):
        line = prose[i]
        h = HEADING_RE.match(line)
        if h:
            p.section_paragraphs.append((section_label, para_count))
            level, text = len(h.group(1)), h.group(2)
            a = ANCHOR_RE.search(text)
            anchor = a.group(1) if a else None
            label = ANCHOR_RE.sub("", text).strip()
            p.headings.append((level, anchor, label))
            section_label = "#" * level + " " + label
            para_count = 0
            in_para = False
            i += 1
            continue
        # Table: a |-row whose next line is a delimiter row
        if (TABLE_ROW_RE.match(line) and "|" in line and i + 1 < len(prose)
                and TABLE_DELIM_RE.match(prose[i + 1])):
            cols = len(table_cells(prose[i + 1]))
            aligns = tuple(alignment(c) for c in table_cells(prose[i + 1]))
            rows = 1  # header
            j = i + 2
            while j < len(prose) and "|" in prose[j] and TABLE_ROW_RE.match(prose[j]) and prose[j].strip():
                rows += 1
                j += 1
            p.tables.append((rows, cols, aligns))
            in_para = False
            i = j
            continue
        li = LIST_ITEM_RE.match(line)
        if li:
            indent = len(li.group(1).expandtabs(4))
            marker = li.group(2)
            kind = "ordered" if marker[0].isdigit() else "unordered"
            # Normalise ordered markers to their separator; keep ul marker char
            marker_kind = marker[-1] if kind == "ordered" else marker
            p.list_items.append((indent, kind, marker_kind))
            in_para = False
            i += 1
            continue
        if line.strip():
            if not in_para:
                para_count += 1
                in_para = True
        else:
            in_para = False
        i += 1
    p.section_paragraphs.append((section_label, para_count))
    return p


class Report:
    def __init__(self):
        self.failures = []
        self.passes = []

    def check(self, ok, label, detail=""):
        if ok:
            self.passes.append(label)
        else:
            self.failures.append((label, detail))

    def multiset(self, label, src, dst):
        if src == dst:
            self.passes.append(label)
            return
        missing = list((src - dst).elements())
        extra = list((dst - src).elements())
        parts = []
        if missing:
            parts.append("missing from translation: " + ", ".join(repr(x) for x in missing[:10]))
        if extra:
            parts.append("extra in translation: " + ", ".join(repr(x) for x in extra[:10]))
        self.failures.append((label, "; ".join(parts)))


def compare(src, dst):
    r = Report()

    r.check(src.front_matter_keys == dst.front_matter_keys, "Front matter keys",
            f"source {src.front_matter_keys} vs translation {dst.front_matter_keys}")
    for key in FRONT_MATTER_INVARIANT_KEYS:
        if key in src.front_matter:
            r.check(src.front_matter.get(key) == dst.front_matter.get(key),
                    f"Front matter `{key}` unchanged",
                    f"source {src.front_matter.get(key)!r} vs translation {dst.front_matter.get(key)!r}")

    src_levels = [h[0] for h in src.headings]
    dst_levels = [h[0] for h in dst.headings]
    r.check(src_levels == dst_levels, "Heading count and level sequence",
            f"source {len(src_levels)} headings (levels {src_levels}) vs "
            f"translation {len(dst_levels)} (levels {dst_levels})")
    src_anchors = [h[1] for h in src.headings]
    dst_anchors = [h[1] for h in dst.headings]
    if src_levels == dst_levels:
        r.check(src_anchors == dst_anchors, "Heading anchor IDs preserved",
                f"source {src_anchors} vs translation {dst_anchors}")

    r.check(len(src.tables) == len(dst.tables), "Table count",
            f"source has {len(src.tables)} tables, translation has {len(dst.tables)}")
    for n, (s, d) in enumerate(zip(src.tables, dst.tables), 1):
        r.check(s[0] == d[0] and s[1] == d[1], f"Table {n} dimensions",
                f"source {s[0]}x{s[1]}, translation {d[0]}x{d[1]}")
        r.check(s[2] == d[2], f"Table {n} alignment markers",
                f"source {s[2]}, translation {d[2]}")

    r.check(src.list_items == dst.list_items, "List items (type, marker, nesting)",
            f"source {len(src.list_items)} items {src.list_items} vs "
            f"translation {len(dst.list_items)} items {dst.list_items}")

    r.check(len(src.code_blocks) == len(dst.code_blocks), "Code block count",
            f"source {len(src.code_blocks)}, translation {len(dst.code_blocks)}")
    for n, (s, d) in enumerate(zip(src.code_blocks, dst.code_blocks), 1):
        r.check(s == d, f"Code block {n} copied verbatim",
                f"source:\n{s}\n--- translation:\n{d}")

    r.multiset("Code spans copied verbatim", src.code_spans, dst.code_spans)
    r.multiset("Dice notation unchanged", src.dice, dst.dice)
    r.multiset("Jekyll attributes unchanged", src.jekyll_attrs, dst.jekyll_attrs)
    r.multiset("Liquid tags unchanged", src.liquid, dst.liquid)
    r.multiset("HTML comments unchanged", src.html_comments, dst.html_comments)
    r.multiset("Link/image URLs unchanged", src.urls, dst.urls)

    src_paras = [c for _, c in src.section_paragraphs]
    dst_paras = [c for _, c in dst.section_paragraphs]
    if len(src_paras) == len(dst_paras):
        for (s_label, s_count), (d_label, d_count) in zip(src.section_paragraphs, dst.section_paragraphs):
            r.check(s_count == d_count, f"Paragraph count in section “{s_label}”",
                    f"source has {s_count}, translation (“{d_label}”) has {d_count}")
    # Section count mismatch is already reported by the heading check.
    return r


def main(argv):
    if len(argv) != 3:
        print(__doc__.strip().split("\n")[0])
        print("usage: check_structure.py SOURCE.md TRANSLATION.md", file=sys.stderr)
        return 2
    try:
        src = parse(argv[1])
        dst = parse(argv[2])
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    r = compare(src, dst)
    for label, detail in r.failures:
        print(f"[FAIL] {label}: {detail}")
    print(f"\n{len(r.passes)} checks passed, {len(r.failures)} failed "
          f"({argv[1]} vs {argv[2]})")
    if r.failures:
        print("STRUCTURE MISMATCH — fix every [FAIL] above before delivery.")
        return 1
    print("STRUCTURE OK")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
