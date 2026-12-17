"""Reflowable DOCX interior. Mirrored 6 x 9 in pages, named styles, real tables.

Pagination is not fixed in DOCX; the PDF edition is the paginated record. The
contents list therefore uses internal hyperlinks rather than page numbers.
"""
from __future__ import annotations

from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

import figures as figs
import model
from model import runs_to_plain
from theme import (AMBER, AMBER_TINT, CHARCOAL, FOREST, FOREST_TINT, GOLD,
                   GOLD_TINT, INK_SOFT, IVORY, NEUTRAL_TINT, ROMAN_PARTS, RULE,
                   BOX_STYLE)

SERIF = "Source Serif 4"
SANS = "Source Sans 3"
CONTENT_IN = 6.0 - 0.89 - 0.72


def _rgb(h):
    return RGBColor.from_string(h.lstrip("#").upper())


def _shade(el, fill):
    pr = el.get_or_add_tcPr() if el.tag == qn("w:tc") else el.get_or_add_pPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), fill.lstrip("#").upper())
    pr.append(sh)


def _borders(tc, left=None, bottom=None, top=None):
    pr = tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for edge, spec in (("left", left), ("bottom", bottom), ("top", top)):
        if spec is None:
            continue
        color, sz = spec
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "single")
        e.set(qn("w:sz"), str(sz))
        e.set(qn("w:space"), "0")
        e.set(qn("w:color"), color.lstrip("#").upper())
        b.append(e)
    pr.append(b)


def _para_border(p, color=RULE, sz=6, edge="bottom", space=1):
    pr = p._p.get_or_add_pPr()
    b = OxmlElement("w:pBdr")
    e = OxmlElement(f"w:{edge}")
    e.set(qn("w:val"), "single")
    e.set(qn("w:sz"), str(sz))
    e.set(qn("w:space"), str(space))
    e.set(qn("w:color"), color.lstrip("#").upper())
    b.append(e)
    pr.append(b)


def _keep_next(p):
    p.paragraph_format.keep_with_next = True


def _style(doc, name, font=SERIF, size=10.6, color=CHARCOAL, bold=False,
           italic=False, align=None, before=0, after=0, indent=None,
           first=None, line=None, base=None):
    from docx.enum.style import WD_STYLE_TYPE
    styles = doc.styles
    if name in [s.name for s in styles]:
        st = styles[name]
    else:
        st = styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    if base:
        st.base_style = styles[base]
    f = st.font
    f.name = font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.color.rgb = _rgb(color)
    rpr = st.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.append(rf)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(a), font)
    pf = st.paragraph_format
    if align is not None:
        pf.alignment = align
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.widow_control = True
    if indent is not None:
        pf.left_indent = Inches(indent)
    if first is not None:
        pf.first_line_indent = Inches(first)
    if line is not None:
        pf.line_spacing = Pt(line)
    return st


def build_styles(doc):
    J, L, C = WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.LEFT, WD_ALIGN_PARAGRAPH.CENTER
    _style(doc, "Normal", size=10.6, align=J, first=0.19, line=15.5)
    _style(doc, "Body First", align=L, first=0, line=15.5)
    _style(doc, "Chapter Title", font=SERIF, size=23, color=FOREST, align=L,
           after=7, line=27)
    _style(doc, "Chapter Label", font=SANS, size=8, color=AMBER, bold=True,
           align=L, after=5)
    _style(doc, "Part Label", font=SANS, size=7.4, color=GOLD, bold=True,
           align=L, after=8)
    _style(doc, "Deck", size=11.4, italic=True, color=INK_SOFT, align=L,
           after=8, line=15)
    _style(doc, "Heading 2", size=12.6, color=FOREST, bold=True, align=L,
           before=15, after=6, line=15.5)
    _style(doc, "Heading 3", font=SANS, size=9, color=AMBER, bold=True, align=L,
           before=10, after=4, line=12)
    _style(doc, "Box Label", font=SANS, size=7.4, bold=True, align=L, after=4)
    _style(doc, "Box Title", size=10.6, color=FOREST, bold=True, align=L, after=5,
           line=14)
    _style(doc, "Box Text", size=10, align=L, after=5.5, line=14.2)
    _style(doc, "Caption", font=SANS, size=8.2, color=INK_SOFT, align=L,
           before=4, after=8, line=11.4)
    _style(doc, "Pull Quote", size=11, italic=True, color=INK_SOFT, align=L,
           indent=0.2, before=7, after=7, line=15.4)
    _style(doc, "Bullet Item", size=10.4, align=L, indent=0.2, first=-0.14,
           after=3.5, line=15)
    _style(doc, "Table Text", font=SANS, size=8.6, align=L, after=0, line=11.6)
    _style(doc, "Table Head", font=SANS, size=8.6, bold=True, color=IVORY,
           align=L, after=0, line=11.6)
    _style(doc, "Reference", size=9.4, align=L, indent=0.22, first=-0.22,
           after=6, line=13)
    _style(doc, "Front Title", size=19, color=FOREST, align=L, after=10, line=23)
    _style(doc, "Panel Title", size=25, color=IVORY, align=L, after=6, line=28)
    _style(doc, "Panel Sub", size=11.2, italic=True, color=GOLD, align=L,
           after=8, line=14.6)
    _style(doc, "Panel Author", size=11, bold=True, color=IVORY, align=L, after=10)
    _style(doc, "Panel Label", font=SANS, size=6.6, bold=True, color=GOLD,
           align=L, after=8)
    _style(doc, "Part Title", size=29, color=IVORY, align=L, after=8, line=33)
    _style(doc, "Part Strap", size=12, italic=True, color=GOLD, align=L, after=10,
           line=16)
    _style(doc, "Part Blurb", size=10.4, color=IVORY, align=L, after=10, line=15)
    _style(doc, "Part Chapter", size=10, color=IVORY, align=L, after=3, line=14)
    _style(doc, "TOC Part", size=10.2, bold=True, color=FOREST, align=L,
           before=8, after=2)
    _style(doc, "TOC Chapter", size=9.7, align=L, indent=0.2, after=2)
    _style(doc, "Writing Line", size=10, align=L, after=0, line=20)
    _style(doc, "Status Line", font=SANS, size=8, color=INK_SOFT, align=L, after=6)


