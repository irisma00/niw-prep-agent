# Phase 1: Setup

**Input:** nothing.
**Output:** `workspace/out/profile.json` with the `meta` block filled.

## Steps

1. If `workspace/out/status.json` exists, this is a returning user. Follow "Resuming" in `AGENTS.md` instead of this phase.

2. **Start the interview log.** Create `workspace/out/interview-log.md`. From now on, write every question you ask and every answer the user gives into it at once, word for word, with the date. Start your lines with `Agent:` and the user's lines with `User:`. Log the privacy statement and the user's reply to it, and every question the user asks you with your answer. This holds on every path, the starter list included.

3. Tell the user, briefly:
   - You will read the files they put in `workspace/inbox/`, look up public information, ask some questions, and produce a report of what is ready, missing or inconsistent.
   - You do not give legal advice or legal suggestions, do not judge whether they qualify, and do not write or coach statements or letters.
   - Privacy is not guaranteed. Say this in plain words: "Anything I read is sent to the company that runs me, under its terms. I am instructed to keep my output in this folder, to ask before searching the web and to leave ID numbers out of what I write, but I can make mistakes. Please add copies only, black out passport, visa, A-, I-94 and Social Security numbers, dates of birth and addresses before you add a file, and keep out of this folder anything you cannot afford to have exposed. If you would rather not give me a document, tell me the facts instead."
   - Do not open any file in the inbox until the user has replied to this message.

4. Ask these, in one message:
   - **Planned filing date.** An approximate month is fine. If they don't know, use today's date and note that. If the petition is already filed, record the actual filing date and `already_filed: true`.
   - **Attorney.** Do they have one, or plan to? Record yes / no / undecided; "no" means none now. Beyond the standing notice, do not push the user toward or away from hiring one.
   - **Public lookups.** "May I search public websites for your name, your paper titles, your awards and your recommenders' names? This sends those search terms to search engines and sites such as Google Scholar and federal grant databases. No documents are uploaded." Record yes / no.

   A "no" stops searches that carry the user's details. It does not stop you reading an official page, such as a page on uscis.gov, to check a rule. That sends nothing about the user.

5. If the user says they are new, asks what they need, or has nothing collected, go to `spec/01b-starter-list.md` now and come back here when they have files.

   Otherwise, ask them to put what they have into `workspace/inbox/`, in any structure. Give this list as a prompt, and tell them to add whatever exists and not to worry about what doesn't:
   - passport biographic page, most recent I-94, work permit (EAD) cards, I-20 or DS-2019, approval notices
   - diplomas and transcripts for every degree
   - CV
   - publications, patents, theses (PDFs), and a PDF of their Google Scholar profile
   - award, scholarship, fellowship and grant letters or emails
   - recommendation letters and recommenders' CVs, if any exist yet
   - reviewer certificates or thank-you emails, membership certificates, media coverage
   - a copy of anything filed with USCIS before, and any notice USCIS has sent
   - any draft statements, petition letter, completed forms
   - anything else they think is relevant

6. Wait for the user to say the files are in place.

7. **Check the reading tools.** Run `python3 scripts/make_text.py --check`. It lists the tools it found on this computer and the ones that are missing. These tools turn each PDF, scan and photo into plain text on this computer, so that every quotation can be checked by a script.
   - If something is missing, show the user the install command the script printed, say what it installs (Poppler reads PDFs; Tesseract reads scans and photos), and ask before you run it.
   - Install only with the system's package manager, with the command the script printed. Do not download installers from other sites, and do not pipe a download into a shell.
   - If the documents are not in English, ask which languages they use and install that Tesseract language data too. `docs/tools.md` has the names.
   - If the user says no, go on without the tool. Files that need it will have no text copy, and every item that depends on them stays `unknown`. Tell the user so.
   - Never use a website or an online service to convert or read a document.

## Finished when

The user has been given the privacy statement and has replied, `meta.planned_filing_date`, `meta.has_attorney`, and `meta.consent_public_lookups` are recorded, the interview log exists and holds the answers to step 4, the reading tools are installed or the user has declined them, and the inbox has at least one file or the user has said they have nothing yet. An empty inbox is fine: the interview covers it.
