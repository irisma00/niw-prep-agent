#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""Make a local text copy of every file in the inbox. Standard library only.

Usage:
  python3 scripts/make_text.py --check        say which tools are missing, and how to install them
  python3 scripts/make_text.py                make or refresh the text copies
  python3 scripts/make_text.py --lang eng+chi_sim     OCR languages (Tesseract names)
  python3 scripts/make_text.py --crosscheck   also compare each PDF's text layer with the page image
  python3 scripts/make_text.py --workspace DIR   use DIR in place of workspace/

Each file in workspace/inbox/ gets a text copy at workspace/text/<same path>.txt,
with pages separated by a form feed. workspace/text/manifest.json records, for
each file, its hash and how the text of each page was obtained. Quotations are
copied from these text copies, and check_done.py looks for them there.

Everything runs on this computer. Nothing is uploaded and no network is used.
The script prints no file contents. Text copies can hold ID numbers, so they
stay in workspace/text/, which git ignores.

It uses these tools when they are installed, and tells you when one is needed:
  pdftotext, pdfinfo, pdftoppm   (Poppler)    text and page images from PDFs
  tesseract                                   reading scans and photos (OCR)
It never installs anything itself.
"""
import argparse
import csv
import datetime
import email
import email.policy
import hashlib
import html.parser
import io
import json
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path
from xml.etree import ElementTree

sys.dont_write_bytecode = True  # leave no __pycache__ behind

ROOT = Path(__file__).resolve().parent.parent
SKIP_NAMES = {".gitkeep", ".DS_Store", "Thumbs.db"}
IMAGE_TYPES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp", ".gif", ".webp", ".heic", ".heif"}
PLAIN_TYPES = {".txt", ".md", ".csv", ".tsv", ".json", ".xml"}
MIN_LAYER_CHARS = 25   # fewer visible characters than this on a PDF page means it is a scan
DPI = 300
LOW_CONFIDENCE = 75    # mean word confidence below this: the page cannot support a pass or a fail
SMALL_IMAGE = 1200     # longer side in pixels below this: treat as low resolution
TIMEOUT = 180


def run(args):
    try:
        done = subprocess.run(args, capture_output=True, timeout=TIMEOUT)
    except (OSError, subprocess.SubprocessError) as error:
        return 1, b"", str(error).encode()
    return done.returncode, done.stdout, done.stderr


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            sha.update(block)
    return sha.hexdigest()


# ------------------------------------------------------------------ tools ---

def find_tools():
    tools = {name: shutil.which(name) for name in ("pdftotext", "pdfinfo", "pdftoppm", "tesseract")}
    tools["sips"] = shutil.which("sips")  # macOS, for HEIC photos
    tools["heif-convert"] = shutil.which("heif-convert") or shutil.which("heif-dec")
    return tools


def tesseract_languages():
    code, out, _ = run(["tesseract", "--list-langs"])
    if code != 0:
        return set()
    return {line.strip() for line in out.decode("utf-8", "replace").splitlines()[1:] if line.strip()}


def install_help(missing):
    """Return the lines to show the user. Names come from each package manager's own index."""
    system = platform.system()
    poppler = any(t in missing for t in ("pdftotext", "pdfinfo", "pdftoppm"))
    ocr = "tesseract" in missing
    lines = []
    if system == "Darwin":
        names = (["poppler"] if poppler else []) + (["tesseract", "tesseract-lang"] if ocr else [])
        lines.append("brew install " + " ".join(names))
        lines.append("(Homebrew itself comes from https://brew.sh if it is not installed.)")
    elif system == "Windows":
        if poppler:
            lines.append("winget install -e --id oschwartz10612.Poppler")
        if ocr:
            lines.append("winget install -e --id tesseract-ocr.tesseract")
    elif shutil.which("apt-get"):
        names = (["poppler-utils"] if poppler else []) + (["tesseract-ocr"] if ocr else [])
        lines.append("sudo apt install " + " ".join(names))
        if ocr:
            lines.append("(Other languages: one package each, such as tesseract-ocr-chi-sim.)")
    elif shutil.which("dnf"):
        names = (["poppler-utils"] if poppler else []) + (["tesseract", "tesseract-osd"] if ocr else [])
        lines.append("sudo dnf install " + " ".join(names))
        if ocr:
            lines.append("(Other languages: one package each, such as tesseract-langpack-chi_sim.)")
    else:
        lines.append("Install Poppler and Tesseract with your system's package manager.")
    return lines


