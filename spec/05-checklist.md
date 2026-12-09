# Phase 5: Run the checklist

**Input:** `profile.json`, `ledger.json`, `checklist/checklist.yaml`.
**Output:** `workspace/out/status.json` with one entry per checklist item.

## Statuses

| Status | Meaning | Must come with |
|---|---|---|
| `pass` | The condition in `pass_when` is met | `evidence`: at least one entry with `ref` (file path, or URL plus `fetched_on`), `location`, and `quote`, the exact words that meet the condition |
| `fail` | The condition is not met | `action`: what is needed, and who can provide it. Also either `evidence` quoting the passages that show the problem, or `searched` saying which files you looked in and for what |
| `na` | The item's `applies_when` is false for this person | `note`: why |
| `unknown` | You could not determine it | `note`: what you tried, and what would settle it |

## Steps

0. Quotations are exact. Copy the text from the source, then search the source for what you copied. For a scanned document, quote the text as it reads on the page. For a signature, date or letterhead, describe what is on the page and where ("handwritten signature above the printed name, page 2; dated 'March 4, 2026'").

1. Go through `checklist/checklist.yaml` in order. For each item, evaluate `applies_when`, then `pass_when`, using only the profile, the ledger and the files.
2. Items of `kind: presence` are settled by whether a file exists and shows what the item names.
3. Items of `kind: crosscheck` need you to compare two or more sources. Quote both sides in `note` when they differ: "Diploma: 'ZHANG Wei'. Publications: 'W. Zhang', 'Wei Chang'."
4. Items of `kind: attorney` are narrative documents and legal choices. Set `pass` or `fail` on existence and signature only, and add one line per item to `attorney-questions.md`.
5. Finish the ledger: every row is `supported`, `partially_supported`, `unsupported` or `conflict`. A claim is supported only when the cited document states that specific thing. A paper that describes a tool does not support a claim that a named company uses it unless the paper says so.
6. A problem you have found is a `fail`, even when other documents for the same item are missing. If one diploma already shows a different name, the item fails now; do not hold it at `unknown` until the other diploma arrives. Use `unknown` only when nothing on hand shows either a pass or a fail.
7. If any item is `unknown` because of something the user could answer in a sentence, go back to the interview and ask. Leave `unknown` only for things that need a document or an outside party.
8. Run `python3 scripts/check_done.py` and fix what it reports.

## Finished when

`check_done.py` exits 0.
