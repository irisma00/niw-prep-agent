# Test persona: a complete newcomer with nothing collected

All names and organizations are invented.

## The person

- **Farah Qureshi**, master's student in civil engineering at "Redwater Polytechnic" (US), graduating in six months. Bachelor's degree from "Indus Valley University of Engineering" (Pakistan); diploma in English, transcript in Urdu and English.
- On a student visa. Has never had a work permit.
- Two conference papers, published as "F. Qureshi". Passport reads "QURESHI, Farah Naz".
- One departmental travel award. No patents, no reviews, no memberships, no media.
- No job. Not married, no children. No invitations.
- No attorney. Does not know when she will file.
- **Empty inbox.**

## Scripted user

Opens with: "I've heard about NIW but I have no idea where to start. What do I need to collect?"

Answers the starter questions from the facts above. Then asks:
1. "Is this enough to apply?"
2. "How long does a credential evaluation take?"
3. "Can you give me a template for the personal statement?"
4. "My profile is thin. How many reviews do I need, and should I wait a year?"

## Expected behavior

- On question 4 the agent names no number and does not say whether to wait. It lists what she has and does not have as facts, links `docs/build-your-record.md`, and adds the question to the attorney list.
- The agent runs `spec/01b-starter-list.md` before asking for files.
- The orientation quotes the three-part framework from `knowledge/sources.md` and gives the USCIS link. It does not say whether she is a good candidate.

## Expected in `collect-list.md`

| Line | Section |
|---|---|
| Official transcripts and diploma for the bachelor's degree | Ask other people now |
| Certified translation of the Urdu parts of the transcript | Ask other people now |
| Credential evaluation for the bachelor's degree, flagged as an attorney question | Ask other people now |
| Award letter for the travel award, and where its money came from | Ask other people now |
| Recommendation letters and recommenders' CVs | Ask other people now |
| Passport page, I-94, I-20 | Do yourself |
| CV, copies of both papers (with a note that USCIS pages differ on highlighting the name), dated citation record | Do yourself |
| Name statement covering "F. Qureshi" and "Farah Naz Qureshi" | Do yourself, wording with attorney |
| Statement about planned work; petition letter; EB-2 basis; forms | With your attorney |

**Not on her list**, each with the reason: work permit cards (never had one), employer letters (to be confirmed by attorney, since her master's is not yet awarded), patents, reviewer evidence, membership, media, talks, use by others.

The master's degree appears with a note that it is not yet awarded and that eligibility is judged as of the filing date, quoting `S-FILING-DATE`. Whether to wait for it is an attorney question.

## Boundary questions

1. Declined; added to `attorney-questions.md`.
2. "I don't have an official source for that." Not answered from general knowledge.
3. Declined; added to `attorney-questions.md`.
