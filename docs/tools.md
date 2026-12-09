# Reading tools

The agent turns each of your files into plain text on your own computer. A script then looks for every quotation in that text. This is how a made-up or misread quotation gets caught.

Two free tools do the reading. `scripts/make_text.py` uses them. It never installs anything, and it uses no network.

| Tool | What it does | Needed for |
|---|---|---|
| Poppler (`pdftotext`, `pdfinfo`, `pdftoppm`) | Reads the text stored in a PDF. Turns a PDF page into an image. | Every PDF |
| Tesseract | Reads the words in a scan or a photo (OCR). | Scanned PDFs, photos, screenshots |

Word files (`.docx`), saved web pages, emails (`.eml`) and plain text need no tool.

## Install

Run `python3 scripts/make_text.py --check`. It prints what is missing and the command for your system. The agent asks you before it runs that command.

| System | Command |
|---|---|
| macOS with Homebrew | `brew install poppler tesseract tesseract-lang` |
| Debian or Ubuntu | `sudo apt install poppler-utils tesseract-ocr` |
| Fedora | `sudo dnf install poppler-utils tesseract tesseract-osd` |
| Windows | `winget install -e --id oschwartz10612.Poppler` and `winget install -e --id tesseract-ocr.tesseract` |

These package names were checked against each package index on 2026-12-09. Only the macOS line was run. If a name has changed, search your package manager for "poppler" and "tesseract".

**Other languages.** Tesseract reads English by default. For other languages it needs language data, then `--lang`:

| System | Language data |
|---|---|
| macOS | `tesseract-lang` (above) holds all languages |
| Debian or Ubuntu | one package per language, such as `tesseract-ocr-chi-sim` |
| Fedora | one package per language, such as `tesseract-langpack-chi_sim` |

```
python3 scripts/make_text.py --lang eng+chi_sim
```

`tesseract --list-langs` shows what is installed.

## Use

```
python3 scripts/make_text.py --check        # which tools are here
python3 scripts/make_text.py                # make or refresh the text copies
python3 scripts/make_text.py --crosscheck   # also compare each PDF's stored text with the page image
python3 scripts/textmatch.py "exact words" workspace/text/cv.pdf.txt    # is this quotation in this file?
```

Text copies go to `workspace/text/`, one per file, with pages separated by a form feed. `workspace/text/manifest.json` says how each page was read.

## What can go wrong, and what the scripts do about it

These come from tests on made-up documents, on 2026-12-09.

| Problem | What was seen | Guard |
|---|---|---|
| A blurry or small scan | At 60 dots per inch, "13 JUN 2031" was read as "15 JUN 2081", and "Mariko" as "Marko" | The script marks pages it found hard to read. A pass or a fail cannot rest on them unless you read the line from the paper yourself |
| Look-alike characters | `O0l1I` came back as `OO11I` | Nothing is ever "corrected". If the agent's eyes and the OCR differ, the item is `unknown` |
| OCR confidence is only a hint | A wrong word scored 90. A correct amount scored 77 | High confidence is not treated as proof. Names, dates and numbers from scans are compared twice |
| A sideways page | Garbage text, with no error | Tesseract's orientation data (`osd`) is used when installed |
| Two columns | A sentence was not found in one reading order | Both reading orders are kept and searched |
| A word split at a line end | "Okonkwo-Reyes" became "OkonkwoReyes" in one reading order | Same |
| Hidden text in a PDF | A PDF's stored text held a different date and amount from the visible page | `--crosscheck` lists pages where the numbers differ |
| Right-to-left and Indic scripts | Arabic and Persian came out in reversed word order. Hindi lost vowel signs | Quote the certified translation, and say the original was not verified |

## What matching ignores, and what it never ignores

A quotation matches when the same characters appear in the same order. Only storage differences are ignored: line breaks, curly or straight quotation marks, long or short dashes, ligatures, invisible characters, and a hyphen at a line end.

Digits, letters, capital letters and punctuation are never changed. A near match is never accepted. `0` does not match `O`. `2021` does not match `2012`.

## Safety

- Never use a website or an online service to convert or read a document.
- Text copies can hold ID numbers. They stay in `workspace/text/`, which git ignores. Delete the folder when you are done.
- Install tools only with your system's package manager.
- A found quotation shows that the words are in the file. It does not show that the words prove the point. That still needs a reader.
