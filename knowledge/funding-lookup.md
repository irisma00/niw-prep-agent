# Finding out who paid for an award

Used in `spec/03-lookups.md`, section 3a. Every address was opened on **2026-12-08**.

A university award, fellowship or training program is often paid for by a federal agency that the award letter never names. The applicant's own papers and the program's web page are the fastest route to the answer; the databases below confirm it.

## Order of work

1. **The acknowledgments in the applicant's own papers.** Look for an agency and a grant number.
2. **The program's web page.** Look for "funded by", "supported by", "a site of", "part of the ___ network".
3. **The supervisor's page and CV**, for the grants that paid for the applicant's position.
4. **The databases below**, searched by grant number first, then by principal investigator and institution, then by program name.
5. **Ask.** The administering office or the supervisor can state the source in a sentence, and their letter is the proof.

## Databases

| Database | Address | Covers | Notes |
|---|---|---|---|
| NSF Award Search | <https://www.nsf.gov/awardsearch/> | "projects funded by the U.S. National Science Foundation since 1989" | Abstracts only. Search by award number, investigator or institution. |
| NSF Graduate Research Fellowship list | <https://www.research.gov/grfp/AwardeeList.do?method=loadAwardeeList> | Fellowship offers and honorable mentions by year | Lists fellows by name. |
| NSF I-Corps Hubs | <https://www.nsf.gov/funding/initiatives/i-corps/view-hubs> | The regional hubs of the I-Corps network, each with its NSF award number | University innovation programs are often run through a hub. The page does not list every participating campus, so also read the campus program's own page. |
| NIH RePORTER | <https://reporter.nih.gov/> | Projects funded by NIH, CDC, AHRQ, HRSA, ACF and the Department of Veterans Affairs, from 1985; updated weekly | Search by investigator, organization or project number. Trainees on a grant are usually not named. |
| USAspending.gov | <https://www.usaspending.gov/> | Federal contracts, grants, loans and direct payments across all agencies, including sub-awards | Useful when the agency is unknown: search by recipient institution and keyword. |
| SBIR.gov awards | <https://www.sbir.gov/awards> | Small-business research awards (SBIR and STTR) from all participating agencies | For work done at or with a start-up. |
| DOE Office of Science award search | <https://pamspublic.science.energy.gov/WebPAMSExternal/interface/awards/AwardSearchExternal.aspx> | "grants, cooperative agreements, and interagency awards funded by the DOE Office of Science" | |
| DOE OSTI | <https://www.osti.gov/> | Publications and reports from DOE-funded research | Not an award list, but each record has a "Sponsoring Org" field. |
| NASA NSPIRES | <https://nspires.nasaprs.com/external/> | NASA research solicitations and selections | NASA's grant-status search form was under maintenance when checked. |
| NASA Technical Reports Server | <https://ntrs.nasa.gov/> | NASA-funded reports and papers | |
| Defense Technical Information Center | <https://discover.dtic.mil/> | Defense-funded research grants since December 2014, and technical reports | The grant and report searches were offline when checked. Fall back to USAspending.gov. |

Not useful for this purpose: Grants.gov lists funding opportunities, not who received awards. Federal RePORTER (federalreporter.nih.gov) no longer responds.

## Other sources of public money

- **State agencies** publish their own award lists; search the state agency's site by program name.
- **Foreign governments**: national research councils and scholarship bodies usually publish awardee lists. Record `funder_type: foreign_government`.
- **Private foundations** often list grantees in annual reports and tax filings.

## What to record

For each item in `awards_and_funding[]`: the ultimate funder, the grant number if any, who the record names as recipient or principal investigator, the address of the record, and the date you opened it.

A database entry shows that a grant exists. It rarely shows that the applicant was paid from it. The link between the applicant and the grant comes from an award letter, a letter from the administering office or supervisor, or the acknowledgment in a paper the applicant co-authored. Until one of those is on file, report the finding as a lead.
