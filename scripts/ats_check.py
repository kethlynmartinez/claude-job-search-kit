#!/usr/bin/env python3
"""ATS readability check for a CV PDF.

Reads the PDF with up to three independent libraries (PyMuPDF, pypdf, pdfminer.six),
reports page count, how much text each one extracts, and which keywords are found.
If a keyword is found by one reader and missed by another, an ATS may miss it too.

Usage:
    python -I scripts/ats_check.py cv.pdf --keywords "Figma,user research,React"

Install the readers (any subset works):
    pip install pymupdf pypdf pdfminer.six
"""
import argparse
import re
import sys


def read_pymupdf(path):
    try:
        import pymupdf as fitz  # PyMuPDF >= 1.24
    except ImportError:
        import fitz  # older PyMuPDF
    doc = fitz.open(path)
    pages = [p.get_text() for p in doc]
    last_y = None
    try:
        blocks = doc[len(doc) - 1].get_text("blocks")
        if blocks:
            last_y = max(b[3] for b in blocks)
        height = doc[len(doc) - 1].rect.height
    except Exception:
        height = None
    return "\n".join(pages), len(pages), (last_y, height)


def read_pypdf(path):
    from pypdf import PdfReader
    r = PdfReader(path)
    return "\n".join((p.extract_text() or "") for p in r.pages), len(r.pages), None


def read_pdfminer(path):
    from pdfminer.high_level import extract_text
    return extract_text(path), None, None


READERS = [("PyMuPDF", read_pymupdf), ("pypdf", read_pypdf), ("pdfminer", read_pdfminer)]


def norm(s):
    return re.sub(r"\s+", " ", s.lower())


def strip_accents(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def has_keyword(k, text):
    """Case- and accent-insensitive; each word also matches its plural (s, es)."""
    words = strip_accents(norm(k)).split()
    if not words:
        return False
    pat = r"\b" + r"\s+".join(re.escape(w) + r"(?:e?s)?" for w in words) + r"\b"
    return re.search(pat, strip_accents(norm(text))) is not None


def main():
    # Windows consoles (cp1252) crash on ligatures such as "fi"; force UTF-8 output.
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:  # noqa: BLE001
        pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("--keywords", default="", help="comma-separated keywords to look for")
    a = ap.parse_args()
    kws = [k.strip() for k in a.keywords.split(",") if k.strip()]

    results = {}
    for name, fn in READERS:
        try:
            text, pages, extra = fn(a.pdf)
            results[name] = (text, pages, extra)
        except ImportError:
            print(f"[skip] {name} not installed")
        except Exception as e:  # noqa: BLE001
            print(f"[fail] {name}: {e}")

    if not results:
        print("No reader available. pip install pymupdf pypdf pdfminer.six")
        return 1

    print("\n== Extraction ==")
    for name, (text, pages, extra) in results.items():
        words = len(text.split())
        line = f"{name}: {words} words"
        if pages:
            line += f", {pages} page(s)"
        if extra and extra[0] and extra[1]:
            line += f", text ends at {extra[0]:.0f} of {extra[1]:.0f} pt on the last page"
        print(line)
        if words < 80:
            print("  WARNING: very little text extracted. Is the PDF an image or does it use text in images?")

    if kws:
        print("\n== Keywords ==")
        header = "keyword".ljust(28) + "".join(n.ljust(10) for n in results)
        print(header)
        missing_any = False
        for k in kws:
            row = k.ljust(28)
            found_all = True
            for name, (text, _, _) in results.items():
                ok = has_keyword(k, text)
                row += ("yes" if ok else "NO").ljust(10)
                found_all &= ok
            print(row)
            missing_any |= not found_all
        if missing_any:
            print("\nSome keywords are missing in at least one reader. Check spelling, hyphenation and columns.")

    # Reading order sanity: print the first 12 lines from the first reader.
    first = next(iter(results.values()))[0]
    lines = [l.strip() for l in first.splitlines() if l.strip()][:12]
    print("\n== First lines as the reader sees them (order should make sense) ==")
    for l in lines:
        print("  " + l[:100])
    return 0


if __name__ == "__main__":
    sys.exit(main())
