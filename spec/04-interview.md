# Phase 4: Interview

**Input:** `profile.json` and `ledger.json` after the scan and lookups.
**Output:** remaining gaps filled, each answer recorded with `source: user_stated`.

## Principles

- Ask only what the files and lookups left open. Before each question, check that the answer is not already in `profile.json`.
- One topic per message, at most five questions.
- Say why you are asking: "Your diploma says one name and your papers another, so I need to know which names you have used."
- A user's answer is a lead, not evidence. If they say "yes, that fellowship was NSF-funded", record it as `user_stated` and add the document that would prove it to the action list.
- "I don't know" and "I don't have that" are valid answers. Record them and move on.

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
- If you hold no degree above a bachelor's: which employers since your bachelor's, with dates and job titles? Can each provide a letter?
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

**Service and recognition**
- Have you reviewed for journals or conferences? Which ones, and how many reviews for each? Do you have reviewer certificates or the thank-you emails?
- Memberships that required selection? Media coverage of you or your work? Talks you gave?

**Earlier filings**
- Have you filed an I-140 or any other petition or application with USCIS before? For each: what happened, and do you have a copy and the notices?
- Has USCIS sent you a notice about this petition that asks for a reply? (If so, add it to the inbox. Black out the receipt number.)

**Filing**
- Will you file on paper or online? (For PK-06 and PK-07.)
- How will you pay: a card from a U.S. bank, or a U.S. bank account? (Never ask for the number.)
- Did anyone else type or complete a form for you?
- Will the mailing address on your forms stay good while the case is open? (Do not record the address.)
- Is there any record you cannot get, such as a diploma or a letter from a past employer?
- Have you ever held J-1 or J-2 status?

**Narrative documents**
- Do you have a personal statement or proposed-endeavor statement, a petition letter, drafts of recommendation letters? Where are they? Has an attorney seen them?
  (Presence only. See `00-boundaries.md`.)

## Finished when

No field needed by the checklist is empty without a recorded reason (`user_stated`, "does not have", or "does not know").
