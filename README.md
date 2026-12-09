<p align="center">
  <img src="docs/assets/logo.svg" width="96" height="96" alt="">
</p>

<h1 align="center">NIW prep agent</h1>

<p align="center">
  Let an AI agent check your EB-2 NIW documents before you file.
</p>

<p align="center">
  <a href="https://github.com/irisma00/niw-prep-agent/stargazers"><img src="https://img.shields.io/github/stars/irisma00/niw-prep-agent?style=flat&logo=github&logoColor=e2e8f0&label=stars&labelColor=0f172a&color=334155" alt="Stars"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPL--3.0-334155?style=flat&labelColor=0f172a" alt="License: GPL 3.0"></a>
  <a href="checklist/checklist.yaml"><img src="https://img.shields.io/badge/checks-132-334155?style=flat&labelColor=0f172a" alt="132 checks"></a>
  <a href="knowledge/sources.md"><img src="https://img.shields.io/badge/rules%20read-Dec%202026-334155?style=flat&labelColor=0f172a" alt="Rules read from official pages in December 2026"></a>
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-it-catches">What it catches</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="docs/what-to-collect.md">What to collect</a> ·
  <a href="docs/build-your-record.md">Build your record</a> ·
  <a href="#contributing">Contributing</a>
</p>

<p align="center">
  <img src="docs/assets/demo.svg" width="760" alt="A short chat. A newcomer asks what to collect. The agent asks a few questions, writes a list, and will not say if it is enough to apply.">
</p>

<p align="center"><sub>From a test run with a made-up applicant, shortened. <a href="docs/demo/collect-list.md">See the full list it wrote.</a></sub></p>

Put copies of your files in a folder. Answer a few questions. The agent tells you what is missing, what does not match, and what you may have missed. It quotes the exact text behind every finding, so you can check it yourself.

> [!WARNING]
> **Read this first.**
> - **This is not legal advice.** The agent does not say if you qualify. It does not write your statements or letters. It does not fill in forms. It does not replace a lawyer.
> - **Privacy is not guaranteed.** What the agent reads goes to your AI provider. The agent can also make mistakes.
> - **Be careful.** Use copies only. Black out ID numbers, birth dates and addresses. Keep anything sensitive out of the folder.
> - **No warranty.** This is a first version. The checklist may have gaps. You are responsible for what you file.

## Quick start

1. Clone the repo.
   ```
   git clone https://github.com/irisma00/niw-prep-agent.git
   ```
2. Put copies of your files in `workspace/inbox/`. Black out ID numbers first.
3. Open the folder with an AI coding agent, such as Claude Code, Codex or Cursor.
4. Say **"Start."**

The agent may ask to install two free tools that read PDFs and scans on your computer. [What they are.](docs/tools.md)

**No files yet?** Say **"I'm new. What do I need to collect?"** The agent asks a few questions and writes a list for you. You can also read the [list of what to collect](docs/what-to-collect.md).

**Not ready yet?** Read [how people build a record over time](docs/build-your-record.md), and what proof to save as you go. It is general information, not advice on your case.

## What it catches

USCIS can now deny a petition with missing evidence without asking for more first ([source](knowledge/sources.md)). So it pays to get it right before you file. The agent looks for problems like these:

- Your name is spelled differently on your passport, diploma and papers.
- An award you won was paid for by a federal agency, and you did not know.
- Your CV says you won an award. The public record names your advisor.
- An "independent" recommender has written papers with you.
- You say a company uses your tool. The proof never names your tool.
- A transcript is marked unofficial. A translation is not certified. A link is dead.
- A form has a blank item, or an answer that does not match your documents.
- The fee amount is wrong, or the payment is a kind USCIS no longer takes.
- A paper, degree or award is dated after your filing date.

See all 132 checks in [`checklist/checklist.yaml`](checklist/checklist.yaml).

## How it works

```mermaid
flowchart LR
    A[Your files] --> B[Scan]
    B --> C[Public lookups]
    C --> D[Questions for you]
    D --> E[132 checks]
    E --> F[Report]
    E --> G[Questions for your lawyer]
```

- **It reads first and asks later.** It does not ask what your files already answer.
- **It does not guess.** If it cannot read part of a file, it says so.
- **It shows its proof.** Every finding quotes its source.
- **A script checks the proof.** Each file is turned into text on your computer. A script then looks for every quote in that text, word for word. A quote that is not there is refused. See [how](docs/tools.md).
- **It uses official pages.** It reads fees and form dates from USCIS, not from memory. See the [pages it uses](knowledge/uscis-links.md).
- **It knows its limits.** Legal questions go on a list for your lawyer.

When it is done, you get these files in `workspace/out/`:

| File | What it is |
|---|---|
| `report.md` | What is ready, what is missing, and what to do next |
| `attorney-questions.md` | Questions for your lawyer |
| `collect-list.md` | What to gather, if you are new |
| `*.json` | The data behind the report |

Add more files and run it again at any time.

## Your data

The agent is told to:

- Write only in `workspace/`. Git ignores that folder, so it cannot be pushed by mistake.
- Ask before it searches the web.
- Leave ID numbers, birth dates and addresses out of what it writes.
- Never upload your files to a website, and read scans with tools on your computer only.

These are instructions, not guarantees. Your AI provider still gets what the agent reads. Check its data terms first.

<details>
<summary><b>What is in this repo</b></summary>

| Path | What it is |
|---|---|
| `AGENTS.md` | The agent's instructions |
| `spec/` | One file per step, plus the rules on legal advice |
| `docs/what-to-collect.md` | A starting list for newcomers |
| `docs/build-your-record.md` | Ways to build a record over time, and the proof to save |
| `checklist/` | The 132 checks |
| `knowledge/` | Quotes from USCIS and federal rules, with links and dates |
| `schemas/` | The format of the output files |
| `rubric/` | How to test the agent |
| `tests/` | A made-up set of files with planted mistakes, and the answer key |
| `docs/tools.md` | The free tools that read PDFs and scans on your computer |
| `scripts/` | Small tools: list your files, turn them into text, check a run, score a test run, test the checker, check this repo |
| `workspace/` | Your files and results. Never committed. |

</details>

## Status

This is the first version, [0.1.0](CHANGELOG.md). It was tested on made-up applicants with one AI agent. It is built for researchers and engineers. It has some checks for founders. It does not cover the separate route for doctors in shortage areas. If USCIS sends you a notice, the agent can compare it with what you filed and show the due date. It does not help write a reply.

Rules change. Check fees and form dates on [uscis.gov](https://www.uscis.gov/i-140) before you file.

## Contributing

Ideas and fixes are welcome. [Open an issue](https://github.com/irisma00/niw-prep-agent/issues) or read [CONTRIBUTING.md](CONTRIBUTING.md).

Never post anything from a real case. That means no names, case numbers or documents.

If this helped you, please star the repo. It helps others find it.

## License

[GPL 3.0](LICENSE). You may use and change this project. If you share a changed version, it must stay under GPL 3.0.

There is no warranty. This is not legal advice.

Copyright (C) 2026 the NIW prep agent contributors.
