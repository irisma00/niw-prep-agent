# Changelog

## Unreleased

- Scan step now lists files first, skips identical copies, reads large folders in small groups, and marks files it could only partly read
- New `scripts/list_inbox.py`
- Citing papers are listed from both Google Scholar and OpenAlex, an open index
- Fourteen new checks (100 in total): organization names, what a number counts, exhibit numbering, family names on forms, current job letter, invitations and requests, sources for ranks and rates, form answers against documents, blank form items, earlier filings and USCIS notices (copies on file, approval notice, facts agree with the earlier filing, due date, notice matches the filed copy)

## 0.1.0 (December 2026)

Initial version.

- Agent instructions in six phases, with a starter mode for newcomers
- 86-item document checklist
- Sources quoted from USCIS and federal regulations, read on 2026-12-08
- Output schemas and a completeness check
- Rubric for grading an agent run, with one invented newcomer as a test case

Tested end to end on invented applicants with one AI coding agent. Not yet tested across other agents or on a wide range of cases.
