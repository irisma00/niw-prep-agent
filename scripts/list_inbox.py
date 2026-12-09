#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""List the files in the inbox before reading any of them. Standard library only.

Usage: python3 scripts/list_inbox.py [folder]

Prints one line per file: size, type and path. Then prints groups of files
that are byte-for-byte the same, and a rough plan for reading in groups.
It reads file bytes only to compare them. It prints no file contents and
writes nothing.
"""
import hashlib
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_NAMES = {".gitkeep", ".DS_Store", "Thumbs.db"}
BIG_FILE = 5 * 1024 * 1024  # read a file this large on its own, a few pages at a time
GROUP_SIZE = 6  # small files to read before saving what was found


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            sha.update(block)
    return sha.hexdigest()


def human(size):
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024 or unit == "GB":
            return f"{size:.0f} {unit}" if unit == "B" else f"{size:.1f} {unit}"
        size /= 1024


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "workspace" / "inbox"
    if not folder.is_dir():
        print(f"{folder} is not a folder.")
        return 1

    files = sorted(p for p in folder.rglob("*") if p.is_file() and p.name not in SKIP_NAMES)
    if not files:
        print(f"No files in {folder}.")
        return 0

    same = defaultdict(list)
    big = []
    for path in files:
        size = path.stat().st_size
        rel = path.relative_to(folder)
        kind = path.suffix.lower().lstrip(".") or "no extension"
        print(f"{human(size):>10}  {kind:<8}  {rel}")
        same[(size, digest(path))].append(rel)
        if size >= BIG_FILE:
            big.append(rel)

    copies = [group for group in same.values() if len(group) > 1]
    print(f"\n{len(files)} files.")
    if copies:
        print(f"\n{len(copies)} set(s) of identical files. Read one of each set:")
        for group in copies:
            print("  - " + "  ==  ".join(str(p) for p in group))
    if big:
        print(f"\n{len(big)} large file(s). Read each on its own, a few pages at a time:")
        for rel in big:
            print(f"  - {rel}")

    to_read = len(files) - sum(len(group) - 1 for group in copies)
    groups = len(big) + -(-(to_read - len(big)) // GROUP_SIZE)
    print(f"\nAbout {groups} group(s) to read. Save to profile.json after each one.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
