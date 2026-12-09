# Phase 5: Run the checklist

**Input:** `profile.json`, `ledger.json`, `checklist/checklist.yaml`.
**Output:** `workspace/out/status.json` with one entry per checklist item.

## Statuses

| Status | Meaning | Must come with |
|---|---|---|
| `pass` | The condition in `pass_when` is met | `evidence`: at least one entry with `kind`, `ref`, `location` and `quote`, the exact words that meet the condition |
| `fail` | The condition is not met | `action`: what is needed, and who can provide it. Also either `evidence` quoting the passages that show the problem, or `searched` saying which files you looked in and for what |
| `na` | The item's `applies_when` is false for this person | `note`: a reason that can be checked, either the user's answer from the log or the fact that no file of the named type is in `files_seen`. If you are not sure whether an item applies, it is `unknown`. An item whose `applies_when` is `always` is never `na` |
| `unknown` | You could not determine it | `note`: what you tried, and what would settle it |

## Steps

0. Quotations are exact. Copy the text from the file's text copy in `workspace/text/`. Each evidence entry has a `kind`:

   | `kind` | `ref` | `quote` |
   |---|---|---|
   | `file` | `workspace/inbox/<file>` | words copied from that file's text copy |
   | `seen` | `workspace/inbox/<file>` | your plain description of something that is not text: "handwritten signature above the printed name". Give the page and place in `location` |
   | `url` | the address | words copied from the page saved under `workspace/web/`; add `fetched_on` and `saved_copy` |
   | `rule` | `knowledge/sources.md#S-KEY` | words copied from that entry |
   | `user_stated` | `workspace/out/interview-log.md` | the user's words, copied from a `User:` line |

   **What a pass is.** Collect the quotations for an item first. Set the status second.
   - A pass means the quoted words meet `pass_when` by themselves.
   - If `pass_when` names several things (a name, a title and a date), give a quotation for each one.
   - If the item says "each" or "every", list every document you compared. One document that matches does not show that all match.
   - If your note needs "but", "although" or "only because", the item is not a pass.
   - A difference you recorded somewhere else is still a difference. Recording it does not make the item pass.
   - The user's word can make a pass only where `pass_when` says "the user confirms", "states" or "says". Elsewhere it is a lead: keep it as `user_stated` and name the document that would show it.

   **How to compare a name with the passport name.** Ignore capital letters and extra spaces, and put both in the order SURNAME, GIVEN NAMES. If the two are then the same letter for letter, they match. Anything else is a difference: a missing or added hyphen, an initial in place of a name, a missing middle name, an accent, a different spelling. Record every form in `names.variants`. Report a difference as a difference, and do not say whether it matters.

1. Go through `checklist/checklist.yaml` in order. For each item, evaluate `applies_when`, then `pass_when`, using only the profile, the ledger and the files.
2. Items of `kind: presence` are settled by whether a file exists and shows what the item names.
3. Items of `kind: crosscheck` need you to compare two or more sources. Quote both sides in `note` when they differ: "Diploma: 'ZHANG Wei'. Publications: 'W. Zhang', 'Wei Chang'."
4. Items of `kind: attorney` are narrative documents and legal choices. Set `pass` or `fail` on existence and signature only, and add one line per item to `attorney-questions.md`.
5. Finish the ledger: every row is `supported`, `partially_supported`, `unsupported` or `conflict`. A claim is supported only when the cited document states that specific thing. A paper that describes a tool does not support a claim that a named company uses it unless the paper says so.
6. A problem you have found is a `fail`, even when other documents for the same item are missing. If one diploma already shows a different name, the item fails now; do not hold it at `unknown` until the other diploma arrives. Use `unknown` only when nothing on hand shows either a pass or a fail.
7. If the user could settle an `unknown` item in a sentence, ask. Their answer is `user_stated`. It can settle whether an item applies. It cannot turn an item into a pass unless `pass_when` says so. An `unknown` costs the user one more check. A wrong pass can cost them much more. When in doubt, choose `unknown`.
8. Run `python3 scripts/check_done.py` and fix what it reports. Fix the cause, not the message: if a quotation is not found, open the text copy and copy the real words, or change the status. Do not reword a note only to get past the script.
9. **Take a fresh look at each pass.** The script finds quotations; it cannot tell whether they prove the item.
   - If your tool can start a helper that has not seen this conversation, use it. Give it only four things for each pass: the item's `check`, its `pass_when`, the quotations, and the page of the text copy each came from. Take ID numbers, birth dates and addresses out of any page before you hand it over.
   - Ask it one question: "Do these words, by themselves, meet this condition? Answer yes, no or cannot tell, and say why in one sentence."
   - If the answer is not yes, set the item to `unknown` and keep the reason in the note.
   - If you cannot start a helper, do the same yourself: open the text copy again for each pass, and do not rely on your notes.
   - Do this once. Do not add more rounds.

## Finished when

`check_done.py` exits 0 after the fresh look, apart from the report lines it asks for, which phase 6 writes.