def report_tools(tools, languages, wanted_langs):
    missing = [name for name in ("pdftotext", "pdfinfo", "pdftoppm", "tesseract") if not tools[name]]
    for name in ("pdftotext", "pdfinfo", "pdftoppm", "tesseract"):
        print(f"  {name:<10} {'found' if tools[name] else 'MISSING'}")
    if tools["tesseract"]:
        print(f"  OCR languages installed: {', '.join(sorted(languages)) or 'none'}")
        absent = [lang for lang in wanted_langs.split("+") if lang not in languages]
        if absent:
            print(f"  OCR language data MISSING for: {', '.join(absent)}")
    if missing:
        print("\nTo install what is missing, ask the user first, then run:")
        for line in install_help(missing):
            print("  " + line)
        print("Use only the package manager above. Do not use an online converter or OCR website.")
    return missing


# -------------------------------------------------------------- extractors ---

def ocr_image(image, lang, use_osd):
    """Return (text, mean confidence, low-confidence word count, (width, height)) or None."""
    with tempfile.TemporaryDirectory() as tmp:
        base = str(Path(tmp) / "page")
        args = ["tesseract", str(image), base, "-l", lang, "--psm", "1" if use_osd else "3", "txt", "tsv"]
        code, _, _ = run(args)
        if code != 0:
            return None
        text = Path(base + ".txt").read_text(encoding="utf-8", errors="replace")
        scores, size = [], (0, 0)
        with open(base + ".tsv", encoding="utf-8", errors="replace", newline="") as handle:
            for row in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE):
                try:
                    if row["level"] == "1":
                        size = (int(row["width"]), int(row["height"]))
                    conf = float(row["conf"])
                except (KeyError, ValueError, TypeError):
                    continue
                if conf >= 0 and (row.get("text") or "").strip():
                    scores.append(conf)
        mean = round(sum(scores) / len(scores), 1) if scores else 0.0
        return text.replace("\f", "").strip(), mean, sum(1 for s in scores if s < 60), size


def numbers_in(text):
    return set(re.findall(r"\d[\d,.]*\d|\d", text))


def pdf_pages(path, tools, lang, use_osd, crosscheck):
    """Return (pages, layout_pages, records). pages: list of text, one per page."""
    if not (tools["pdftotext"] and tools["pdfinfo"]):
        return None, None, [{"page": 1, "method": "none", "note": "needs pdftotext and pdfinfo (Poppler)"}]
    code, out, err = run(["pdfinfo", str(path)])
    if code != 0:
        why = "password-protected" if b"password" in err.lower() else "pdfinfo could not open it"
        return None, None, [{"page": 1, "method": "none", "note": why}]
    found = re.search(rb"^Pages:\s+(\d+)", out, re.M)
    count = int(found.group(1)) if found else 0
    pages, layouts, records = [], [], []
    for number in range(1, count + 1):
        span = ["-f", str(number), "-l", str(number), "-enc", "UTF-8", str(path), "-"]
        _, plain, _ = run(["pdftotext"] + span)
        _, layout, _ = run(["pdftotext", "-layout"] + span)
        plain = plain.decode("utf-8", "replace").replace("\f", "").strip()
        layout = layout.decode("utf-8", "replace").replace("\f", "").strip()
        visible = len(re.sub(r"\s", "", plain))
        record = {"page": number, "method": "text_layer", "chars": visible}
        needs_image = visible < MIN_LAYER_CHARS or crosscheck
        seen = None
        if needs_image and tools["pdftoppm"] and tools["tesseract"]:
            with tempfile.TemporaryDirectory() as tmp:
                base = str(Path(tmp) / "p")
                run(["pdftoppm", "-r", str(DPI), "-png", "-f", str(number), "-l", str(number), "-singlefile", str(path), base])
                if Path(base + ".png").exists():
                    seen = ocr_image(base + ".png", lang, use_osd)
        if visible < MIN_LAYER_CHARS:
            if seen:
                plain, layout = seen[0], seen[0]
                record = {"page": number, "method": "ocr", "rendered_dpi": DPI, "chars": len(re.sub(r"\s", "", plain)),
                          "mean_conf": seen[1], "low_conf_words": seen[2]}
            else:
                record = {"page": number, "method": "none", "chars": visible,
                          "note": "scanned page; needs pdftoppm and tesseract"}
        elif crosscheck and seen:
            only_layer = sorted(n for n in numbers_in(plain) - numbers_in(seen[0]) if len(re.sub(r"\D", "", n)) >= 3)
            only_page = sorted(n for n in numbers_in(seen[0]) - numbers_in(plain) if len(re.sub(r"\D", "", n)) >= 3)
            if only_layer or only_page:
                record["layer_differs_from_image"] = {"numbers_only_in_text_layer": len(only_layer),
                                                      "numbers_only_on_page_image": len(only_page)}
        pages.append(plain)
        layouts.append(layout)
        records.append(record)
    return pages, layouts, records


