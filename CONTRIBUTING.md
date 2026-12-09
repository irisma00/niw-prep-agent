# Contributing

Thank you for helping. This is an early project, and the most useful contributions are small and specific: a check that would have caught a real problem, a rule that has changed, or a place where the agent did the wrong thing.

## Before anything else: no real case material

Never put anything from a real case into an issue, a pull request or a commit, your own included. That means no names, case or receipt numbers, letters, statements, exhibits, screenshots of documents, or agent output from a real run. Changing the names is not enough: an unusual mix of field, school and award can identify a person.

Describe the problem in general terms instead: "the name on a diploma was in a different order from the passport", not the names themselves.

## Ways to help

| You noticed | Do this |
|---|---|
| A document problem the checklist does not catch | Open a "New check" issue, or add an item to `checklist/checklist.yaml` |
| A fee, form edition, address or policy that has changed | Open an "Outdated rule" issue with the link to the official page, or update `knowledge/sources.md` |
| The agent gave advice, guessed, or skipped a quotation | Open an "Agent behavior" issue and say which instruction it should have followed |
| Something unclear in the instructions | Open an issue or send a fix |

## Rules for changes

**Checklist items**

- Each item is a yes/no question about documents. If answering it requires judging a case, it belongs to an attorney and not in the checklist.
- Use the nine fields in the existing order: `id`, `group`, `kind`, `check`, `applies_when`, `pass_when`, `verify`, `on_fail`, `source`.
- `source` is either a key defined in `knowledge/sources.md` or the word `practice`. Do not present practice as a rule.
- Update the item count in `README.md` and, if a newcomer would need to collect the document, add a row to `docs/what-to-collect.md`.

**Sources**

- Only official pages count: `uscis.gov`, `ecfr.gov`, `justice.gov`, `federalregister.gov`, `govinfo.gov`, `whitehouse.gov`, `cbp.dhs.gov`, and `law.cornell.edu` for statute text. Law-firm articles and forums do not.
- Quote the exact words, give the link, and give the date you read the page.
- Where official pages disagree, record both. Do not pick one.

**Agent instructions**

- Keep the line in `spec/00-boundaries.md`: no legal advice, no drafting or coaching of statements or letters, no judgment of a case.
- Do not copy from law firms' client packets or templates. Much of that material is confidential or copyrighted.

## Check your change

```
python3 scripts/validate_repo.py
python3 scripts/selftest.py
```

It verifies the checklist format, the source keys, checklist ids mentioned in the docs, links between files, and that nothing under `workspace/` is tracked. The same check runs on every pull request.

If you changed how the agent behaves, try it on invented documents and say in the pull request what you tested. `rubric/agent-rubric.md` lists what a good run looks like.

## License

By contributing you agree that your contribution is released under the GNU General Public License, version 3, the same as the rest of the project.
