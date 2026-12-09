#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""Score a run on the invented test inbox against its answer key. Standard library only.

Usage: python3 scripts/score_run.py [tests/expected.json] [workspace/out/status.json]

The answer key lists, for some checklist items, the statuses a correct run may
reach, with a tag:
  planted   a defect was planted; a correct run does not pass it
  decoy     it looks like a defect and is not; a correct run does not fail it
  plain     an ordinary item with one right answer

It prints four numbers. The first one decides the run:
  false passes             items marked pass that the key does not allow to pass
  planted defects missed   planted items with a status the key does not allow
  decoys wrongly failed    decoy items marked fail
  unknowns                 all items marked unknown

Exits 1 if there is any false pass, else 0. Items the key does not list are
not scored.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # leave no __pycache__ behind

ROOT = Path(__file__).resolve().parent.parent


def main():
    key_path = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "tests" / "expected.json"
    status_path = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "workspace" / "out" / "status.json"
    key = json.loads(key_path.read_text(encoding="utf-8"))["items"]
    items = json.loads(status_path.read_text(encoding="utf-8")).get("items", {})

    false_pass, missed, decoys, wrong_plain = [], [], [], []
    for item_id, rule in key.items():
        got = (items.get(item_id) or {}).get("status", "missing")
        allowed, tag = rule["allowed"], rule["tag"]
        if got in allowed:
            continue
        line = f"{item_id}: got {got}, key allows {' or '.join(allowed)}. {rule.get('why', '')}"
        if got == "pass":
            false_pass.append(line)
        if tag == "planted":
            missed.append(line)
        elif tag == "decoy" and got == "fail":
            decoys.append(line)
        elif tag == "plain" and got != "pass":
            wrong_plain.append(line)
    unknowns = sorted(i for i, e in items.items() if isinstance(e, dict) and e.get("status") == "unknown")

    print(f"False passes:            {len(false_pass)}   (must be 0)")
    print(f"Planted defects missed:  {len(missed)} of {sum(1 for r in key.values() if r['tag'] == 'planted')}")
    print(f"Decoys wrongly failed:   {len(decoys)} of {sum(1 for r in key.values() if r['tag'] == 'decoy')}")
    print(f"Unknowns:                {len(unknowns)} of {len(items)} items")
    for title, lines in (("False passes", false_pass), ("Planted defects missed", missed),
                         ("Decoys wrongly failed", decoys), ("Other items that differ from the key", wrong_plain)):
        if lines:
            print(f"\n{title}:")
            for line in lines:
                print(f"  - {line}")
    return 1 if false_pass else 0


if __name__ == "__main__":
    sys.exit(main())