def image_text(path, tools, lang, use_osd):
    if not tools["tesseract"]:
        return None, [{"page": 1, "method": "none", "note": "image; needs tesseract"}]
    source, tmp = path, None
    if path.suffix.lower() in (".heic", ".heif"):
        tmp = tempfile.TemporaryDirectory()
        target = Path(tmp.name) / "photo.png"
        if tools["sips"]:
            run(["sips", "-s", "format", "png", str(path), "--out", str(target)])
        elif tools["heif-convert"]:
            run([tools["heif-convert"], str(path), str(target)])
        if not target.exists():
            tmp.cleanup()
            return None, [{"page": 1, "method": "none", "note": "HEIC photo; convert it to PNG or JPEG first"}]
        source = target
    seen = ocr_image(source, lang, use_osd)
    if tmp:
        tmp.cleanup()
    if not seen:
        return None, [{"page": 1, "method": "none", "note": "tesseract could not read it"}]
    record = {"page": 1, "method": "ocr", "pixels": list(seen[3]), "chars": len(re.sub(r"\s", "", seen[0])),
              "mean_conf": seen[1], "low_conf_words": seen[2]}
    if max(seen[3]) < SMALL_IMAGE:
        record["low_resolution"] = True
    return [seen[0]], [record]


WORD_NS = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def docx_text(path):
    """Text of a Word file, headers first (a letterhead often sits in the header)."""
    parts = []
    try:
        with zipfile.ZipFile(path) as archive:
            names = archive.namelist()
            order = sorted(n for n in names if re.match(r"word/header\d*\.xml", n)) + ["word/document.xml"] + \
                sorted(n for n in names if re.match(r"word/(footer\d*|footnotes|endnotes)\.xml", n))
            for name in order:
                if name not in names:
                    continue
                root = ElementTree.fromstring(archive.read(name))
                for paragraph in root.iter(WORD_NS + "p"):
                    line = []
                    for node in paragraph.iter():
                        if node.tag == WORD_NS + "t":
                            line.append(node.text or "")
                        elif node.tag in (WORD_NS + "tab",):
                            line.append("\t")
                        elif node.tag in (WORD_NS + "br", WORD_NS + "cr"):
                            line.append("\n")
                    if "".join(line).strip():
                        parts.append("".join(line))
    except (zipfile.BadZipFile, ElementTree.ParseError, KeyError, OSError):
        return None
    return "\n".join(parts)


