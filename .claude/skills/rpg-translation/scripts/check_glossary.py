#!/usr/bin/env python3
"""Deterministic glossary-compliance checker for the rpg-translation skill.

Verifies a translated Markdown file against the project's GLOSSARY.md.

FAILURES (block delivery, exit 1):
  - [MISSING: term] placeholders left in the translation (downgraded to
    warnings by --allow-missing, for pre-revision drafts)
  - Source-term leakage: an approved source term appearing untranslated in
    the translation prose (skipped when the approved translation keeps the
    source term, or when the entry's Usage Notes contain the no-leak-check
    marker — for cross-language homographs). Leak reports include context
    excerpts for adjudication.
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
    def __init__(self, source, target, rejected, leak_check=True):
        self.source = source
        self.target = target
        self.rejected = rejected
        self.leak_check = leak_check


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
                    notes = cells[4] if len(cells) >= 5 else ""
                    entries.append(Entry(cells[0], cells[1], rejected,
                                         leak_check="no-leak-check" not in notes))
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


def excerpts(matches, text, limit=2, span=30):
    """Whitespace-collapsed context excerpts around the first `limit` matches."""
    out = []
    for m in matches[:limit]:
        lo, hi = max(0, m.start() - span), min(len(text), m.end() + span)
        out.append("…" + " ".join(text[lo:hi].split()) + "…")
    return out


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
        if e.leak_check and s_plain != t_plain and s_plain not in t_plain:
            hits = list(word_pattern(e.source, ignore_case=True).finditer(dst))
            if hits:
                failures.append((f"Source term “{e.source}” leaked untranslated",
                                 f"{len(hits)} occurrence(s); approved translation is “{e.target}”; " + " · ".join(excerpts(hits, dst))))
        if (word_pattern(e.source, ignore_case=True).search(src)
                and not target_present(e.target, dst)):
            warnings.append((f"Approved term “{e.target}” not found",
                             f"source uses “{e.source}” but the translation never uses it"))
        variants = {}
        for m in word_pattern(e.target, ignore_case=True).finditer(dst):
            normalized = " ".join(m.group(0).split())
            if normalized != e.target:
                variants[normalized] = variants.get(normalized, 0) + 1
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
        if any(label.startswith("Source term") for label, _ in failures):
            print("note: a hit on an ordinary target-language word (a homograph) can be "
                  "exempted per entry — add no-leak-check to its Usage Notes "
                  "(see references/glossary-integration.md)")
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
