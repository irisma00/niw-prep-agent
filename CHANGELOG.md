# Changelog

## Unreleased

- Sources re-read on 2026-12-09; every quotation checked by machine against the downloaded page. Eight new source keys (payment, form completion, package, address, G-28, labor-certification form, evidence weight, which source controls)
- Fixed: the name-highlighting check now reports that two USCIS pages differ; translations must cover every page submitted
- New guide, `docs/build-your-record.md`: common ways to take part in your field and the proof to save. The agent shares it without judging anyone's case
- Scan step now lists files first, skips identical copies, reads large folders in small groups, and marks files it could only partly read
- New `scripts/list_inbox.py`
- Citing papers are listed from both Google Scholar and OpenAlex, an open index
- New checks (114 in total, up from 86): organization names, what a number counts, exhibit numbering, family names on forms, current job letter, invitations and requests, sources for ranks and rates, form answers against documents, blank form items, earlier filings and USCIS notices (copies on file, approval notice, facts agree with the earlier filing, due date, notice matches the filed copy), payment method and amount, form pages and edition, labor-certification pages, Form G-28, preparer signature, package format, upload rules, originals, mailing address, exchange-visitor papers, missing records, letters that name another petition, rules for replying to a notice

## 0.1.0 (December 2026)

Initial version.

- Agent instructions in six phases, with a starter mode for newcomers
- 86-item document checklist
- Sources quoted from USCIS and federal regulations, read on 2026-12-08
- Output schemas and a completeness check
- Rubric for grading an agent run, with one invented newcomer as a test case

Tested end to end on invented applicants with one AI coding agent. Not yet tested across other agents or on a wide range of cases.