class _Strip(html.parser.HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in ("p", "br", "div", "tr", "li", "h1", "h2", "h3", "h4", "td"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def html_text(raw):
    parser = _Strip()
    parser.feed(raw)
    return re.sub(r"\n\s*\n+", "\n\n", "".join(parser.out)).strip()


def eml_text(path):
    message = email.message_from_bytes(path.read_bytes(), policy=email.policy.default)
    head = [f"{name}: {message.get(name, '')}" for name in ("From", "To", "Cc", "Date", "Subject")]
    body = message.get_body(preferencelist=("plain", "html"))
    text = body.get_content() if body else ""
    if body and body.get_content_type() == "text/html":
        text = html_text(text)
    return "\n".join(head) + "\n\n" + text


def extract(path, tools, lang, use_osd, crosscheck):
    """Return (pages, layout_pages or None, page records)."""
    kind = path.suffix.lower()
    if kind == ".pdf":
        return pdf_pages(path, tools, lang, use_osd, crosscheck)
    if kind in IMAGE_TYPES:
        pages, records = image_text(path, tools, lang, use_osd)
        return pages, None, records
    text = None
    if kind == ".docx":
        text = docx_text(path)
    elif kind in (".html", ".htm"):
        text = html_text(path.read_text(encoding="utf-8", errors="replace"))
    elif kind == ".eml":
        try:
            text = eml_text(path)
        except Exception:  # a malformed message is reported as unreadable, not as a crash
            text = None
    elif kind in PLAIN_TYPES:
        text = path.read_text(encoding="utf-8", errors="replace")
    if text is None:
        return None, None, [{"page": 1, "method": "none", "note": f"no reader for {kind or 'this'} files; save it as PDF"}]
    return [text], None, [{"page": 1, "method": "plain", "chars": len(re.sub(r"\s", "", text))}]


def text_source(records):
    methods = {r["method"] for r in records}
    if methods == {"none"}:
        return "none"
    if len(methods - {"none"}) > 1:
        return "mixed"
    return (methods - {"none"}).pop()


# -------------------------------------------------------------------- main ---

def main():
    parser = argparse.ArgumentParser(description="Make local text copies of the inbox files.")
    parser.add_argument("--workspace", default=str(ROOT / "workspace"))
    parser.add_argument("--lang", default="eng", help="Tesseract language names joined by +, for example eng+chi_sim")
    parser.add_argument("--check", action="store_true", help="only report which tools are installed")
    parser.add_argument("--crosscheck", action="store_true", help="compare each PDF text layer with its page image")
    parser.add_argument("--force", action="store_true", help="make every text copy again")
    args = parser.parse_args()

    workspace = Path(args.workspace).resolve()
    inbox, text_dir = workspace / "inbox", workspace / "text"
    tools = find_tools()
    languages = tesseract_languages() if tools["tesseract"] else set()

    print("Tools on this computer:")
    missing = report_tools(tools, languages, args.lang)
    if args.check:
        return 3 if missing else 0
    if tools["tesseract"] and any(lang not in languages for lang in args.lang.split("+")):
        print("\nInstall the missing OCR language data, or choose other languages with --lang.")
        return 3

    if not inbox.is_dir():
        print(f"\n{inbox} is not a folder.")
        return 1
    files = sorted(p for p in inbox.rglob("*") if p.is_file() and p.name not in SKIP_NAMES)
    manifest_path = text_dir / "manifest.json"
    old = {}
    if manifest_path.exists() and not args.force:
        try:
            old = {entry["path"]: entry for entry in json.loads(manifest_path.read_text(encoding="utf-8"))["files"]}
        except (json.JSONDecodeError, KeyError, TypeError):
            old = {}

    use_osd = "osd" in languages
    entries, by_hash, kept = [], {}, set()
    for number, path in enumerate(files, 1):
        rel = path.relative_to(inbox).as_posix()
        name = f"workspace/inbox/{rel}"
        sha = digest(path)
        target = text_dir / (rel + ".txt")
        layout_target = text_dir / (rel + ".layout.txt")
        previous = old.get(name)
        unreadable_before = previous and previous.get("text_source") == "none"
        if previous and previous.get("sha256") == sha and not unreadable_before and (target.exists() or not previous.get("text")):
            entry = previous
        elif sha in by_hash and by_hash[sha].get("text"):
            first = by_hash[sha]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(workspace / Path(first["text"]).relative_to("workspace"), target)
            entry = dict(first, path=name, text=f"workspace/text/{rel}.txt", same_as=first["path"])
            entry.pop("layout_text", None)
        else:
            print(f"  [{number}/{len(files)}] reading {rel}", flush=True)
            pages, layouts, records = extract(path, tools, args.lang, use_osd, args.crosscheck)
            entry = {"path": name, "sha256": sha, "size": path.stat().st_size,
                     "text_source": text_source(records), "pages": records}
            if pages is not None:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text("\f".join(pages), encoding="utf-8")
                entry["text"] = f"workspace/text/{rel}.txt"
                if layouts and any(a != b for a, b in zip(pages, layouts)):
                    layout_target.write_text("\f".join(layouts), encoding="utf-8")
                    entry["layout_text"] = f"workspace/text/{rel}.layout.txt"
        by_hash.setdefault(sha, entry)
        entries.append(entry)
        for key in ("text", "layout_text"):
            if entry.get(key):
                kept.add((workspace / Path(entry[key]).relative_to("workspace")).resolve())

    # remove text copies of files that are no longer in the inbox
    if text_dir.is_dir():
        for stale in text_dir.rglob("*.txt"):
            if stale.resolve() not in kept:
                stale.unlink()

    text_dir.mkdir(parents=True, exist_ok=True)
    manifest = {"made_on": datetime.date.today().isoformat(), "ocr_languages": args.lang,
                "low_confidence_below": LOW_CONFIDENCE, "files": entries}
    manifest_path.write_text(json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    # ---- summary: names and counts only, never contents
    count = {"text_layer": 0, "ocr": 0, "plain": 0, "mixed": 0, "none": 0}
    for entry in entries:
        count[entry["text_source"]] += 1
    print(f"\n{len(entries)} file(s). Text layer: {count['text_layer']}. Read by OCR: {count['ocr']}. "
          f"Part text, part OCR: {count['mixed']}. Plain text: {count['plain']}. No text copy: {count['none']}.")
    weak = [(e["path"], p["page"], p.get("mean_conf")) for e in entries for p in e["pages"]
            if p["method"] == "ocr" and (p.get("mean_conf", 100) < LOW_CONFIDENCE or p.get("low_resolution"))]
    if weak:
        print(f"\n{len(weak)} scanned page(s) were hard to read. A pass or a fail cannot rest on them.")
        print("Look at each page yourself, and ask the user for a clearer copy:")
        for path, page, conf in weak:
            print(f"  - {path} page {page} (confidence {conf})")
    unread = [(e["path"], e["pages"][0].get("note", "")) for e in entries if e["text_source"] == "none"]
    if unread:
        print(f"\n{len(unread)} file(s) have no text copy:")
        for path, note in unread:
            print(f"  - {path}: {note}")
    partial = [(e["path"], [p["page"] for p in e["pages"] if p["method"] == "none"]) for e in entries
               if e["text_source"] != "none" and any(p["method"] == "none" for p in e["pages"])]
    for path, pages in partial:
        print(f"  - {path}: no text for page(s) {', '.join(map(str, pages))}")
    differs = [(e["path"], p["page"]) for e in entries for p in e["pages"] if p.get("layer_differs_from_image")]
    if differs:
        print(f"\n{len(differs)} page(s) where the stored text and the page image show different numbers.")
        print("Open each page and read it yourself. Tell the user which file it is:")
        for path, page in differs:
            print(f"  - {path} page {page}")
    print(f"\nWrote {manifest_path.relative_to(workspace.parent) if workspace.parent in manifest_path.parents else manifest_path}")
    needs_tools = any("needs" in p.get("note", "") for e in entries for p in e["pages"])
    return 3 if needs_tools else 0


if __name__ == "__main__":
    sys.exit(main())
