# NIW prep agent

Instructions that turn an AI coding agent into a document clerk for your EB-2 National Interest Waiver petition.

You put your files in a folder and answer some questions. The agent reads everything, looks up what is public, and tells you which documents are missing, which ones disagree with each other, and which facts you may have overlooked. Every finding quotes the exact text it is based on and says where that text is, so you can check it yourself.

**Status: initial version.** It has had limited testing. Feedback and suggestions are welcome: please [open an issue](https://github.com/irisma00/niw-prep-agent/issues), and never include real names, case numbers or documents in it.

## Disclaimer: read this first

- **No legal advice.** This project and the agent it instructs do not give legal advice or legal suggestions of any kind. The agent does not judge whether you qualify, does not write or coach your personal statement, petition letter or recommendation letters, and does not fill in forms. Nothing it produces replaces a licensed immigration attorney. It collects the questions that need a lawyer into one list you can take to one.
- **Privacy is not guaranteed.** Everything the agent reads is sent to the company that runs your AI model and may be stored or reviewed under that company's terms. The instructions here tell the agent to keep its output in one local folder, to ask before searching the web, and to leave ID numbers out of what it writes. Those are instructions, not technical safeguards: an AI agent can make mistakes or fail to follow them.
- **Use it with caution.** Never put a document where the agent can reach it unless you accept that risk. Keep originals, and anything you cannot afford to have exposed, outside the folder you open with the agent. On the copies you do add, black out passport, visa, A-, I-94 and Social Security numbers, dates of birth and home addresses; the checklist needs names and dates, not those. You can also leave a document out entirely and tell the agent the facts yourself.
- **No warranty.** The checklist may be incomplete or out of date. You are responsible for what you file. See [License](#license).

## What it catches

Since August 2026, USCIS policy says a petition missing required evidence may be denied without first being asked for more (see `knowledge/sources.md`). So the paperwork has to be right when it goes in. These are the kinds of things applicants find out too late:

- Your passport says one name, your diploma another, and your papers a third, and nothing in the package ties them together.
- A university award you listed by its name turns out to be paid for by a federal agency, and you never mentioned it.
- An award is publicly listed under your supervisor's name, but your CV says you won it.
- A recommender described as independent has co-authored with you or your lab-mates.
- A statement says a company uses your tool, but the exhibit it cites never names your tool.
- A transcript was printed before your degree was awarded, a translation has no certification, a web link you cited now goes somewhere else.
- A paper, degree or award is dated after the day you plan to file.

The full list is in [`checklist/checklist.yaml`](checklist/checklist.yaml): 86 yes/no items.

## New to NIW?

Read [`docs/what-to-collect.md`](docs/what-to-collect.md): a plain list of the documents commonly gathered, who provides each one, and which to request first. Or start the agent with nothing in the folder and say **"I'm new. What do I need to collect?"** It asks eight questions and writes a list for your situation.

## How to use it

1. Clone this repository.
2. Put **copies** of what you have into `workspace/inbox/`: passport page, diplomas, transcripts, CV, papers, award letters, any letters or drafts. Black out ID numbers, dates of birth and addresses first, and leave out anything you are not willing to share with your AI provider. Any folder structure, zips included.
3. Open the folder with an AI coding agent that can read files and browse the web (Claude Code, Codex, Cursor and similar tools read `AGENTS.md` automatically).
4. Say: **"Start."**

The agent will ask for your planned filing date and for permission to search public websites, then work through your files. When it finishes you will have, in `workspace/out/`:

- `report.md`: what is ready, what is missing, what conflicts, and who needs to do what
- `attorney-questions.md`: questions for your lawyer
- `profile.json`, `ledger.json`, `status.json`: the underlying data

Add files and run it again whenever you like; it picks up where it left off.

## What the agent is told to do with your data

See the disclaimer above: none of this is a guarantee.

- It writes only inside `workspace/`, which is ignored by git so that it cannot be committed or pushed by accident.
- It asks before any web search, and searches only public terms such as your name, paper titles and award names. You can decline; it will list what to check by hand.
- It does not copy ID numbers, dates of birth or addresses into its output.
- It does not upload your documents to any website. Your AI provider still receives whatever the agent reads; check that provider's data terms before you start.

## What is in this repository

| Path | Purpose |
|---|---|
| `AGENTS.md` | The agent's instructions |
| `spec/` | One file per phase, plus the line between document prep and legal advice |
| `docs/what-to-collect.md` | The starting list for newcomers |
| `checklist/` | The checklist the agent runs against your documents |
| `knowledge/` | Facts from USCIS and federal regulations, each quoted with its source and the date checked, plus the list of official pages the agent re-checks |
| `schemas/` | Formats of the output files |
| `rubric/` | How to test that an agent follows these instructions, with one invented newcomer as a test case |
| `scripts/check_done.py` | Verifies that a run is complete |
| `workspace/` | Your files and results; never committed |

## Rules change

Fees, form editions and USCIS policy change. Everything in `knowledge/` carries the date it was checked, and the agent re-checks before relying on old entries. Always confirm fees and form editions on [uscis.gov](https://www.uscis.gov/i-140) before you file.

## Contributing

This is an early version, and corrections, missing checklist items and reports of where the agent went wrong are all useful.

- Never commit anything from a real case, your own included: no names, case numbers, letters, statements or exhibits. Changing the names is not enough.
- New checklist items must be yes/no questions about documents. Anything that requires judging a case belongs to an attorney, not here.
- Every statement in `knowledge/` needs a primary source and a date.
- Do not copy material from law firms' client packets or templates; much of it is confidential or copyrighted.

## License

Copyright (C) 2026 the NIW prep agent contributors.

This project is free software: you can redistribute it and modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. If you distribute a modified version, it must be released under the same license. See [`LICENSE`](LICENSE).

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. It is not legal advice.
