<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">NIW prep agent</h1>

<p align="center">
  Turn your AI coding agent into a document clerk for your EB-2 National Interest Waiver petition.
</p>

<p align="center">
  <a href="https://github.com/irisma00/niw-prep-agent/actions/workflows/validate.yml"><img src="https://github.com/irisma00/niw-prep-agent/actions/workflows/validate.yml/badge.svg" alt="checks"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-blue" alt="License: GPL 3.0"></a>
  <a href="https://github.com/irisma00/niw-prep-agent/stargazers"><img src="https://img.shields.io/github/stars/irisma00/niw-prep-agent?style=flat" alt="GitHub stars"></a>
  <a href="https://github.com/irisma00/niw-prep-agent/forks"><img src="https://img.shields.io/github/forks/irisma00/niw-prep-agent?style=flat" alt="GitHub forks"></a>
  <a href="https://github.com/irisma00/niw-prep-agent/issues"><img src="https://img.shields.io/github/issues/irisma00/niw-prep-agent" alt="Open issues"></a>
  <a href="https://github.com/irisma00/niw-prep-agent/commits/main"><img src="https://img.shields.io/github/last-commit/irisma00/niw-prep-agent" alt="Last commit"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-it-catches">What it catches</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="docs/what-to-collect.md">What to collect</a> ·
  <a href="#contributing">Contributing</a>
</p>

<p align="center">
  <img src="docs/assets/demo.svg" width="760" alt="A short session: a newcomer asks what to collect, the agent asks a few questions, writes a list ordered by who has to act, and declines to say whether it is enough to apply.">
</p>

<p align="center"><sub>From a test run with an invented applicant, shortened. The full list it wrote is in <a href="docs/demo/collect-list.md">docs/demo</a>.</sub></p>

You put copies of your files in a folder and answer a few questions. The agent reads everything, looks up what is public, and tells you which documents are missing, which ones disagree with each other, and which facts you may have overlooked. Every finding quotes the exact text it is based on, so you can check it yourself.

> [!WARNING]
> **Read this before you use it.**
> - **No legal advice.** This project and the agent it instructs do not give legal advice or legal suggestions of any kind. The agent does not judge whether you qualify, does not write or coach your personal statement, petition letter or recommendation letters, and does not fill in forms. Nothing it produces replaces a licensed immigration attorney.
> - **Privacy is not guaranteed.** Everything the agent reads is sent to the company that runs your AI model and may be stored or reviewed under that company's terms. The rules here are instructions, not technical safeguards: an AI agent can make mistakes or fail to follow them.
> - **Use it with caution.** Never put a document where the agent can reach it unless you accept that risk. Add copies only, black out ID numbers, dates of birth and addresses first, and keep out of the folder anything you cannot afford to have exposed.
> - **No warranty.** This is an initial version with limited testing. The checklist may be incomplete or out of date, and you are responsible for what you file.

## Quick start

1. Clone this repository.
   ```
   git clone https://github.com/irisma00/niw-prep-agent.git
   ```
2. Put **copies** of what you have into `workspace/inbox/`: passport page, diplomas, transcripts, CV, papers, award letters, any letters or drafts. Black out ID numbers, dates of birth and addresses first. Any folder structure works, zips included.
3. Open the folder with an AI coding agent that can read files and browse the web. Claude Code, Codex, Cursor and similar tools read `AGENTS.md` automatically.
4. Say **"Start."**

**Nothing collected yet?** Skip step 2 and say **"I'm new. What do I need to collect?"** The agent asks a few questions and writes a list for your situation. Or read [what to collect](docs/what-to-collect.md) without running anything.

## What it catches

Since August 2026, USCIS policy says a petition missing required evidence may be denied without first being asked for more ([source](knowledge/sources.md)). These are the kinds of things applicants find out too late:

