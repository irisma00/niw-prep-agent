# Phase 3: Public lookups

**Input:** `profile.json` after the scan.
**Output:** citation snapshot, funding sources, recommender relationships and current titles added to `profile.json`, each with the URL and the date fetched.

Skip this phase if `meta.consent_public_lookups` is false. Mark every item that depends on it `unknown` with the note "lookup declined; check by hand", and list the manual steps in the report.

Search with public terms only: names, paper titles, award names, DOIs. Never send a document, an ID number, a date of birth or an address.

## 3a. Funding: who really paid

People list an award by the name on the letter and never learn that the money came from a federal agency. That link can be evidence a lawyer wants, so trace every award, scholarship, fellowship, assistantship, travel grant and competition prize in the profile back to its original source.

For each item:

1. **Read the user's own papers first.** The acknowledgments section often names the agency and grant number. Record it verbatim against the paper and against the funding item it matches.
2. **Read the program's own web page.** Look for "funded by", "supported by", "sponsored by", and for a parent program. University innovation, entrepreneurship and training programs are often sites of a national program.
3. **Search the federal award databases** listed in `knowledge/funding-lookup.md` by program name, institution, principal investigator, and grant number if you have one.
4. **Record who is named on the award.** If the public record lists the supervisor or the institution as recipient or principal investigator and not the user, record that exactly. The user's role is then "participant", "funded student" or similar, and the wording of any claim has to match.
5. Set `funder_type` to `federal`, `state`, `foreign_government`, `private`, `institutional` or `unknown`, and `how_determined` to the source that showed it.

A federal link you find is a lead to be documented, not a fact to be claimed. The proof is an award letter, a letter from the administering office, or the grant acknowledgment in a published paper. Add the missing proof to the action list.

## 3b. Publications and citations

1. Find the user's citation profile (Google Scholar or equivalent). Record the URL, total citations, per-paper counts and the date.
2. For each publication in the profile, confirm title, venue, year and author list against the publisher's page. Record differences from the CV.
3. Record the date each work first became public (preprint date, online-first date, conference date). Compare with `meta.planned_filing_date`.
4. List works that cite the user. For each, note whether any author overlaps with the user's co-authors (self-citation in the broad sense) and the citing work's own publication date.
5. Note whether the venue's page states that the paper was peer reviewed, and whether a listed "article" is in fact an abstract, poster, workshop paper or preprint.

Do not rank the citations or say whether the numbers are good.

## 3c. Recommenders

For each recommender named in a letter or by the user:

1. Find their current title and institution on their employer's page. Record the URL. Compare with the title used in the letter and CV: "Dr." versus doctoral candidate, assistant versus associate professor, former versus current employer.
2. Search for connections to the user: co-authored papers, same institution at the same time, same research group, same grant, thesis committee, internship or employment at the recommender's organization, and the same connections to the user's supervisor or frequent co-authors.
3. Record every connection found in `recommenders[].relationships_found`, with the source.

Report the connections. Whether a recommender counts as independent is a question for the attorney; the checklist only asks whether the label used in the documents is consistent with what the public record shows.

## 3d. Links cited as evidence

For every URL that appears in the user's documents as evidence (repository, project page, download statistics, news article): fetch it, record whether it still resolves to the same thing, and note redirects and renames. Web pages change; tell the user to save a dated PDF of each page they rely on.

## Finished when

Every funding item has a `funder_type` and `how_determined`, every publication has a public-date, every recommender has a title source and a relationships list (possibly empty), or the item is marked `unknown` with the reason.
