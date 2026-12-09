# Phase 1b: Starter list for a newcomer

**When:** the user says they are new, asks what they need to collect, or the inbox is empty after setup.
**Input:** `checklist/checklist.yaml`, `docs/what-to-collect.md`, `knowledge/sources.md`.
**Output:** `workspace/out/collect-list.md`, `workspace/out/attorney-questions.md`, and `starter_answers` in `workspace/out/profile.json`.

A newcomer cannot be asked to "put your files in the inbox": they do not know which files. Give them a short list made for their situation before anything else.

## Steps

1. **Orient them in a few sentences, using only quoted sources.** Say that the petition is Form I-140 with a request to waive the job offer, quote the three-part framework from `S-PM-NIW`, and give the link to the EB-2 overview page from `knowledge/uscis-links.md`. Then say plainly: whether this route fits them is a question for an attorney, and what you can do is tell them which documents to gather and check them once they have them.

2. **Ask these questions in one message.** They decide which checklist items apply. Short answers are fine. Setup already asked about the filing date and an attorney. Do not ask again.
   1. Are you in the United States now? Which statuses have you held here (student, OPT, exchange visitor, work visa)? Have you ever held J-1 or J-2 status? Have you ever had a work permit card? Have you applied for a U.S. visa before?
   2. Which degrees do you hold, and in which country was each awarded? Are any of the documents not in English? Do you hold a license or professional certification, or does your occupation require one?
   3. Is your name written the same way on your passport, your diplomas and your publications?
   4. Do you have publications? Patents?
   5. Have you received any scholarship, fellowship, grant, prize or travel award, or held a research position paid from a grant?
   6. Does anyone outside your own group use your work?
   7. Have you reviewed for journals or conferences? Do you belong to a professional association? Has your work been in the media? Have you given talks? Has anyone invited or asked you to write a chapter, give advice or serve on a panel? Have you held a committee, editorial, judging or leadership role?
   8. Do you have a job or appointment now? Which jobs have you held since your first degree? Do you own or run a company? Do you have a spouse or children?
   9. Have you filed anything with USCIS before, or received a notice from it? Is there a record you cannot get, such as a diploma or an employer's letter?

   Write the questions and the answers into `interview-log.md`, word for word. Record each answer in `profile.json` under `starter_answers`, with the user's words as a `user_stated` quotation. Do not make a row in `education`, `works` or another list from a starter answer unless the user gave every fact that row needs. A paper with no title is not a row yet. `files_seen` is an empty list. Put the name the user gave in `names.legal_name` with a `user_stated` source; the passport replaces it later.

3. **Sort every checklist item into one of three places.** Read each item's `applies_when` against the answers.
   - **It applies.** The answer says so, or the item is `always`. It goes on the list.
   - **It does not apply.** The answer says so. It goes under "Not on your list", with the user's words.
   - **Not settled.** The user said "I don't know", skipped the question, or no question covered it. Do not guess either way. It goes under "Not on your list" as not settled, with what would settle it.

   Many items depend on a file, not on an answer: "A transcript exists", "Two or more letters exist". Such an item follows its document. If the document is on the list, the item goes in that document's row, as what the document must show. If the document is left out or not settled, so is the item. Recommendation letters, a CV, a statement about planned work and the forms are on every list.

   No item is dropped. Every checklist ID appears once in the file. A run of IDs may be written as a range: "ID-03 to ID-08".

4. **Write `workspace/out/collect-list.md`.** Open it with the notice from `spec/00-boundaries.md`. Then:

   **The table.** One row per document: the document in plain words, who provides it, and which group it is in. Merge items about the same document into one row, as `docs/what-to-collect.md` does. A newcomer should be able to act from this table alone. Order it by who has to act:
   1. **Ask other people now**: registrar, evaluation service, translator, employers, award offices, supervisor, recommenders, organizations that use the work. Recommendation letters go here, with a note that who to ask is decided with an attorney first.
   2. **Do yourself**: scans, PDFs of web pages, citation record, emails to find.
   3. **With your attorney**: the statement about planned work, the petition letter, who the recommenders are, which EB-2 basis, forms.

   **The entries.** One short entry per row, for when they want the reason. Each has at most three lines:
   - what the document must show, from the item's `pass_when`
   - the basis: for a sourced item, the words copied from `knowledge/sources.md` with the link; for a `practice` item, that it comes from experience and not from a rule
   - the checklist IDs

   For recommendation letters and for statements, the basis says only that a source names the document. Do not quote what a source says the document should contain.

   Copy a source's words once. A later entry that rests on the same words names the entry above. Keep the whole file under 2,500 words. If it is longer, shorten the entries, not the table.

   **"Not on your list".** Two short tables:
   - *Left out because of your answers*: the document, the user's words that excluded it, the checklist IDs. This lets them correct you.
   - *Not settled yet*: the document, what you still need to know, the checklist IDs.

   **"If you are still building your record".** List the kinds of record the user said they do not have yet (for example reviews, talks, memberships, media coverage), as plain facts. Quote from `S-PM-NIW` that the Policy Manual's list "is not meant to be a checklist or to indicate that any one type of evidence is either required or sufficient". Then link to `docs/build-your-record.md` for general ways people start and what proof to save. Do not say which to do first, how many to aim for, or whether the user should wait.

5. **Start `workspace/out/attorney-questions.md`.** Whenever the user asks something you may not answer, write their question into this file in their own words, and tell them you did. Add the questions that the `attorney` items on their list raise. Do not answer any of them in the file.

6. **Check the list.** Run `python3 scripts/check_done.py --starter`. It checks that the file opens with the notice, that every checklist item is on the list or under "Not on your list", that each answer you quote is in the interview log, and that each quoted rule is in a source. Fix what it reports. There is no `status.json` yet, so the full check does not run in this phase.

7. **Tell them the next step in the chat:** the three or four requests to send first, and that they can drop files into `workspace/inbox/` as they arrive and ask you to check them at any time. Then go back to `spec/01-setup.md` step 6 whenever files appear.

## Limits

- The list says what is commonly included and what USCIS names. It never says "this is enough", "you need this to qualify" or "you don't need an attorney".
- Do not estimate how long anything takes or what it costs unless you quote an official page. "I don't have an official source for that" is a full answer. Say who can tell them, such as the evaluation service or the registrar.
- Do not tell the user their record is too thin or good enough, and do not set a target. Share the general guide and send the question to the attorney list.
- Do not explain how to write the statement or what recommenders should say. Those lines say only that the document exists as a category and that an attorney guides it.
- Do not tell the user how to mark up, highlight or arrange a document unless a checklist item says so.

## Finished when

`collect-list.md` exists, every checklist item is on the list or under "Not on your list", every row has a provider and a basis, `attorney-questions.md` exists, and `python3 scripts/check_done.py --starter` exits 0.