def add_runs(p, runs, nums, base_color=None, bold=False, italic=False,
             size=None, font=None):
    for r in runs:
        if "cite" in r:
            n = nums.get(r["cite"])
            run = p.add_run(str(n))
            run.font.superscript = True
            run.font.size = Pt(7.4)
            run.font.color.rgb = _rgb(GOLD)
            continue
        run = p.add_run(r.get("text", ""))
        if r.get("b") or bold:
            run.bold = True
        if r.get("i") or italic:
            run.italic = True
        if base_color:
            run.font.color.rgb = _rgb(base_color)
        if size:
            run.font.size = Pt(size)
        if font:
            run.font.name = font
    return p


def bookmark(p, key, bid):
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bid))
    start.set(qn("w:name"), key)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bid))
    p._p.insert(0, start)
    p._p.append(end)


def hyperlink(p, key, text, style_color=CHARCOAL):
    h = OxmlElement("w:hyperlink")
    h.set(qn("w:anchor"), key)
    r = OxmlElement("w:r")
    pr = OxmlElement("w:rPr")
    c = OxmlElement("w:color")
    c.set(qn("w:val"), style_color.lstrip("#").upper())
    pr.append(c)
    r.append(pr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    h.append(r)
    p._p.append(h)


def page_break(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(0)
    p.add_run().add_break(WD_BREAK.PAGE)
    return p


def box_table(doc, b, nums, tmp):
    label, accent, bg = BOX_STYLE.get(b["kind"], ("Note", INK_SOFT, GOLD_TINT))
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.LEFT
    t.autofit = False
    cell = t.cell(0, 0)
    cell.width = Inches(CONTENT_IN)
    _shade(cell._tc, bg)
    _borders(cell._tc, left=(accent, 18))
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    lp = cell.add_paragraph(style="Box Label")
    lr = lp.add_run(label.upper())
    lr.font.color.rgb = _rgb(accent)
    if b["title"]:
        tp = cell.add_paragraph(style="Box Title")
        tp.add_run(b["title"])
    render_blocks(cell, b["blocks"], nums, tmp, in_box=True)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = Pt(6)
    return t


def data_table(doc, b, nums):
    ncol = len(b["header"])
    t = doc.add_table(rows=1, cols=ncol)
    t.style = "Table Grid"
    t.autofit = False
    weights = []
    for i in range(ncol):
        wmax = len(runs_to_plain(b["header"][i]))
        for row in b["rows"]:
            if i < len(row):
                wmax = max(wmax, len(runs_to_plain(row[i])))
        weights.append(max(6, wmax) ** 0.72)
    tot = sum(weights)
    widths = [max(CONTENT_IN * 0.13, CONTENT_IN * w / tot) for w in weights]
    scale = CONTENT_IN / sum(widths)
    widths = [w * scale for w in widths]
    hdr = t.rows[0]
    trpr = hdr._tr.get_or_add_trPr()
    rep = OxmlElement("w:tblHeader")
    trpr.append(rep)
    for i, c in enumerate(b["header"]):
        cell = hdr.cells[i]
        cell.width = Inches(widths[i])
        _shade(cell._tc, FOREST)
        p = cell.paragraphs[0]
        p.style = "Table Head"
        add_runs(p, c, nums, base_color=IVORY)
    for ridx, row in enumerate(b["rows"]):
        cells = t.add_row().cells
        vals = list(row) + [[]] * (ncol - len(row))
        for i, c in enumerate(vals[:ncol]):
            cell = cells[i]
            cell.width = Inches(widths[i])
            _shade(cell._tc, GOLD_TINT if ridx % 2 == 0 else IVORY)
            p = cell.paragraphs[0]
            p.style = "Table Text"
            add_runs(p, c, nums)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = Pt(6)
    return t


def render_blocks(container, blocks, nums, tmp, in_box=False, opening=False,
                  para_style=None):
    prev = None
    for idx, b in enumerate(blocks):
        t = b["type"]
        if t == "para":
            if para_style:
                style = para_style
            elif in_box:
                style = "Box Text"
            elif prev in (None, "heading", "box", "list", "table", "figure",
                          "break", "lines") or _all_bold(b["text"]):
                style = "Body First"
            else:
                style = "Normal"
            p = container.add_paragraph(style=style)
            if opening and idx == 0 and not in_box and not para_style:
                plain = runs_to_plain(b["text"])
                words = plain.split()
                lead = " ".join(words[:4])
                r = p.add_run(lead.upper() + " ")
                r.bold = True
                r.font.size = Pt(9.7)
                p.add_run(plain[len(lead):].lstrip())
            else:
                add_runs(p, b["text"], nums)
        elif t == "heading":
            p = container.add_paragraph(style="Heading 2" if b["level"] <= 2 else "Heading 3")
            add_runs(p, b["text"], nums,
                     base_color=FOREST if b["level"] <= 2 else AMBER)
            _keep_next(p)
        elif t == "quote":
            p = container.add_paragraph(style="Pull Quote")
            add_runs(p, b["text"], nums, base_color=INK_SOFT, italic=True)
        elif t == "list":
            for i, it in enumerate(b["items"]):
                p = container.add_paragraph(style="Bullet Item")
                p.add_run(f"{i + 1}. " if b["ordered"] else "\u2013 ")
                add_runs(p, it, nums)
        elif t == "table":
            data_table(container, b, nums)
        elif t == "box":
            box_table(container, b, nums, tmp)
        elif t == "figure":
            png = figs.draw_png(figs.spec(b["id"]), tmp / f"{b['id']}.png")
            p = container.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            shape = p.add_run().add_picture(str(png), width=Inches(CONTENT_IN))
            # Alternative text: Word and screen readers read docPr/@descr, and
            # python-docx does not set it. The figure's own alt text describes
            # the diagram's structure; the caption argues from it. A reader who
            # cannot see the image needs the structure first, so the alt text
            # leads and the caption follows.
            spec = figs.spec(b["id"])
            caption = (model.runs_to_plain(b["caption"])
                       if hasattr(model, "runs_to_plain")
                       else "".join(r.get("text", "") for r in b["caption"]))
            alt = (spec.get("alt", "") + " " + caption).strip() or caption
            shape._inline.docPr.set("descr", alt)
            shape._inline.docPr.set("title", figs.spec(b["id"]).get("title", b["id"]))
            cp = container.add_paragraph(style="Caption")
            cp.add_run("Figure. ").bold = True
            add_runs(cp, b["caption"], nums, base_color=INK_SOFT)
        elif t == "lines":
            for _ in range(b["n"]):
                p = container.add_paragraph(style="Writing Line")
                p.add_run(" ")
                _para_border(p, RULE, sz=4)
        elif t == "break":
            p = container.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run("\u2014\u2003\u25c7\u2003\u2014")
            r.font.color.rgb = _rgb(GOLD)
        prev = t


def _all_bold(runs):
    txt = [r for r in runs if r.get("text", "").strip()]
    return bool(txt) and all(r.get("b") for r in txt)


def identity_panel(doc, book):
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0)
    cell.width = Inches(CONTENT_IN)
    _shade(cell._tc, FOREST)
    _borders(cell._tc, left=(GOLD, 12), top=(GOLD, 12), bottom=(GOLD, 12))
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    p = cell.add_paragraph(style="Panel Label")
    p.add_run(book.get("edition", "First edition").upper())
    p = cell.add_paragraph(style="Panel Title")
    p.add_run(book["title"])
    p = cell.add_paragraph(style="Panel Sub")
    p.add_run(book["subtitle"])
    p = cell.add_paragraph(style="Panel Author")
    p.add_run(book["author"])
    p = cell.add_paragraph(style="Panel Label")
    p.add_run("TYPESET IN SOURCE SERIF 4 & SOURCE SANS 3")
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = Pt(8)


def part_page(doc, part, chapter_titles):
    t = doc.add_table(rows=1, cols=1)
    cell = t.cell(0, 0)
    cell.width = Inches(CONTENT_IN)
    _shade(cell._tc, FOREST)
    cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
    p = cell.add_paragraph(style="Panel Label")
    p.add_run(f"PART {ROMAN_PARTS[part['n']].upper()}")
    p = cell.add_paragraph(style="Part Title")
    p.add_run(part["title"])
    p = cell.add_paragraph(style="Part Strap")
    p.add_run(part.get("strapline", ""))
    p = cell.add_paragraph(style="Part Blurb")
    p.add_run(part.get("blurb", ""))
    for cn in part["chapters"]:
        p = cell.add_paragraph(style="Part Chapter")
        r = p.add_run(f"{cn:02d}  ")
        r.font.color.rgb = _rgb(GOLD)
        p.add_run(chapter_titles.get(cn, ""))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(0)
    sp.paragraph_format.line_spacing = Pt(8)


def render_docx(path: Path, sections, book, refs, nums, toc_entries, tmp: Path):
    tmp = Path(tmp)
    tmp.mkdir(parents=True, exist_ok=True)
    doc = Document()
    build_styles(doc)
    sec = doc.sections[0]
    sec.page_width = Inches(6)
    sec.page_height = Inches(9)
    sec.left_margin = Inches(0.89)
    sec.right_margin = Inches(0.72)
    sec.top_margin = Inches(0.86)
    sec.bottom_margin = Inches(0.86)
    sec.gutter = Inches(0)
    settings = doc.settings.element
    mirror = OxmlElement("w:mirrorMargins")
    settings.append(mirror)
    # running footer with a page field
    footer = sec.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr = footer.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    fr._r.addnext(fld)
    footer.style = doc.styles["Status Line"]

    chapter_titles = {c["n"]: c["title"] for c in book["chapters"]}
    bid = 1000
    first = True
    for s in sections:
        kind = s["kind"]
        if kind == "part":
            if not first:
                page_break(doc)
            part_page(doc, s["part"], chapter_titles)
            p = doc.add_paragraph(style="Part Label")
            bookmark(p, s["key"], bid)
            bid += 1
            first = False
            continue
        if not first:
            page_break(doc)
        first = False
        if kind == "front" and s["key"] == "fm01_title":
            identity_panel(doc, book)
            p = doc.add_paragraph(style="Status Line")
            p.add_run(f"Status: {book['status']}")
            bookmark(p, s["key"], bid)
            bid += 1
            render_blocks(doc, s["blocks"], nums, tmp)
            continue
        if kind == "contents":
            p = doc.add_paragraph(style="Part Label")
            p.add_run("CONTENTS")
            bookmark(p, s["key"], bid)
            bid += 1
            p = doc.add_paragraph(style="Status Line")
            p.add_run("This edition reflows; the PDF is the paginated record. "
                      "Entries below link to their sections.")
            for key, text, level in toc_entries:
                p = doc.add_paragraph(style="TOC Part" if level == 0 else "TOC Chapter")
                hyperlink(p, key, text, FOREST if level == 0 else CHARCOAL)
            continue
        if kind == "chapter":
            p = doc.add_paragraph(style="Part Label")
            p.add_run(f"PART {ROMAN_PARTS[s['part']['n']].upper()} \u00b7 "
                      f"{s['part']['title'].upper()}")
            p = doc.add_paragraph(style="Chapter Label")
            p.add_run(f"CHAPTER {s['n']}")
            p = doc.add_paragraph(style="Chapter Title")
            p.add_run(s["title"])
            bookmark(p, s["key"], bid)
            bid += 1
            _para_border(p, GOLD, sz=6)
            if s.get("deck"):
                dp = doc.add_paragraph(style="Deck")
                dp.add_run(s["deck"])
            render_blocks(doc, s["blocks"], nums, tmp, opening=True)
            continue
        # front / back sections
        p = doc.add_paragraph(style="Part Label")
        p.add_run("FRONT MATTER" if kind == "front" else "BACK MATTER")
        p = doc.add_paragraph(style="Front Title")
        p.add_run(s["title"])
        bookmark(p, s["key"], bid)
        bid += 1
        _para_border(p, GOLD, sz=6)
        style = ("Reference" if s["key"] in ("references", "index_subject") else None)
        render_blocks(doc, s["blocks"], nums, tmp, para_style=style)
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    doc.core_properties.title = book["title"]
    doc.core_properties.author = book["author"]
    doc.core_properties.subject = book["subtitle"]
    doc.core_properties.comments = book["status"]
    # The text is set in British English; en-GB drives spell-check and hyphenation
    # correctly in Word, where a bare "en" defaults to en-US.
    doc.core_properties.language = "en-GB"
    doc.core_properties.category = "Psychology / popular science"
    doc.core_properties.keywords = (
        "inherited behaviour; family patterns; attachment; emotion; avoidance; "
        "repair; behaviour change; production build")
    doc.save(str(path))
    return path
