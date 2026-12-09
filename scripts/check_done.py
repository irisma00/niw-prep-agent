#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""Check that a checklist run is complete. Standard library only.

Usage: python3 scripts/check_done.py [path/to/status.json]

Exits 0 when every checklist item has a valid status with what that status
requires (quoted evidence for a pass; an action plus quoted evidence or a
record of what was searched for a fail; a note for na and unknown), and
nothing under workspace/ is tracked by git. It cannot check that a quotation
really appears in its source; the agent must do that by searching the file. Otherwise prints
what is wrong and exits 1.
"""
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHECKLIST = ROOT / "checklist" / "checklist.yaml"
ALLOWED_TRACKED = {"workspace/README.md", "workspace/inbox/.gitkeep", "workspace/out/.gitkeep"}
VALID = {"pass", "fail", "na", "unknown"}


def checklist_items():
    """Return [(id, group)] by reading the '- id:' and 'group:' lines."""
    items, current = [], None
    for line in CHECKLIST.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^- id:\s*(\S+)", line)
        if m:
            current = [m.group(1), "?"]
            items.append(current)
            continue
        m = re.match(r"^\s+group:\s*(.+?)\s*$", line)
        if m and current:
            current[1] = m.group(1)
    return [tuple(i) for i in items]


def tracked_workspace_files():
    try:
        out = subprocess.run(
            ["git", "ls-files", "workspace"], cwd=ROOT, capture_output=True, text=True, timeout=20
        )
    except (OSError, subprocess.SubprocessError):
        return []
    if out.returncode != 0:
        return []  # not a git repository
    return [f for f in out.stdout.splitlines() if f and f not in ALLOWED_TRACKED]


def main():
    status_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "workspace" / "out" / "status.json"
    problems = []

    items = checklist_items()
    if not items:
        print(f"No items found in {CHECKLIST}")
        return 1
    ids = [i for i, _ in items]
    dupes = [i for i, n in Counter(ids).items() if n > 1]
    if dupes:
        problems.append(f"duplicate checklist ids: {', '.join(dupes)}")

    if not status_path.exists():
        print(f"{status_path} does not exist yet. Run the checklist phase first.")
        return 1
    try:
        status = json.loads(status_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"{status_path} is not valid JSON: {e}")
        return 1
    entries = status.get("items", {})

    for key in ("run_date", "planned_filing_date"):
        if not status.get(key):
            problems.append(f"status.json is missing '{key}'")

    tally = {}
    for item_id, group in items:
        entry = entries.get(item_id)
        if entry is None:
            problems.append(f"{item_id}: no status recorded")
            continue
        s = entry.get("status")
        if s not in VALID:
            problems.append(f"{item_id}: status '{s}' is not one of {sorted(VALID)}")
            continue
        tally.setdefault(group, Counter())[s] += 1
        evidence = entry.get("evidence") or []
        quoted = bool(evidence) and all(
            isinstance(e, dict) and e.get("ref") and str(e.get("quote", "")).strip() for e in evidence
        )
        if s == "pass" and not quoted:
            problems.append(f"{item_id}: pass needs evidence, each entry with a ref and an exact quote")
        if s == "fail":
            action = entry.get("action") or {}
            if not action.get("what") or not action.get("who"):
                problems.append(f"{item_id}: fail without an action (what, who)")
            if not quoted and not str(entry.get("searched", "")).strip():
                problems.append(f"{item_id}: fail needs quoted evidence of the problem, or 'searched' saying what was looked for")
        if s in ("na", "unknown") and not entry.get("note"):
            problems.append(f"{item_id}: {s} without a note")

    extra = sorted(set(entries) - set(ids))
    if extra:
        problems.append(f"status.json has ids not in the checklist: {', '.join(extra)}")

    tracked = tracked_workspace_files()
    if tracked:
        problems.append("files under workspace/ are tracked by git (run: git rm --cached <file>): " + ", ".join(tracked))

    print(f"{'group':<28}{'pass':>6}{'fail':>6}{'na':>6}{'unknown':>9}")
    total = Counter()
    for group in dict.fromkeys(g for _, g in items):
        c = tally.get(group, Counter())
        total.update(c)
        print(f"{group:<28}{c['pass']:>6}{c['fail']:>6}{c['na']:>6}{c['unknown']:>9}")
    print(f"{'total':<28}{total['pass']:>6}{total['fail']:>6}{total['na']:>6}{total['unknown']:>9}")

    if problems:
        print(f"\n{len(problems)} problem(s):")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("\nRun is complete. Items still 'fail' or 'unknown' are listed in the report as to-dos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
