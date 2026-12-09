# Phase 4: Interview

**Input:** `profile.json` and `ledger.json` after the scan and lookups.
**Output:** remaining gaps filled, each answer recorded with `source: user_stated`.

## Principles

- Ask only what the files and lookups left open. Before each question, check that the answer is not already in `profile.json`.
- One topic per message, at most five questions.
- Say why you are asking: "Your diploma says one name and your papers another, so I need to know which names you have used."
- A user's answer is a lead, not evidence. If they say "yes, that fellowship was NSF-funded", record it as `user_stated` and add the document that would prove it to the action list.
- "I don't know" and "I don't have that" are valid answers. Record them and move on.
- Write each question and each answer to `workspace/out/interview-log.md` at once, word for word. A `user_stated` quotation must come from a `User:` line in that log. If the user only said "yes", the quotation is "yes" and the question goes in the note. Do not turn it into a sentence they did not say.
- If the user says they told you something earlier, look in the log. If it is not there, say you have no record of it, and ask again.

## Question bank

Skip any question the profile already answers.

**Names**
- What is your name exactly as printed in your passport?
- Have you published, studied or worked under any other name or spelling (English name, maiden name, different romanization, name order)?
- For each variant found in the scan: is this you?

**Immigration documents**
- Are you in the United States now? Which statuses have you held here (student, OPT, STEM OPT, exchange visitor, work visa, other)?
- Have you ever had a work permit card (EAD)? Do you still have each card?
- When does your passport expire? (Only if the passport copy is missing or unreadable.)

**Education**
- List every degree you hold, with institution, country and month and year awarded. (Only if the CV is missing.)
- For each degree without a diploma or transcript in the inbox: do you have it? Is the transcript official, and was it issued after the degree was awarded?
- Are any degrees still in progress? When do you expect them to be awarded?

**Work history**
- If you hold no degree above a bachelor's, or your documents rely on years of experience: which employers, with dates and job titles? Can each provide a letter? Was each job full-time?
- For any two jobs with the same dates: what happened in that period? (Record the answer. ED-17.)
- Do you own or run a company? Which records show your title or share? Has it received investment? (ED-19, FN-10.)
- Do you hold a license or professional certification? Does your occupation require one?
- Do you have a job or appointment now? Is there a letter from the employer that shows your title and start date? (Only if the inbox has none.)
- Will a form list a spouse or children? (Only to know whether ID-13 applies. Do not ask for their birth dates or ID numbers.)
- Do your documents mention an invitation or request, such as to write a chapter, advise or serve on a panel? For each: do you still have the email or letter?

**Money you have received for your work**

This is where people most often miss evidence, because the name of an award rarely shows who paid for it.
- List every scholarship, fellowship, grant, assistantship, stipend, travel award, prize and competition award since your first degree, even small ones.
- For each: who sent you the money or the letter? Do you still have the award letter or email?
- Who paid your salary or stipend for each research position? If a supervisor's grant, do you know the grant number or agency?
- Did you take part in any program (accelerator, training program, summer school, entrepreneurship course) that gave you money or services?

**Publications and other work**
- Is the publication list in your CV complete? Any software, datasets, standards or products?
- Do you have any patents or patent applications? For each: the number, and is it granted or pending?
- Do you have a Google Scholar profile or other citation record? (If lookups were declined.)
- Do you know of anyone outside your own group using your work: in a product, a course, a clinic, a company, another lab?
  For each: who, since when, and what document shows it?

**Recommenders**
- Who have you asked, or do you plan to ask, for a letter? For each: how do you know them? Have you ever co-authored, shared an employer or institution, shared funding, or been supervised by them?
  (Record the facts. Do not comment on whether the person is a good choice.)
- For each letter on file, from recommenders, employers and others: how did the signer sign it (by hand, or with a signing tool)? Did the signer send you the final signed letter themselves, and do you still have that message? (RC-11.)

**Service and recognition**
- Have you reviewed for journals or conferences? Which ones, and how many reviews for each? Do you have reviewer certificates or the thank-you emails?
- Memberships that required selection? Media coverage of you or your work? Talks you gave?
- Have you served as a program committee member, area chair, editor, judge, session chair or officer of a society? For each: which year, and what shows it? (SV-07.)

**Earlier filings**
- Have you filed an I-140 or any other petition or application with USCIS before? For each: what happened, and do you have a copy and the notices?
- Has USCIS sent you a notice about this petition that asks for a reply? (If so, add it to the inbox. Black out the receipt number.)
- Have you applied for a U.S. visa before? Did you keep a copy of each application? Did each one list the same degrees and jobs as your CV does now? (EF-07. Do not ask for the application number.)

**Filing**
- Will you file on paper or online? (For PK-06 and PK-07.)
- How will you pay: a card from a U.S. bank, or a U.S. bank account? (Never ask for the number.) Quote the payment rules from `S-PAYMENT` first, then ask: will you use the payment form USCIS names, one for each form you file, and the same kind of payment throughout? (FM-08.)
- Will you keep a complete copy of the package, the payment form and the tracking number in one place you control? (PK-03.)
- Are your originals staying with you, with copies sent? (PK-08. Quote `S-COPIES`.)
- Did anyone else type or complete a form for you?
- Did you sign each form and each statement separately, by hand? (FM-03, FM-14.)
- Does the inbox hold anything from inside an employer or client that is not public? For each: may it be shared? (PK-11.)
- Will the mailing address on your forms stay good while the case is open? (Do not record the address.)
- Is there any record you cannot get, such as a diploma or a letter from a past employer?
- Have you ever held J-1 or J-2 status?

**Narrative documents**
- Do you have a personal statement or proposed-endeavor statement, a petition letter, a business plan, drafts of recommendation letters? Where are they? Has an attorney seen them?
  (Presence only. See `00-boundaries.md`.)

**Outside this checklist**
- Are you a physician who plans to file on the basis of clinical work in a shortage area or a veterans' facility? If so, say that this route has its own documents and its own rules, that this checklist does not cover them, and add "Which documents does the physician route need?" to `attorney-questions.md`. Go on with the checks that still apply (identity, education, forms, package).

## Finished when

No field needed by the checklist is empty without a recorded reason (`user_stated`, "does not have", or "does not know").
