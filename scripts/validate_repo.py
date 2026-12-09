#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""Check that the repository is internally consistent. Standard library only.

Usage: python3 scripts/validate_repo.py

Run this before opening a pull request. It checks that:
  - every checklist item has the nine required fields and a unique id
  - every `source:` key is defined in knowledge/sources.md
  - every checklist id mentioned in the docs and specs exists
  - the JSON schemas parse
  - links between Markdown files point at files that exist
  - the check count and the 'rules read' date in README.md are current
  - nothing under workspace/ is tracked by git, apart from the placeholders
"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["id", "group", "kind", "check", "applies_when", "pass_when", "verify", "on_fail", "source"]
KINDS = {"presence", "crosscheck", "attorney"}
ALLOWED_TRACKED = {"workspace/README.md", "workspace/inbox/.gitkeep", "workspace/out/.gitkeep"}
ID_PATTERN = re.compile(r"\b(?:ID|ED|FN|PB|US|RC|SV|NR|FM|PK|EF)-\d{2}\b")


def parse_checklist(path):
    """Parse the flat checklist format: '- id: X' followed by '  key: value' lines."""
    items, current = [], None
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = re.match(r"^- id:\s*(.+?)\s*$", line)
        if match:
            current = {"id": match.group(1), "_line": number}
            items.append(current)
            continue
        match = re.match(r"^  ([a-z_]+):\s*(.*)$", line)
        if match and current is not None:
            current[match.group(1)] = match.group(2)
        else:
            raise SystemExit(f"checklist.yaml line {number}: cannot parse: {line!r}")
    return items


def main():
    problems = []

    items = parse_checklist(ROOT / "checklist" / "checklist.yaml")
    ids = [item["id"] for item in items]
    for item_id in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"checklist: duplicate id {item_id}")
    sources = set(re.findall(r"^## (S-[A-Z0-9-]+):", (ROOT / "knowledge" / "sources.md").read_text(encoding="utf-8"), re.M))
    for item in items:
        where = f"checklist {item['id']} (line {item['_line']})"
        keys = [k for k in item if not k.startswith("_")]
        if keys != FIELDS:
            problems.append(f"{where}: fields must be exactly {FIELDS}, in that order; found {keys}")
            continue
        if not all(item[k].strip() for k in FIELDS):
            problems.append(f"{where}: empty field")
        if item["kind"] not in KINDS:
            problems.append(f"{where}: kind must be one of {sorted(KINDS)}")
        if item["source"] != "practice" and item["source"] not in sources:
            problems.append(f"{where}: source {item['source']} is not defined in knowledge/sources.md")
        if not ID_PATTERN.fullmatch(item["id"]):
            problems.append(f"{where}: id does not match the XX-00 pattern")

    known = set(ids)
    checker = (ROOT / "scripts" / "check_done.py").read_text(encoding="utf-8")
    for item_id in sorted(set(re.findall(r'"((?:ID|ED|FN|PB|US|RC|SV|NR|FM|PK|EF)-\d{2})"', checker)) - known):
        problems.append(f"scripts/check_done.py names {item_id}, which is not in the checklist")
    markdown = [p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "workspace" not in p.parts[len(ROOT.parts):-1]]
    for path in markdown:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        for item_id in sorted(set(ID_PATTERN.findall(text)) - known):
            problems.append(f"{rel}: mentions {item_id}, which is not in the checklist")
        for target in re.findall(r"\]\((?!https?://|#|mailto:)([^)#\s]+)(?:#[^)]*)?\)", text):
            if not (path.parent / target).exists():
                problems.append(f"{rel}: link to {target} does not resolve")

    for path in sorted((ROOT / "schemas").glob("*.json")):
        try:
            json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems.append(f"{path.relative_to(ROOT)}: not valid JSON ({error})")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for count in re.findall(r"(\d+) (?:yes/no|checks)\b|badge/checks-(\d+)-", readme):
        count = count[0] or count[1]
        if int(count) != len(items):
            problems.append(f"README.md says {count} checks; the checklist has {len(items)}")
    read_on = re.search(r"read on the official page on \*\*(\d{4})-(\d{2})-\d{2}\*\*", (ROOT / "knowledge" / "sources.md").read_text(encoding="utf-8"))
    badge = re.search(r"badge/rules%20read-([A-Za-z]{3})%20(\d{4})-", readme)
    months = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    if read_on and badge and (badge.group(2), badge.group(1)) != (read_on.group(1), months[int(read_on.group(2)) - 1]):
        problems.append("README.md 'rules read' badge does not match the date in knowledge/sources.md")

    try:
        tracked = subprocess.run(["git", "ls-files", "workspace"], cwd=ROOT, capture_output=True, text=True, timeout=20)
        if tracked.returncode == 0:
            for name in tracked.stdout.splitlines():
                if name and name not in ALLOWED_TRACKED:
                    problems.append(f"{name} is tracked by git; applicant data must never be committed")
    except (OSError, subprocess.SubprocessError):
        pass

    print(f"{len(items)} checklist items, {len(sources)} source keys, {len(markdown)} Markdown files checked")
    if problems:
        print(f"\n{len(problems)} problem(s):")
        for problem in problems:
            print(f"  - {problem}")
        return 1
    print("Repository is consistent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
