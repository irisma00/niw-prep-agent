#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Copyright (C) 2026 the NIW prep agent contributors
"""Is this quotation in this text, word for word? Standard library only.

Usage: python3 scripts/textmatch.py "QUOTE" file.txt [file.txt ...]

Used by check_done.py. A quotation matches when the same characters appear in
the same order. Only these differences are ignored, because they come from how
a file is stored and not from what it says:

  - line breaks and runs of spaces
  - curly or straight quotation marks, long or short dashes
  - ligatures and full-width forms (Unicode NFKC)
  - invisible characters
  - a word split by a hyphen at the end of a line
  - spaces next to Chinese, Japanese or Korean characters

Digits, letters, capital letters and punctuation are never changed, and a
near match is never accepted. "0" does not match "O". "2021" does not match
"2012".
"""
import difflib
import re
import sys
import unicodedata

DASHES = "­‐‑‒–—―−﹘﹣－"
SINGLE = "‘’‚‛′ʼ´`"
DOUBLE = "“”„‟″«»"
TABLE = {ord(c): "-" for c in DASHES if c != "­"}
TABLE.update({ord(c): "'" for c in SINGLE})
TABLE.update({ord(c): '"' for c in DOUBLE})
TABLE[0x00AD] = None  # soft hyphen
INVISIBLE = re.compile("[​-‏‪-‮⁠-⁤⁦-⁩﻿]")
CJK = "⺀-〿぀-ヿ㐀-䶿一-鿿豈-﫿＀-￯"
LETTER = r"[^\W\d_]"


def _protect(text):
    """NFKC would turn a raised 2 into a plain 2 and a half sign into 1/2. Mark them first."""
    out = []
    for ch in text:
        kind = unicodedata.decomposition(ch)
        if kind.startswith("<super>"):
            out.append("^" + unicodedata.normalize("NFKC", ch))
        elif kind.startswith("<sub>"):
            out.append("_" + unicodedata.normalize("NFKC", ch))
        elif kind.startswith("<fraction>"):
            out.append(" " + unicodedata.normalize("NFKC", ch).replace("⁄", "/"))
        else:
            out.append(ch)
    return "".join(out)


def fold(text):
    """Remove storage differences only. Keeps every letter, digit and mark."""
    text = unicodedata.normalize("NFKC", _protect(text))
    text = INVISIBLE.sub("", text.translate(TABLE))
    return re.sub(r"\s+", " ", text.replace("\f", " ")).strip()


def _no_cjk_space(text):
    return re.sub("(?<=[%s]) | (?=[%s])" % (CJK, CJK), "", text)


def variants(source):
    """The folded source, plus forms with line-end hyphens joined both ways."""
    base = fold(source)
    joined = re.sub("(?<=%s)- (?=%s)" % (LETTER, LETTER), "", base)
    kept = re.sub("(?<=%s)- (?=%s)" % (LETTER, LETTER), "-", base)
    forms = [base, joined, kept]
    return forms + [_no_cjk_space(f) for f in forms]


def find(quote, source_variants):
    """Return True when the quotation is in the source. source_variants comes from variants()."""
    q = fold(quote)
    if not q:
        return False
    if any(q in v for v in source_variants[:3]):
        return True
    q2 = _no_cjk_space(q)
    return any(q2 in v for v in source_variants[3:])


def page_of(quote, pages):
    """pages: list of page texts. Return the 1-based page holding the quotation, or None."""
    for number, page in enumerate(pages, 1):
        if find(quote, variants(page)):
            return number
    return None


def closest(quote, source, limit=40):
    """Return the passage most like the quotation, for an error message. Never a match."""
    q, text = fold(quote), fold(source)
    words = sorted(set(re.findall(r"\w{5,}", q)), key=len, reverse=True)[:4]
    best, passage = 0.0, ""
    seen = 0
    for word in words:
        for hit in re.finditer(re.escape(word), text):
            start = max(0, hit.start() - q.find(word) - 10)
            window = text[start:start + len(q) + 20]
            ratio = difflib.SequenceMatcher(None, q, window, autojunk=False).ratio()
            if ratio > best:
                best, passage = ratio, window
            seen += 1
            if seen >= limit:
                break
        if seen >= limit:
            break
    return best, passage.strip()


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    quote, found = argv[1], False
    for path in argv[2:]:
        text = open(path, encoding="utf-8", errors="replace").read()
        if find(quote, variants(text)):
            page = page_of(quote, text.split("\f"))
            print(f"{path}: found" + (f" on page {page}" if page and "\f" in text else ""))
            found = True
        else:
            ratio, passage = closest(quote, text)
            print(f"{path}: NOT found")
            if ratio >= 0.6:
                print(f"    closest text: {passage}")
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
