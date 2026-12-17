"""Companion workbook: PDF + DOCX, built from the same sources as the main text.

    .venv/bin/python scripts/workbook.py

Seven thematic sections come from manuscript/workbook/. A final section carries
every practice container extracted from the chapters, in chapter order, so the
exercises cannot drift between the two volumes.
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from build import DELIV, ROOT, TMP, extract_boxes
from model import MAN, count_words, load_book, load_references, parse_file, parse_inline
from theme import ROMAN_PARTS, part_of

STEM = "The_Patterns_We_Carry_Workbook"
WB = MAN / "workbook"


def workbook_book(book):
    wb = dict(book)
    wb["title"] = "The Patterns We Carry — Practical Workbook"
    wb["subtitle"] = book["subtitle"]
    return wb


def assemble():
    book = load_book()
    refs, nums = load_references()
    sections = []
    for p in sorted(WB.glob("wb*.md")):
        doc = parse_file(p, nums)
        key = "fm01_title" if p.stem.startswith("wb01") else p.stem
        sections.append({"kind": "front" if p.stem.startswith("wb01") else "back",
                         "key": key, "title": doc["meta"].get("title", p.stem),
                         "blocks": doc["blocks"], "meta": doc["meta"], "path": p})
    practices = extract_boxes("practice")
    blocks = [
        {"type": "para", "text": parse_inline(
            "Every practice in the main text appears below, in chapter order, with the "
            "chapter it belongs to. They are reproduced from the same source files as the "
            "book, so the two volumes cannot disagree. Each is optional. Each can be "
            "stopped mid-way without loss. Ruled space follows each one; more is available "
            "in the themed sections above.", nums)},
    ]
    current_part = None
    for r in practices:
        part = part_of(r["n"])
        if current_part != part["n"]:
            current_part = part["n"]
            blocks.append({"type": "heading", "level": 2, "text": parse_inline(
                f"Part {ROMAN_PARTS[part['n']]} — {part['title']}", nums)})
        blocks.append({"type": "heading", "level": 3, "text": parse_inline(
            f"Chapter {r['n']} · {r['title']}", nums)})
        blocks.append({"type": "para", "text": parse_inline(
            f"From *{r['chapter']}*.", nums)})
        blocks += r["blocks"]
        blocks.append({"type": "lines", "n": 4})
    sections.append({"kind": "back", "key": "chapter_practices",
                     "title": "The chapter practices", "blocks": blocks,
                     "meta": {"title": "The chapter practices"}})
    return workbook_book(book), refs, nums, sections, practices


def build_pdf(book, refs, nums, sections):
    import pdf_render as pr
    from reportlab.platypus import PageBreak, Spacer

    def story(labels):
        out = []
        for i, s in enumerate(sections):
            if i == 0:
                out.append(pr.IdentityPanel(book, height=300.0))
                out.append(Spacer(1, 14))
                out.append(pr.TrackedText(f"STATUS: {book['status']}", size=7.2,
                                          tracking=1.4, color=pr.INK_SOFT,
                                          space_after=8))
                out.append(pr.Anchor(s["key"], "Workbook title page", level=0))
                out += pr.blocks_to_flowables(s["blocks"], nums)
                continue
            # The opening leaves are roman; the working sections are arabic, because a
            # seventy-page workbook is used by page number rather than read through.
            out.append(pr.BodyStart(running=s["title"]) if i == 1
                       else pr.RectoStart(running=s["title"]))
            out.append(pr.Anchor(s["key"], s["title"], level=0))
            out += pr.section_head(s["title"], "workbook")
            out += pr.blocks_to_flowables(s["blocks"], nums)
        return out

    path = DELIV / f"{STEM}.pdf"
    pr.make_pdf(path, story, book)
    return path


def build_docx(book, refs, nums, sections):
    import docx_render as dr
    return dr.render_docx(DELIV / f"{STEM}.docx", sections, book, refs, nums,
                          [(s["key"], s["title"], 0) for s in sections[1:]],
                          TMP / "fig")


def main():
    book, refs, nums, sections, practices = assemble()
    DELIV.mkdir(parents=True, exist_ok=True)
    pdf = build_pdf(book, refs, nums, sections)
    docx = build_docx(book, refs, nums, sections)
    words = sum(count_words(s["blocks"]) for s in sections)
    info = {
        "generated_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "status": book["status"],
        "sections": len(sections),
        "practices_extracted": len(practices),
        "practices_expected": len(load_book()["chapters"]),
        "words": words,
        "outputs": {
            "pdf": {"path": str(pdf.relative_to(ROOT)), "bytes": pdf.stat().st_size},
            "docx": {"path": str(docx.relative_to(ROOT)), "bytes": docx.stat().st_size},
        },
    }
    (ROOT / "production" / "workbook_manifest.json").write_text(
        json.dumps(info, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"workbook: {len(sections)} sections, {len(practices)} practices, "
          f"{words:,} words")
    print(f"  pdf  {pdf.stat().st_size:,} B")
    print(f"  docx {docx.stat().st_size:,} B")
    if len(practices) != len(load_book()["chapters"]):
        print("WARNING: practice count does not match chapter count")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
