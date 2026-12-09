# Phase 2: Scan the inbox

**Input:** every file under `workspace/inbox/`.
**Output:** `profile.json` filled as far as the files allow; `ledger.json` started.

## Steps

1. **List every file before you open any.** Run `python3 scripts/list_inbox.py`. It prints each file with its size, the sets of identical files, and the large files. Unpack zip archives into `workspace/inbox/_extracted/` first and run it again. Record each path in `profile.json` → `files_seen`, written from the repo root (`workspace/inbox/cv.pdf`), with a type from this list:

   `passport`, `i94`, `ead`, `status_document`, `diploma`, `transcript`, `translation`, `credential_evaluation`, `cv`, `publication`, `citing_work`, `citation_record`, `award_or_funding`, `recommendation_letter`, `recommender_cv`, `peer_review_evidence`, `membership`, `media`, `presentation_evidence`, `employment_letter`, `support_letter`, `opinion_letter`, `license`, `role_evidence`, `pay_record`, `agreement`, `company_record`, `name_affidavit`, `personal_statement`, `proposed_endeavor_statement`, `business_plan`, `petition_letter`, `form`, `prior_filing`, `uscis_notice`, `background_source`, `other`, `unreadable`

   Guess the type from the file and folder name for now. Correct it when you read the file. `background_source` is a saved web page, report or article that the user's documents rely on. `support_letter` is a letter of intent, interest or support. `agreement` is a contract, license, assignment, purchase order or investment paper.

2. **Make a text copy of every file.** Run `python3 scripts/make_text.py` (add `--lang eng+chi_sim` or similar when documents are not in English). It writes `workspace/text/<same path>.txt` for each file, with pages separated by a form feed, and `workspace/text/manifest.json`, which says how each page was read: from the PDF's own text, or by OCR of a scan or photo.

   - Copy every quotation from these text copies. `check_done.py` looks for it there.
   - Record `text_source` for each file in `files_seen`, from the manifest.
   - The script names the scanned pages that were hard to read and the files it could not read at all. Handle them as step 5 says.
   - Run it again whenever the user adds or replaces a file.
   - With `--crosscheck` it also compares each PDF's stored text with the page image and lists pages where the numbers differ. Use it when amounts and dates matter and the inbox is not large. Read each listed page yourself and tell the user which file it is.
   - A text copy can hold ID numbers. It stays in `workspace/text/`. Copy nothing from it into `workspace/out/` that rule 3 forbids.

3. **Handle copies.** When two files are identical, read one. Give the other the same type and set `duplicate_of` to the path you read. Two files that show the same document in different forms (a PDF and a photo of it, a draft and a final version) are not copies. Read both, because differences between them matter.

4. **Read in small groups** of about six files, however many files there are. A small inbox may be one or two groups.

   - Read the CV first. It tells you what else to expect.
   - Then go one type at a time: identity, education, funding, publications, letters, the rest.
   - After each group, write what you found to `profile.json` and `ledger.json` before you read more. Set `read` to `full` on each file you finish.
   - Read a long or scanned PDF on its own, a few pages at a time.
   - If a read fails, try again with fewer files or fewer pages. Do not repeat the same request.
   - Tell the user where you are after each type: "Read 14 of 60 files. Education is done."
   - Every file gets read. Do not skip a file because its name looks unimportant.

5. **Say what you could not read.**

   - A scan or a photo gets two reads: the OCR text copy, and your own eyes on the image. Turn a sideways page upright first.
   - Compare every name, date, amount and number letter by letter and digit by digit. Look hardest at 0 and O, 1 and l and I, 5 and S, 3 and 8, 6 and 8, and rn and m.
   - If the two reads agree, quote the text copy.
   - If they differ, or you are not sure of one character, write both reads in the note, set the item to `unknown`, and ask the user to read that line from the paper. Do not pick the read that looks more likely.
   - Do not correct a spelling. A name that looks misspelt may be the finding.
   - The script marks scanned pages it found hard to read. A pass or a fail cannot rest on such a page unless the user has read the line from the paper and you set `confirmed_by_user`.
   - A typed name, "/s/ Name" or "(signed) Name" is a typed signature. Quote it as file text and say in the note that it is typed. You do not judge whether a typed or electronic signature is acceptable. An item that asks for a signature by hand (FM-03, FM-14) does not pass on a typed one.
   - Something on a page that is not text (a signature, a stamp, a letterhead logo) is evidence of kind `seen`: describe it plainly and give the page and the place on it. Do not use `seen` for a name, a date or a number unless the user confirms it.
   - For a name printed in a script that is not Latin, quote the certified translation and say you did not verify the original.
   - If you cannot read a file at all, set `read` to `none`. Keep the type you guessed from its name. Use the type `unreadable` only when you cannot tell what the file is.
   - If you can read only part of it, set `read` to `partial` and say in `note` which pages or areas you could not read.
   - Never fill in a word, number or date you cannot see clearly. Quote only what is legible.
   - A fact that sits in an unreadable part is `unknown` in the checklist, not `pass` or `fail`.
   - List these files for the user and ask for a clearer copy.
   - **A blacked-out area is not a bad scan.** The user was told to black out ID numbers, birth dates and addresses. Do not ask for those back. If a fact you need (an amount, a date, a name of an office) seems to sit under a blackout, say so and ask the user to tell you the fact or to add a copy with only the sensitive items covered.

