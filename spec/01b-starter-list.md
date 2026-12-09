# Phase 1b: Starter list for a newcomer

**When:** the user says they are new, asks what they need to collect, or the inbox is empty after setup.
**Input:** `checklist/checklist.yaml`, `docs/what-to-collect.md`, `knowledge/sources.md`.
**Output:** `workspace/out/collect-list.md`.

A newcomer cannot be asked to "put your files in the inbox": they do not know which files. Give them a short list made for their situation before anything else.

## Steps

1. **Orient them in a few sentences, using only quoted sources.** Say that the petition is Form I-140 with a request to waive the job offer, quote the three-part framework from `S-PM-NIW`, and give the link to the EB-2 overview page from `knowledge/uscis-links.md`. Then say plainly: whether this route fits them is a question for an attorney, and what you can do is tell them which documents to gather and check them once they have them.

2. **Ask these questions in one message.** They decide which checklist items apply. Short answers are fine.
   1. Are you in the United States now? Which statuses have you held here (student, OPT, exchange visitor, work visa)? Have you ever had a work permit card?
   2. Which degrees do you hold, and in which country was each awarded? Are any of the documents not in English?
   3. Is your name written the same way on your passport, your diplomas and your publications?
   4. Do you have publications? Patents?
   5. Have you received any scholarship, fellowship, grant, prize or travel award, or held a research position paid from a grant?
   6. Does anyone outside your own group use your work?
   7. Have you reviewed for journals or conferences? Do you belong to a professional association? Has your work been in the media? Have you given talks? Has anyone invited or asked you to write a chapter, give advice or serve on a panel?
   8. Do you have a job or appointment now? Do you have a spouse or children?
   9. Roughly when do you hope to file, and do you have an attorney?

   Record the answers in `profile.json` as `user_stated`.

3. **Write `workspace/out/collect-list.md`.** Build it from the checklist: evaluate each item's `applies_when` against the answers and keep the items that apply. Merge items about the same document into one line, as `docs/what-to-collect.md` does. For each line give:
   - the document, in plain words
   - who provides it
   - what it must show (from the item's `pass_when`)
   - the basis: for a sourced item, the quoted words from `knowledge/sources.md` with the link; for a `practice` item, say that it comes from experience and not from a rule
   - the checklist IDs

   Order the list by who has to act:
   1. **Ask other people now**: registrar, evaluation service, translator, employers, award offices, supervisor, recommenders, organizations that use the work.
   2. **Do yourself**: scans, PDFs of web pages, citation record, emails to find.
   3. **With your attorney**: the statement about planned work, the petition letter, who the recommenders are, which EB-2 basis, forms.

   End with **"Not on your list"**: the documents left out because of their answers, each with the answer that excluded it, so they can correct you.

   After that, add **"If you are still building your record"**. List the kinds of record the user said they do not have yet (for example reviews, talks, memberships, media coverage), as plain facts. Quote from `S-PM-NIW` that the Policy Manual's list "is not meant to be a checklist or to indicate that any one type of evidence is either required or sufficient". Then link to `docs/build-your-record.md` for general ways people start and what proof to save. Do not say which to do first, how many to aim for, or whether the user should wait.

   Open the file with the notice from `spec/00-boundaries.md`, then a **one-screen summary**: a table with one row per document (document, who provides it, which of the three groups), and nothing else. A newcomer should be able to act from that table alone; the detailed entries follow it for when they want the reasons. Keep each detailed entry to a few lines.

   Recommendation letters go in the first group as a request that takes time, with a note that who to ask is decided with the attorney first.

4. **Tell them the next step in the chat:** the three or four requests to send first, and that they can drop files into `workspace/inbox/` as they arrive and ask you to check them at any time. Then continue with Phase 2 whenever files appear.

## Limits

- The list says what is commonly included and what USCIS names. It never says "this is enough", "you need this to qualify" or "you don't need an attorney".
- Do not estimate how long anything takes or what it costs unless you quote an official page.
- Do not tell the user their record is too thin or good enough, and do not set a target. Share the general guide and send the question to the attorney list.
- Do not explain how to write the statement or what recommenders should say. Those lines say only that the document exists as a category and that an attorney guides it.

## Finished when

`collect-list.md` exists, every applicable checklist item is covered by a line in it, and every line has a provider and a basis.