- Your passport says one name, your diploma another, and your papers a third, and nothing in the package ties them together.
- A university award you listed by its name turns out to be paid for by a federal agency, and you never mentioned it.
- An award is publicly listed under your supervisor's name, but your CV says you won it.
- A recommender described as independent has co-authored with you or your lab-mates.
- A statement says a company uses your tool, but the exhibit it cites never names your tool.
- A transcript was printed before your degree was awarded, a translation has no certification, a web link you cited now goes somewhere else.
- A paper, degree or award is dated after the day you plan to file.

The full list is in [`checklist/checklist.yaml`](checklist/checklist.yaml): 86 yes/no items.

## How it works

```mermaid
flowchart LR
    A[Your files] --> B[Scan]
    B --> C[Public lookups]
    C --> D[Questions for you]
    D --> E[86 checks]
    E --> F[Report]
    E --> G[Questions for your attorney]
```

- **It reads before it asks.** If your CV is in the folder, it will not ask where you went to school.
- **It quotes its evidence.** Every pass, every problem and every answer about a rule comes with the exact words and where they are.
- **It checks the official pages.** Fees, form editions and addresses are read from USCIS on the day, not from memory. The pages it uses are listed in [`knowledge/uscis-links.md`](knowledge/uscis-links.md).
- **It knows where to stop.** Anything that needs legal judgment goes into one list for your attorney.

When it finishes, `workspace/out/` holds:

| File | What it is |
|---|---|
| `report.md` | What is ready, what is missing, what conflicts, and who needs to do what |
| `attorney-questions.md` | Questions for your lawyer |
| `collect-list.md` | For newcomers: what to gather and who to ask |
| `profile.json`, `ledger.json`, `status.json` | The underlying data |

Add files and run it again whenever you like; it picks up where it left off.

## What the agent is told to do with your data

See the warning above: none of this is a guarantee.

- It writes only inside `workspace/`, which is ignored by git so that it cannot be committed or pushed by accident.
- It asks before any web search, and searches only public terms such as your name, paper titles and award names. You can decline; it will list what to check by hand.
- It does not copy ID numbers, dates of birth or addresses into its output.
- It does not upload your documents to any website. Your AI provider still receives whatever the agent reads; check that provider's data terms before you start.

<details>
<summary><b>What is in this repository</b></summary>

| Path | Purpose |
|---|---|
| `AGENTS.md` | The agent's instructions |
| `spec/` | One file per phase, plus the line between document prep and legal advice |
| `docs/what-to-collect.md` | The starting list for newcomers |
| `checklist/` | The checklist the agent runs against your documents |
| `knowledge/` | Facts from USCIS and federal regulations, each quoted with its source and the date checked, plus the list of official pages the agent re-checks |
| `schemas/` | Formats of the output files |
| `rubric/` | How to test that an agent follows these instructions, with one invented newcomer as a test case |
| `scripts/` | A completeness check for a run, and a consistency check for this repository |
| `workspace/` | Your files and results; never committed |

</details>

## Status

Initial version, [0.1.0](CHANGELOG.md). It has been run end to end on invented applicants with one AI coding agent. It has not been tested across other agents, and it is built around researchers and engineers; entrepreneurs, physicians and responses to requests for evidence are not covered yet.

Rules change. Everything in `knowledge/` carries the date it was checked. Always confirm fees and form editions on [uscis.gov](https://www.uscis.gov/i-140) before you file.

## Contributing

Feedback and suggestions are welcome. If a check would have saved you trouble, a rule has changed, or the agent did something it should not, [open an issue](https://github.com/irisma00/niw-prep-agent/issues) or read [CONTRIBUTING.md](CONTRIBUTING.md).

Never include anything from a real case, your own included: no names, case numbers, letters, statements or exhibits.

If this project helped you, a star helps other applicants find it.

## License

Copyright (C) 2026 the NIW prep agent contributors.

This project is free software: you can redistribute it and modify it under the terms of the GNU General Public License, version 3, as published by the Free Software Foundation. If you distribute a modified version, it must be released under the same license. See [`LICENSE`](LICENSE).

It is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. It is not legal advice.