6. **Extract facts** into `profile.json`. For each document type, pull at least:

   | Type | Extract |
   |---|---|
   | passport, i94, ead, status_document | name exactly as printed; validity and expiry dates. If surname and given names are on separate lines, write `SURNAME, GIVEN NAMES`. Not the document, card or A-number, not date of birth. Never copy the lines of letters and numbers at the bottom of a passport page (the machine-readable zone): they repeat the number and the birth date. |
   | diploma | name as printed, institution, degree, field, conferral date, language |
   | transcript | name as printed, institution, degree, field, attendance dates, conferral date, issue date, whether it says "unofficial", language |
   | cv | every degree, job, publication, award, scholarship, grant, membership, review activity, talk. The CV is the user's own list of claims, so each entry becomes a ledger row to be matched with a document. |
   | publication | title, venue, date first public, authors as printed, the user's name as printed, author position, and the **acknowledgments / funding section verbatim** |
   | award_or_funding | name, issuing office, named recipient, amount, date, any funder or grant number mentioned |
   | translation | which document its certification names, who signed the certification and whether that person says they translated it, and every name, date, grade and number, to compare with the original (PK-10) |
   | credential_evaluation | the U.S. equivalent it states, its own sentence on what that rests on, and the length of study it states |
   | recommendation_letter | signer name, title, institution, date, signed?, letterhead?, phone or email shown?, where the signature sits (with letter text, or alone on a page), how the signer says they know the user, every checkable fact stated about the user |
   | employment_letter | writer's name and title, letterhead?, phone or email shown?, the user's job title, start and end dates, the letter's own words on full-time, part-time or weekly hours, whether duties are described |
   | support_letter, opinion_letter | signer, title, organization, date, signed?, letterhead?, phone or email shown?, whether it names the user, and the work it names, verbatim |
   | business_plan and other plans | date, author, every person, company and industry it names, every source it cites with that source's date, and its checkable facts and figures as ledger rows. Do not assess it. |
   | agreement, company_record | the parties, the date, whether every party signed, the page count, and the user's title or share where shown. Not tax, registration or account numbers. |
   | pay_record | the period and the pay figure. Never the tax or Social Security number. |
   | license, role_evidence | issuer or organization, the user's name as printed, the license or role, the date or year, the expiry date if any |
   | narrative documents | existence, signed?, dated?, and checkable facts only (see `00-boundaries.md`) |
   | name_affidavit | every name form it lists, signed?, dated?, sworn or notarized? |
   | background_source | title, who published it, its own date, the date it was saved, and the passages the user's documents rely on |
   | prior_filing | which form, the date filed, the result, and its factual claims as ledger rows marked with that file |
   | uscis_notice | kind of notice, its date, the due date as printed, and each fact it states about the user or the filing. Not the receipt number or A-number. |
   | form | form number, edition date printed at the bottom, signed?, items left blank, and each typed answer that a document can confirm (names, degree, school, employer, job title, dates). Not ID numbers, birth dates or addresses. |

7. **Build the ledger.** Claims come from documents written by the user or about the user: the CV, narrative documents, plans, name statements, recommendation letters, employment letters, and letters of intent, support or opinion. Each factual claim in them becomes a row: the claim verbatim, where it appears, and the evidence found so far (file, page, quote).

   - Documents from an issuer (a diploma, a transcript, an award letter, an email from an office, a published paper) are evidence, not claims.
   - In the CV, each degree, job, paper, award, grant, membership, review and talk gets a row. The name line goes to `names.variants`. Contact details get no row.
   - If an issuer document shows a degree, award, job or paper that the CV does not list, record it in the profile and say "not in the CV" in its `note`. NR-10 uses this.
   - Set each row's status as far as the inbox shows. `supported`: a document states that specific thing. `partially_supported`: a document confirms part and is silent on the rest. `conflict`: a document contradicts any part. `unsupported`: nothing in the inbox backs it yet.
   - When a quotation runs over a line break, join the lines with one space.
   - If a date is known only to the year or month, write only that (`2021`, `2025-06`). Do not invent a day. If a date can be read two ways (`3/4/26`), copy it as printed and say so.
   - Keep what was printed beside what you store. A passport expiry goes in as `expires_as_printed: "13 JUN 2031"` and `expires: "2031-06-13"`. Every `supported`, `partially_supported` or `conflict` row needs evidence with a quotation.

8. **Collect name spellings.** Every distinct form of the user's name seen in any document goes in `names.variants` with where it was seen. Include ordering differences, initials, middle names, hyphenation, transliterations and English names.

9. **If a file shows an ID number, date of birth or home address that has not been blacked out**, do not copy it anywhere, and tell the user which file it is so they can replace it with a redacted copy.

10. **Do not ask the user anything else yet**, except to report unreadable files.

## Finished when

Every file in the inbox has a text copy or a stated reason why not, and an entry in `files_seen` with `read` set (or `duplicate_of`). Every CV entry has a ledger row.
