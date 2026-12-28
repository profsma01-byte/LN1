#!/usr/bin/env python3
"""Compile the complete Comprehensive Textbook into a single EPUB.

Assembles: TB-00 front matter (before the TB00-SPLIT marker), Chapters 1-14
(full MD bodies, front matter stripped), TB-00 back matter (after the marker).
Markdown is converted with the `markdown` library (tables extension);
figures/<name>.png references become embedded EpubImage items.

Usage: build_epub.py [out_path]
Default out: ../../03_Comprehensive_Textbook/BTS_Textbook.epub (relative to tools/)
"""
import glob
import os
import re
import sys

import markdown
from ebooklib import epub

HERE = os.path.dirname(os.path.abspath(__file__))
TEXTBOOK_DIR = os.path.normpath(os.path.join(HERE, "..", "..", "03_Comprehensive_Textbook"))
CSS = """
body { font-family: Georgia, 'Times New Roman', serif; line-height: 1.5; margin: 5%; }
h1 { color: #14263f; font-size: 1.6em; }
h2 { color: #14263f; font-size: 1.25em; margin-top: 1.2em; }
h3 { color: #14263f; }
table { border-collapse: collapse; width: 100%; font-size: 0.85em; }
th, td { border: 1px solid #9aa7b5; padding: 4px 6px; vertical-align: top; }
th { background: #14263f; color: #fff; }
img { max-width: 100%; }
code { font-family: monospace; }
"""

def strip_fm(md):
    return re.sub(r"^---\n.*?\n---\n", "", md, count=1, flags=re.S)

def to_html(md):
    md = md.replace("[[PAGEBREAK]]", "")
    md = md.replace("<!-- TB00-SPLIT -->", "")
    return markdown.markdown(md, extensions=["tables", "sane_lists"])

def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(TEXTBOOK_DIR, "BTS_Textbook.epub")
    tb00 = open(os.path.join(TEXTBOOK_DIR, "BTS_Textbook_Front_Back_Matter.md"), encoding="utf-8").read()
    tb00 = strip_fm(tb00)
    if "<!-- TB00-SPLIT -->" not in tb00:
        raise SystemExit("TB00-SPLIT marker missing in front/back matter")
    front_md, back_md = tb00.split("<!-- TB00-SPLIT -->", 1)

    book = epub.EpubBook()
    book.set_identifier("urn:bts:textbook:complete:v0.1")
    book.set_title("Beyond the Spanner — Modern Automotive Technology and Mechanical Excellence: Comprehensive Textbook (Chapters 1–14 with Front/Back Matter)")
    book.set_language("en")
    book.add_author("Triune Biblical University Global Extension USA")
    book.add_metadata("DC", "date", "2026-12-28")
    book.add_metadata("DC", "publisher", "Triune Biblical University Global Extension USA")
    book.add_metadata("DC", "description", "Complete comprehensive textbook, draft v0.1 (DRAFT_FOR_REVIEW, specialist review pending): fourteen chapters plus front/back matter (BTS-TB-00).")

    style = epub.EpubItem(uid="style", file_name="style.css", media_type="text/css", content=CSS)
    book.add_item(style)

    images = {}

    def add_section(uid, title, fname, md, toc_title):
        html_doc = to_html(md)
        for src in re.findall(r'src="(figures/[^"]+)"', html_doc):
            if src not in images:
                path = os.path.join(TEXTBOOK_DIR, src)
                if not os.path.exists(path):
                    raise SystemExit(f"missing image {path}")
                img = epub.EpubImage()
                img.uid = "img-" + os.path.splitext(os.path.basename(src))[0]
                img.file_name = src
                img.media_type = "image/png"
                img.content = open(path, "rb").read()
                book.add_item(img)
                images[src] = img
        item = epub.EpubHtml(title=toc_title, file_name=fname, lang="en")
        item.uid = uid
        item.content = f"<html><head><title>{toc_title}</title><link rel='stylesheet' type='text/css' href='style.css'/></head><body><h1>{toc_title}</h1>{html_doc}</body></html>"
        item.add_item(style)
        book.add_item(item)
        return item

    front = add_section("front", "Front matter", "front.xhtml", front_md, "Front Matter — Preface, Contents and Notices")
    spine = [front]
    toc = [(front, [])]

    chap_files = sorted(glob.glob(os.path.join(TEXTBOOK_DIR, "BTS_Textbook_CH*.md")))
    if len(chap_files) != 14:
        raise SystemExit(f"expected 14 chapter files, found {len(chap_files)}")
    for path in chap_files:
        m = re.search(r"CH(\d+)\.md$", path)
        n = int(m.group(1))
        md = open(path, encoding="utf-8").read()
        sub = re.search(r"^subtitle: (.+)$", md, flags=re.M)
        title = sub.group(1).strip() if sub else f"Chapter {n}"
        item = add_section(f"ch{n:02d}", title, f"ch{n:02d}.xhtml", strip_fm(md), title)
        spine.append(item)
        toc.append((item, []))

    back = add_section("back", "Back matter", "back.xhtml", back_md, "Back Matter — Glossary, Tables, Formula Sheets, Answers, Bibliography, Index")
    spine.append(back)
    toc.append((back, []))

    book.toc = toc
    book.spine = spine
    book.add_item(epub.EpubNcx())
    book.add_item(epub.EpubNav())
    epub.write_epub(out, book)
    size = os.path.getsize(out)
    print(f"EPUB built: {out} ({size/1024:.0f} KiB, {len(images)} embedded figures, {len(spine)} spine sections)")

if __name__ == "__main__":
    main()
