#!/usr/bin/env python3
"""Batch driver picker for the rpg-translation skill.

Reads PROJECT_ROOT/PROGRESS.md, finds the first table whose first header
cell contains "File", and picks the next file to translate:

  1. the first row whose status starts with "in progress" (an interrupted
     run — the pipeline resumes it from its .translation-work/ workspace),
  2. otherwise the first row whose status starts with "pending",

in table order. Rows whose status starts with "blocked" or "complete" are
skipped; a named file with any other status is warned about on stderr and
skipped. Status matching is whitespace-normalised and case-insensitive.

This script only reads PROGRESS.md — the pipeline's Phase 5 / blocked
delivery own all writes to it.

Usage:
    next_file.py PROJECT_ROOT        (e.g. next_file.py projects/bdp)

Exit status:
    0 = file picked; stdout is exactly one line, the source path
        PROJECT_ROOT/source/<file> (notes go to stderr)
    3 = nothing to do: no pending or in-progress rows and none blocked
    4 = only blocked rows remain — run a harvest to unblock them
    2 = usage error, missing/unparseable PROGRESS.md, or picked file
        absent on disk
Stdlib only — no dependencies.
"""

import os
import re
import sys

TABLE_DELIM_RE = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")


def table_cells(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return line.split("|")


def strip_markup(cell):
    return cell.replace("**", "").replace("*", "").strip()


def norm_status(status):
    return " ".join(strip_markup(status).lower().split())


def parse_progress(path):
    """Return (filename, status) rows from the first table whose first
    header cell contains 'file'. Rows with an empty filename cell (the
    template placeholder) are dropped. Returns None if no such table."""
    with open(path, encoding="utf-8") as f:
        lines = f.read().split("\n")
    for i in range(len(lines) - 1):
        if "|" not in lines[i] or not TABLE_DELIM_RE.match(lines[i + 1]):
            continue
        header = [strip_markup(c).lower() for c in table_cells(lines[i])]
        if not header or "file" not in header[0]:
            continue
        rows = []
        j = i + 2
        while j < len(lines) and "|" in lines[j] and lines[j].strip():
            cells = [strip_markup(c) for c in table_cells(lines[j])]
            if cells and cells[0]:
                rows.append((cells[0], cells[1] if len(cells) > 1 else ""))
            j += 1
        return rows
    return None


def main(argv):
    if len(argv) != 1:
        print("usage: next_file.py PROJECT_ROOT", file=sys.stderr)
        return 2
    root = argv[0].rstrip("/")
    progress = os.path.join(root, "PROGRESS.md")
    if not os.path.isfile(progress):
        print(f"error: {progress} not found — is the project cloned?",
              file=sys.stderr)
        return 2
    rows = parse_progress(progress)
    if rows is None:
        print(f"error: no File/Status table found in {progress}",
              file=sys.stderr)
        return 2

    picked = None
    blocked = []
    for filename, status in rows:
        s = norm_status(status)
        if s.startswith("in progress"):
            picked = (filename, "resuming in-progress file")
            break
        if s.startswith("blocked"):
            blocked.append(filename)
        elif not (s.startswith("pending") or s.startswith("complete")):
            print(f"warning: skipping {filename!r} — unrecognised status "
                  f"{status!r}", file=sys.stderr)
    if picked is None:
        for filename, status in rows:
            if norm_status(status).startswith("pending"):
                picked = (filename, "picking first pending file")
                break

    if picked is None:
        if blocked:
            print(f"ONLY BLOCKED FILES REMAIN — run /rpg-translation harvest "
                  f"{root} to approve their terms, then retry:")
            for filename in blocked:
                print(f"  - {filename}")
            return 4
        print(f"NOTHING TO DO — no pending or in-progress files in {progress}")
        return 3

    filename, why = picked
    source = os.path.join(root, "source", filename)
    if not os.path.isfile(source):
        print(f"error: {source} is listed in {progress} but not on disk — "
              f"source/ is likely a symlink to an uncloned repo; "
              f"see README Setup", file=sys.stderr)
        return 2
    remaining = sum(1 for _, st in rows
                    if norm_status(st).startswith(("pending", "in progress")))
    print(f"{why}; {remaining - 1} more actionable file(s) remain after this",
          file=sys.stderr)
    print(source)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
