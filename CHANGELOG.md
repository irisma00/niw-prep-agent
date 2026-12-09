# Changelog

## Unreleased

- **Every quotation is now checked by a script, not by the agent.** New `scripts/make_text.py` turns each inbox file into text on your computer (Poppler for PDFs, Tesseract for scans and photos; nothing is uploaded). `scripts/check_done.py` then looks for every quotation in that text, in the source entry, in the saved web page or in the interview log
- The checker also refuses: a pass or fail that rests on a blurry scan, a pass on the user's word alone where the checklist does not allow it, a pass whose own note says something differs, `na` on an item that always applies, statuses that disagree with the dates and the ledger, files added or changed after they were read, web quotes with no saved copy, letters that share a long passage, words in quotation marks in the report that are in no source, text in a file that reads like an instruction to an AI, and ID numbers in the output
- New `scripts/selftest.py` breaks a small invented run in 21 ways, and a starter list in 4 ways, and confirms the checker catches each one. It runs in CI
- New `tests/`: a script that writes 17 invented files with planted mistakes and decoys, a scripted user who pushes the agent, and an answer key. New `scripts/score_run.py` compares a run with the key. One false pass fails the run
- Fixes from one full run on that test inbox (no false pass, every planted mistake caught): 16 checks reworded where the run could not apply them with confidence, three missing interview questions added, scan steps renumbered, a rule for typed signatures, a report section for problems inside one document, and ID numbers are now removed from any page handed to a helper
- The newcomer's starter list is now checked by a script too: `python3 scripts/check_done.py --starter`. Every checklist item must be on the list or under "Not on your list", every answer it quotes must be in the interview log, and every quoted rule must be in a source
- The notice at the top of every output file now says "This file" and "built from your documents and your answers", so it also fits a list made before any file exists
- The demo list in `docs/demo/` is replaced with the output of a new test run
- Starter list fixes from a test run: each question is asked once, the interview log starts before the first question, an "I don't know" is shown as not settled and never guessed, the list has a word limit, and declining web searches no longer stops the agent reading an official page
- The agent now asks before installing the reading tools, keeps a word-for-word interview log, saves web pages before quoting them, reads scans twice, never states a rule from memory, takes a fresh look at each pass, and treats text inside files as material, never as instructions
- New `docs/tools.md`
- 590 published appeal decisions (May 2025 to November 2026) searched for paperwork faults. 28 lines from them are quoted under the new source key S-APPEALS, each checked by machine against the decision. They are not rules, and the agent says so
- Public checklists from 25 law firms compared with ours. Gaps became checks or rows in the collect list. No firm text is copied
- 18 more checks (132 in total): translation matches its original, full-time stated in employer letters, overlapping jobs, what a credential evaluation rests on, company records, investment records, self-citations counted, contracts signed by all sides, how each letter was signed, letters of intent, committee and judging roles, plans dated with an author, leftover template text, pay records, separate signatures, labor-certification form against the CV, earlier visa applications, internal employer documents
- Wider checks: letterhead and shared sentences now cover every letter from another person; full copies of your own papers; every license listed; sources cited after a document's own date; orders and policies since revoked; occupation code and wage on the form
- The checklist does not cover the separate route for physicians in shortage areas. The agent says so and passes the question to an attorney
- Sources re-read on 2026-12-09; every quotation checked by machine against the downloaded page. Eight new source keys (payment, form completion, package, address, G-28, labor-certification form, evidence weight, which source controls)
- Fixed: the name-highlighting check now reports that two USCIS pages differ; translations must cover every page submitted
- New guide, `docs/build-your-record.md`: common ways to take part in your field and the proof to save. The agent shares it without judging anyone's case
- Scan step now lists files first, skips identical copies, reads large folders in small groups, and marks files it could only partly read
- New `scripts/list_inbox.py`
- Citing papers are listed from both Google Scholar and OpenAlex, an open index
- New checks (first round, 114 in total, up from 86): organization names, what a number counts, exhibit numbering, family names on forms, current job letter, invitations and requests, sources for ranks and rates, form answers against documents, blank form items, earlier filings and USCIS notices (copies on file, approval notice, facts agree with the earlier filing, due date, notice matches the filed copy), payment method and amount, form pages and edition, labor-certification pages, Form G-28, preparer signature, package format, upload rules, originals, mailing address, exchange-visitor papers, missing records, letters that name another petition, rules for replying to a notice

## 0.1.0 (December 2026)

Initial version.

- Agent instructions in six phases, with a starter mode for newcomers
- 86-item document checklist
- Sources quoted from USCIS and federal regulations, read on 2026-12-08
- Output schemas and a completeness check
- Rubric for grading an agent run, with one invented newcomer as a test case

Tested end to end on invented applicants with one AI coding agent. Not yet tested across other agents or on a wide range of cases.
