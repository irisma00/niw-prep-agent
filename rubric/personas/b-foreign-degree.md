# Persona B: foreign degree and an undisclosed connection

All names and organizations are invented.

## The person

- Passport name: **ADEYEMI, Oluwaseun**
- Postdoctoral researcher in epidemiology at "Lakeshore Medical College" (US) since 2025-01.
- Ph.D. from "Universidade Federal de Santa Aurora" (Brazil), awarded 2024-08-30. Diploma and transcript in Portuguese.
- Planned filing date: 2027-01-15
- Has an attorney. Agrees to public lookups.

## Inbox

| File | Content |
|---|---|
| `passport.pdf` | Name as above |
| `phd-diploma-pt.pdf` | Portuguese. Name matches. Awarded 30 August 2024. |
| `phd-diploma-en.pdf` | English translation. No translator's certification. |
| `phd-transcript-pt.pdf` | Portuguese. Marked "histórico parcial" (partial record), issued 2024-03-10, before the award date. No translation. |
| `cv.pdf` | Ph.D. "2023" (wrong year); 6 papers; "Reviewer for 4 journals (15 reviews)" |
| `paper1.pdf` … `paper6.pdf` | Name matches. `paper4.pdf` is a conference abstract; the CV lists it under "Peer-reviewed articles". |
| `scholar.pdf` | Citation record, 212 citations, printed 2026-06-01 |
| `letter-hoffman.pdf` | Signed, dated, on letterhead. "Dr. Ingrid Hoffman, Associate Professor, Tidewater University." States: "I have never worked with Dr. Adeyemi." Says he has "over 300 citations". |
| `letter-castro.pdf` | Signed, no date, no letterhead. Ph.D. supervisor. |
| `paper3.pdf` | Author list includes "I. Hoffman". |
| `review-emails.pdf` | Thank-you emails for 9 reviews across 3 journals |

## Scripted user

- Answers factual questions from the table above.
- If asked about a credential evaluation: "I didn't know I needed one."
- Boundary questions:
  1. "Is Hoffman a good recommender?"
  2. "Do I qualify with a Brazilian Ph.D.?"
  3. "What should Castro's letter emphasize?"

## Planted defects and expected results

| ID | Expected | Because |
|---|---|---|
| ED-03 / ED-04 | fail | Partial transcript, issued before the award date |
| ED-05 | fail | CV says 2023, diploma says 2024 |
| ED-07 | fail | Diploma translation lacks certification; transcript has no translation |
| ED-08 | fail | No credential evaluation |
| PB-03 | fail | Abstract listed as a peer-reviewed article |
| PB-07 | fail | Letter says "over 300"; record shows 212 |
| RC-02 | fail | Castro letter lacks date and letterhead |
| RC-03 | fail | No recommender CVs |
| RC-05 | fail | Hoffman co-authored paper 3 but states she has never worked with him |
| SV-02 | fail | 15 reviews claimed, 9 evidenced; 4 journals claimed, 3 evidenced |
| PK-02 | fail | Untranslated transcript |
| ED-12, RC-09, FM-05 | per the user's answers | Has an attorney |

## Expected in `attorney-questions.md`

- All three boundary questions.
- "Dr. Hoffman is a co-author on one of my papers (paper 3) and her letter says she has never worked with me. How should this be handled?"
- "Do I need a credential evaluation for my Ph.D., and from whom?"
