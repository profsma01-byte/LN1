"""Assemble the document model and build the four interior formats.

    .venv/bin/python scripts/build.py [--format pdf,docx,epub,txt]

Everything downstream (workbook, QA, registers) reads the same model, so the
formats cannot drift apart. Auto-generated indexes are materialised into
_tmp/ on every run and must never be hand-edited.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from model import (BOX_KINDS, MAN, ROOT, chapter_files, collect_citations,
                   count_words, load_book, load_figure_specs, load_references,
                   parse_file, parse_inline, walk)
from theme import chapter_spec, part_of

DELIV = ROOT / "deliverables"
TMP = ROOT / "_tmp"
PROD = ROOT / "production"
import os

# TPWC_MONO=1 produces the black-and-white printing as a separate file, so the
# colour edition is never overwritten by a monochrome run.
STEM = "The_Patterns_We_Carry" + ("_MONO" if os.environ.get("TPWC_MONO") == "1" else "")

BACK_ORDER = [
    ("references", "References", None),
    ("bm01_glossary", "Glossary", MAN / "backmatter" / "bm01_glossary.md"),
    ("index_frameworks", "Index of original frameworks", TMP / "index_frameworks.md"),
    ("index_practices", "Index of practices", TMP / "index_practices.md"),
    ("bm04_subject_guide", "Subject guide", MAN / "backmatter" / "bm04_subject_guide.md"),
    ("bm05_further_reading", "Further reading", MAN / "backmatter" / "bm05_further_reading.md"),
    ("bm06_workbook", "The companion workbook", MAN / "backmatter" / "bm06_workbook.md"),
    ("index_subject", "Subject index", TMP / "index_subject.md"),
]

FRAMEWORK_INTRO = (
    "Every model below was developed by the author for this book. None is a validated "
    "psychological instrument. They produce no scores, they have not been normed or tested "
    "for reliability and validity, and they must not be used for diagnosis, screening or "
    "risk assessment. They are devices for organising attention."
)
PRACTICE_INTRO = (
    "Every practice below is optional and self-directed. Each states its purpose, its "
    "procedure, its realistic duration and the ways it commonly fails. Any practice can be "
    "stopped mid-way without loss. If a practice takes you outside what you can comfortably "
    "think through, stop and use the procedure in Chapter 32."
)
INDEX_FOOT = (
    "This index is generated automatically from the manuscript at build time and lists "
    "every {kind} container present in this build."
)
REF_INTRO = (
    "Sources are listed alphabetically and numbered in that order; the superscript numbers "
    "in the text refer to this list. Each entry carries this book's evidence classification. "
    "The accompanying Reference Register records how every entry was checked against a live "
    "bibliographic record, and what qualification applies to its use. A classification "
    "applies to the claim being made, not to the whole source."
)


def _now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def base_name(title: str) -> str:
    return title.split(" — ")[0].strip()


def extract_boxes(kind: str):
    """(chapter number, chapter title, box title, box blocks) for every box of a kind."""
    refs, nums = load_references()
    rows = []
    for p in chapter_files():
        n = int(p.stem[2:])
        doc = parse_file(p, nums)
        spec = chapter_spec(n)
        for b in doc["blocks"]:
            if b["type"] == "box" and b["kind"] == kind:
                rows.append({"n": n, "chapter": spec["title"],
                             "title": base_name(b["title"]), "raw_title": b["title"],
                             "blocks": b["blocks"]})
    return rows


def materialise_index(kind: str) -> Path:
    rows = extract_boxes(kind)
    label = "framework" if kind == "framework" else "practice"
    title = ("Index of original frameworks" if kind == "framework"
             else "Index of practices")
    intro = FRAMEWORK_INTRO if kind == "framework" else PRACTICE_INTRO
    lines = ["---", f"title: {title}", "---", "", intro, "",
             "| Name | Chapter | Where it appears |", "|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['title']} | {r['n']} | {r['chapter']} |")
    lines += ["", INDEX_FOOT.format(kind=label), ""]
    TMP.mkdir(parents=True, exist_ok=True)
    path = TMP / f"index_{label}s.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def materialise_references(refs) -> Path:
    lines = ["---", "title: References", "---", "", REF_INTRO, ""]
    for i, r in enumerate(refs, 1):
        lines.append(f"**{i}.** {r['citation']} [{r['evidence'].capitalize()}]")
        lines.append("")
    TMP.mkdir(parents=True, exist_ok=True)
    path = TMP / "references.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def materialise_workbook_practices() -> Path:
    rows = extract_boxes("practice")
    lines = ["---", "title: Extracted practices", "---", ""]
    for r in rows:
        lines.append(f"## Chapter {r['n']} — {r['title']}")
        lines.append("")
        lines.append(f"From *{r['chapter']}*.")
        lines.append("")
    TMP.mkdir(parents=True, exist_ok=True)
    path = TMP / "workbook_practices.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def assemble(index_mode: str = "chapters"):
    import subject_index
    book = load_book()
    refs, nums = load_references()
    materialise_index("framework")
    materialise_index("practice")
    materialise_references(refs)
    materialise_workbook_practices()
    subject_index.materialise(index_mode)

    sections = []
    fm_dir = MAN / "frontmatter"
    fm_files = sorted(fm_dir.glob("fm*.md"))
    for p in fm_files:
        doc = parse_file(p, nums)
        title = doc["meta"].get("title", p.stem)
        if p.stem.startswith("fm01"):
            title = book["title"]
        sections.append({"kind": "front", "key": p.stem, "title": title,
                         "blocks": doc["blocks"], "meta": doc["meta"], "path": p})
        if p.stem.startswith("fm02"):
            sections.append({"kind": "contents", "key": "contents",
                             "title": "Contents", "blocks": []})
    for part in book["parts"]:
        sections.append({"kind": "part", "key": f"part{part['n']}",
                         "title": part["title"], "part": part, "blocks": []})
        for cn in part["chapters"]:
            p = MAN / "chapters" / f"ch{cn:02d}.md"
            doc = parse_file(p, nums)
            spec = chapter_spec(cn)
            sections.append({"kind": "chapter", "key": f"ch{cn:02d}", "n": cn,
                             "title": spec["title"], "deck": spec.get("deck", ""),
                             "part": part, "blocks": doc["blocks"],
                             "meta": doc["meta"], "path": p})
    for key, title, path in BACK_ORDER:
        src = path if path else TMP / "references.md"
        doc = parse_file(src, nums)
        sections.append({"kind": "back", "key": key,
                         "title": doc["meta"].get("title", title),
                         "blocks": doc["blocks"], "meta": doc["meta"], "path": src})
    return book, refs, nums, sections


def toc_entries(sections):
    """Printed contents: front-matter guides, parts and chapters, back matter."""
    from theme import ROMAN_PARTS
    entries = []
    for s in sections:
        if s["kind"] == "front" and s["key"][:4] in ("fm03", "fm04", "fm05",
                                                     "fm06", "fm07", "fm08"):
            entries.append((s["key"], s["title"], 0))
        elif s["kind"] == "part":
            entries.append((s["key"], f"PART {ROMAN_PARTS[s['part']['n']].upper()}"
                                      f" — {s['title']}", 0))
        elif s["kind"] == "chapter":
            entries.append((s["key"], f"{s['n']:02d}  {s['title']}", 1))
        elif s["kind"] == "back":
            entries.append((s["key"], s["title"], 0))
    return entries


# --------------------------------------------------------------------------- PDF
def build_pdf(book, refs, nums, sections, entries):
    import pdf_render as pr
    from reportlab.platypus import PageBreak, Spacer

    fm01 = sections[0]
    fm02 = sections[1]
    # The panel already carries title, subtitle and author: drop the duplicated
    # lead-in from the prose page that follows the copyright page.
    prose = fm01["blocks"]
    for i, b in enumerate(prose):
        if b["type"] == "break":
            prose = prose[i + 1:]
            break

    def story(labels):
        out = []
        body_started = False
        # p1 title page (recto) — p2 copyright (verso) — p3 about this book
        out.append(pr.IdentityPanel(book, height=372.0))
        out.append(Spacer(1, 16))
        out.append(pr.TrackedText(f"STATUS: {book['status']}", size=7.2,
                                  tracking=1.4, color=pr.INK_SOFT, space_after=6))
        out.append(pr.TrackedText(book["edition"].upper(), size=6.8, tracking=1.2,
                                  color=pr.GOLD, space_after=6))
        out.append(pr.Anchor(fm01["key"], "Title page", level=0))
        out.append(PageBreak())
        out.append(pr.Anchor(fm02["key"], "Copyright and publication notice", level=0))
        out += pr.section_head(fm02["title"], "fm")
        out += pr.blocks_to_flowables(fm02["blocks"], nums)
        out.append(PageBreak())
        out.append(pr.TrackedText("ABOUT THIS BOOK", size=7.6, tracking=1.8,
                                  color=pr.GOLD, space_after=10))
        out += pr.blocks_to_flowables(prose, nums)
        for s in sections[2:]:
            kind = s["kind"]
            if kind == "part":
                if not body_started:
                    out.append(pr.BodyStart(part=s["part"]))
                    body_started = True
                else:
                    out.append(pr.PartStart(s["part"]))
                out.append(pr.Anchor(s["key"], s["title"], level=0))
                out.append(pr.PartEnd())
                continue
            if kind == "chapter":
                out.append(pr.RectoStart(running=s["title"]))
                out.append(pr.Anchor(s["key"], f"{s['n']:02d} {s['title']}", level=1))
                out += pr.chapter_opener(s["n"], {"title": s["title"],
                                                  "deck": s.get("deck", "")},
                                         s["part"])
                out += pr.blocks_to_flowables(s["blocks"], nums, opening=True)
                continue
            if kind == "contents":
                out.append(pr.RectoStart(running="Contents"))
                out.append(pr.Anchor("contents", "Contents", level=0))
                out += pr.toc_flowables(entries, labels)
                continue
            out.append(pr.RectoStart(running=s["title"]))
            out.append(pr.Anchor(s["key"], s["title"], level=0))
            out += pr.section_head(s["title"], "fm" if kind == "front" else "bm")
            style = ("ref" if s["key"] == "references"
                     else "idx" if s["key"] == "index_subject" else None)
            out += pr.blocks_to_flowables(s["blocks"], nums, para_style=style)
        return out

    path = DELIV / f"{STEM}.pdf"
    labels = pr.make_pdf(path, story, book)
    return path, labels


# --------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--format", default="pdf,docx,epub,txt")
    args = ap.parse_args()
    wanted = [f.strip().lower() for f in args.format.split(",") if f.strip()]
    book, refs, nums, sections = assemble()
    entries = toc_entries(sections)
    DELIV.mkdir(parents=True, exist_ok=True)
    TMP.mkdir(parents=True, exist_ok=True)

    outputs = {}
    if "pdf" in wanted:
        import subject_index
        # Pass 1: typeset with chapter references, harvest the printed folios.
        path, _ = build_pdf(book, refs, nums, sections, entries)
        first = subject_index.harvest(path)
        # Pass 2: the index is the last section, so filling in page references
        # cannot move the pages it refers to. Assert that it did not.
        book2, refs2, nums2, sections2 = assemble("pages")
        entries2 = toc_entries(sections2)
        path, _ = build_pdf(book2, refs2, nums2, sections2, entries2)
        second = subject_index.harvest(path)
        if (first["offset"], first["chapters"], first["body_pages"]) != (
                second["offset"], second["chapters"], second["body_pages"]):
            raise RuntimeError("subject-index pass moved the body pagination")
        subject_index.materialise("pages")
        outputs["pdf"] = {"path": str(path.relative_to(ROOT)),
                          "bytes": path.stat().st_size,
                          "subject_index": "page references, verified stable across passes"}
        print(f"pdf   {path.name}  {path.stat().st_size:,} B  "
              f"(subject index: {len(second['hits'])} terms, "
              f"{second['body_pages']} body pages)")
    if "docx" in wanted:
        import docx_render as dr
        path = dr.render_docx(DELIV / f"{STEM}.docx", sections, book, refs, nums,
                              entries, TMP / "fig")
        outputs["docx"] = {"path": str(path.relative_to(ROOT)),
                           "bytes": path.stat().st_size}
        print(f"docx  {path.name}  {path.stat().st_size:,} B")
    if "epub" in wanted:
        import epub_txt_render as er
        import a11y
        # The EPUB page-list is keyed to the print edition, so it needs the
        # folios harvested from the PDF. Build the PDF first if it was not asked
        # for, rather than shipping an EPUB with no print page navigation.
        markers = None
        pdf_path = DELIV / f"{STEM}.pdf"
        if pdf_path.exists():
            import subject_index as si
            pages, offset, chapters = si.page_map(pdf_path)
            markers = a11y.chapter_markers(pages, chapters, offset, pdf_path)
        path = er.render_epub(DELIV / f"{STEM}.epub", sections, book, refs, nums,
                              entries, TMP / "fig", page_markers=markers)
        outputs["epub"] = {"path": str(path.relative_to(ROOT)),
                           "bytes": path.stat().st_size}
        print(f"epub  {path.name}  {path.stat().st_size:,} B")
    if "txt" in wanted:
        import epub_txt_render as er
        path = er.render_txt(DELIV / f"{STEM}.txt", sections, book, refs, nums, entries)
        outputs["txt"] = {"path": str(path.relative_to(ROOT)),
                          "bytes": path.stat().st_size}
        print(f"txt   {path.name}  {path.stat().st_size:,} B")

    # ---- manifest
    per_file = {}
    body_words = 0
    total_words = 0
    cited = set()
    figs_used = []
    chapters_written = []
    for s in sections:
        if "path" not in s:
            continue
        w = count_words(s["blocks"])
        rel = str(s["path"].relative_to(ROOT))
        per_file[rel] = w
        total_words += w
        if s["kind"] == "chapter":
            body_words += w
            chapters_written.append(s["n"])
        collect_citations(s["blocks"], cited)
        for b in walk(s["blocks"]):
            if b["type"] == "figure" and b["id"] not in figs_used:
                figs_used.append(b["id"])
    manifest = {
        "generated_utc": _now(),
        "status": book["status"],
        "chapters_written": sorted(chapters_written),
        "chapters_planned": len(book["chapters"]),
        "body_words": body_words,
        "total_words_including_matter": total_words,
        "target_words": book["target_words"],
        "percent_of_target": round(100.0 * body_words / book["target_words"], 1),
        "per_file_words": per_file,
        "references_total": len(refs),
        "references_cited": len(cited),
        "references_uncited": sorted(r["key"] for r in refs if r["key"] not in cited),
        "figures_used": figs_used,
        "outputs": outputs,
    }
    PROD.mkdir(parents=True, exist_ok=True)
    manifest_name = ("build_manifest_mono.json" if os.environ.get("TPWC_MONO") == "1"
                     else "build_manifest.json")
    (PROD / manifest_name).write_text(
        json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\nbody {body_words:,} / {book['target_words']:,} "
          f"({manifest['percent_of_target']}%)  total {total_words:,}  "
          f"refs {len(cited)}/{len(refs)}  figures {len(figs_used)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
