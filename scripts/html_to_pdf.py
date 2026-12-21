#!/usr/bin/env python3
"""Render a simple one-column HTML CV to PDF (A4) with PyMuPDF. No browser needed.

Usage:
    python -I scripts/html_to_pdf.py cv.html cv.pdf [--margin 50]

Install:  pip install pymupdf
Fonts: PyMuPDF maps `font-family: Arial/Helvetica/sans-serif` to its built-in Helvetica
(metrically the same as Arial). Calibri or Times are not embedded unless you load the
font files into the Story archive; Helvetica and Times (serif) work out of the box.
Tips: use plain HTML and CSS (fonts, sizes, margins, lists). Single column, no images
for text. Then run scripts/ats_check.py on the PDF.
"""
import argparse
import sys

try:
    import pymupdf
except ImportError:  # older PyMuPDF
    import fitz as pymupdf


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--margin", type=float, default=50, help="page margin in pt (default 50)")
    a = ap.parse_args()

    html = open(a.html, encoding="utf-8").read()
    story = pymupdf.Story(html)
    writer = pymupdf.DocumentWriter(a.pdf)
    media = pymupdf.paper_rect("a4")
    where = media + (a.margin, a.margin, -a.margin, -a.margin)
    pages = 0
    more = 1
    while more:
        dev = writer.begin_page(media)
        more, _ = story.place(where)
        story.draw(dev)
        writer.end_page()
        pages += 1
    writer.close()
    print(f"wrote {a.pdf} ({pages} page(s))")
    if pages > 1:
        print("Note: more than one page. Cut text instead of shrinking the font.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
