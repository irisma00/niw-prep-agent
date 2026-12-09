# Phase 2: Scan the inbox

**Input:** every file under `workspace/inbox/`.
**Output:** `profile.json` filled as far as the files allow; `ledger.json` started.

## Steps

1. **List every file**, including inside zip archives (extract into `workspace/inbox/_extracted/`). Record each path in `profile.json` → `files_seen` with a type from this list:

   `passport`, `i94`, `ead`, `status_document`, `diploma`, `transcript`, `translation`, `credential_evaluation`, `cv`, `publication`, `citing_work`, `citation_record`, `award_or_funding`, `recommendation_letter`, `recommender_cv`, `peer_review_evidence`, `membership`, `media`, `presentation_evidence`, `employment_letter`, `name_affidavit`, `personal_statement`, `proposed_endeavor_statement`, `petition_letter`, `form`, `background_source`, `other`, `unreadable`

   Scanned images need OCR. If a file cannot be read, mark it `unreadable` and tell the user; do not guess its contents.

2. **Extract facts** into `profile.json`. For each document type, pull at least:

   | Type | Extract |
   |---|---|
   | passport, i94, ead, status_document | name exactly as printed; validity and expiry dates. Not the document, card or A-number, not date of birth. |
   | diploma | name as printed, institution, degree, field, conferral date, language |
   | transcript | name as printed, institution, degree, field, attendance dates, conferral date, issue date, whether it says "unofficial", language |
   | cv | every degree, job, publication, award, scholarship, grant, membership, review activity, talk. The CV is the user's own list of claims, so each entry becomes a ledger row to be matched with a document. |
   | publication | title, venue, date first public, authors as printed, the user's name as printed, author position, and the **acknowledgments / funding section verbatim** |
   | award_or_funding | name, issuing office, named recipient, amount, date, any funder or grant number mentioned |
   | recommendation_letter | signer name, title, institution, date, signed?, letterhead?, how the signer says they know the user, every checkable fact stated about the user |
   | narrative documents | existence, signed?, dated?, and checkable facts only (see `00-boundaries.md`) |
   | form | form number, edition date printed at the bottom, signed? |

3. **Build the ledger.** Each factual claim in the CV and in any narrative document or letter becomes a row: the claim verbatim, where it appears, and the evidence found so far (file, page, quote). Leave `status: unsupported` when nothing in the inbox backs it yet.

4. **Collect name spellings.** Every distinct form of the user's name seen in any document goes in `names.variants` with where it was seen. Include ordering differences, initials, middle names, hyphenation, transliterations and English names.

5. **If a file shows an ID number, date of birth or home address that has not been blacked out**, do not copy it anywhere, and tell the user which file it is so they can replace it with a redacted copy.

6. **Do not ask the user anything else yet**, except to report unreadable files.

## Finished when

Every file in the inbox has an entry in `files_seen`, and every CV entry has a ledger row.
