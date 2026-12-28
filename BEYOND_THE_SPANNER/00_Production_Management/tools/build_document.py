#!/usr/bin/env python3
"""BEYOND THE SPANNER - shared document builder (Template System v0.1).

Builds a professionally formatted PDF (ReportLab) and an editable DOCX
(python-docx) from one Markdown source file.

Markdown conventions used by all programme documents:
  * YAML-style front matter between --- lines (title, subtitle, eyebrow,
    organiser, mode, duration, website, status_line, short_title).
  * # / ## / ### headings, paragraphs, - and 1. lists, pipe tables,
    > blockquote call-outs, **bold**, *italic*, `code`.
  * A line containing only [[PAGEBREAK]] starts a new page.
  * "- [ ]" renders as an unchecked checkbox (workbook/handbook forms).

Design system: see BTS_Design_System_Specification.md (Section 30 of the
master production prompt). Fonts embedded in the PDF are the openly
licensed Inter and Source Serif 4 families supplied in
00_Production_Management/assets/fonts/.
"""
import argparse, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.dirname(HERE)
FONTDIR = os.path.join(PROD, "assets", "fonts")
INSTITUTION = "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA"

NAVY = "#14263F"; NAVY_D = "#0E1E33"; GOLD = "#C9A24B"; GOLD_D = "#9A7B24"
SLATE = "#5B6B7C"; INK = "#212B36"; LIGHT = "#EEF2F5"; IVORY = "#FAF7EF"

# ---------------------------------------------------------------- markdown --
def parse_source(path):
    text = open(path, encoding="utf-8").read().replace("\r\n", "\n")
    meta, body = {}, text
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end != -1:
            for line in text[4:end].splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
            body = text[end + 5:]
    return meta, body.splitlines()


def strip_md(s):
    s = re.sub(r"`([^`]*)`", r"\1", s)
    s = re.sub(r"\*\*([^*]*)\*\*", r"\1", s)
    s = re.sub(r"\*([^*]*)\*", r"\1", s)
    return s.strip()


def blocks(lines):
    """Yield (kind, payload) blocks from markdown lines."""
    i, n = 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1; continue
        if line.strip() == "[[PAGEBREAK]]":
            yield ("pagebreak", None); i += 1; continue
        im = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", line.strip())
        if im:
            yield ("image", (im.group(1), im.group(2))); i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", line)
        if m:
            yield ("h", (len(m.group(1)), m.group(2).strip())); i += 1; continue
        if line.strip() in ("---", "***"):
            yield ("hr", None); i += 1; continue
        if line.lstrip().startswith("|"):
            rows = []
            while i < n and lines[i].lstrip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r"-{2,}:?", c or "-") for c in cells):
                    rows.append(cells)
                i += 1
            if rows:
                yield ("table", rows)
            continue
        if line.lstrip().startswith(">"):
            buf = []
            while i < n and lines[i].lstrip().startswith(">"):
                buf.append(lines[i].lstrip()[1:].strip()); i += 1
            yield ("quote", " ".join(buf)); continue
        lm = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", line)
        if lm:
            items = []
            while i < n:
                mm = re.match(r"^(\s*)([-*+]|\d+\.)\s+(.*)$", lines[i] or " ")
                if not mm:
                    break
                items.append((len(mm.group(1)) // 2, mm.group(2), mm.group(3)))
                i += 1
            yield ("list", items); continue
        buf = [line.strip()]; i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,4}\s|[-*+]|\d+\.)", lines[i]) \
                and not lines[i].lstrip().startswith(("|", ">", "![")) \
                and lines[i].strip() != "[[PAGEBREAK]]":
            buf.append(lines[i].strip()); i += 1
        yield ("para", " ".join(buf))


# --------------------------------------------------------------------- PDF --
def build_pdf(meta, blks, out_path, src_dir='.'):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                    Spacer, PageBreak, Table, TableStyle, HRFlowable,
                                    NextPageTemplate, KeepTogether, Image as RLImage)
    from reportlab.platypus.tableofcontents import TableOfContents

    def f(name, file):
        pdfmetrics.registerFont(TTFont(name, os.path.join(FONTDIR, file)))
    f("Serif", "SourceSerif4_400Regular.ttf"); f("Serif-Bold", "SourceSerif4_700Bold.ttf")
    f("Serif-Italic", "SourceSerif4_400Regular_Italic.ttf"); f("Serif-BoldItalic", "SourceSerif4_700Bold_Italic.ttf")
    f("Sans", "Inter_400Regular.ttf"); f("Sans-Med", "Inter_500Medium.ttf")
    f("Sans-Bold", "Inter_700Bold.ttf"); f("Sans-Italic", "Inter_400Regular_Italic.ttf")
    f("Sans-XBold", "Inter_800ExtraBold.ttf"); f("Sans-BoldItalic", "Inter_700Bold_Italic.ttf")
    pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold",
                                  italic="Serif-Italic", boldItalic="Serif-BoldItalic")
    pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold",
                                  italic="Sans-Italic", boldItalic="Sans-BoldItalic")

    C_NAVY = colors.HexColor(NAVY); C_NAVY_D = colors.HexColor(NAVY_D)
    C_GOLD = colors.HexColor(GOLD); C_GOLD_D = colors.HexColor(GOLD_D)
    C_SLATE = colors.HexColor(SLATE); C_INK = colors.HexColor(INK)
    C_LIGHT = colors.HexColor(LIGHT); C_WHITE = colors.white
    W, H = A4; M = 17 * mm; TEXTW = W - 2 * M

    def S(name, **kw):
        base = dict(fontName="Serif", fontSize=10.8, leading=16.8, textColor=C_INK)
        base.update(kw); return ParagraphStyle(name, **base)

    st_body = S("Body", alignment=TA_JUSTIFY, spaceAfter=5)
    st_body0 = S("Body0", alignment=TA_JUSTIFY, spaceAfter=5)
    st_list = S("List", alignment=TA_LEFT, spaceAfter=3)
    st_h1 = S("H1", fontName="Sans-XBold", fontSize=15, leading=19, textColor=C_NAVY,
              spaceBefore=18, spaceAfter=8, keepWithNext=1)
    st_h2 = S("H2", fontName="Sans-Bold", fontSize=12, leading=16, textColor=C_NAVY,
              spaceBefore=13, spaceAfter=5, keepWithNext=1)
    st_h3 = S("H3", fontName="Sans-Bold", fontSize=11, leading=15,
              textColor=colors.HexColor("#33465C"), spaceBefore=10, spaceAfter=4, keepWithNext=1)
    st_h4 = S("H4", fontName="Sans-Bold", fontSize=10.5, leading=14,
              textColor=C_GOLD_D, spaceBefore=8, spaceAfter=3, keepWithNext=1)
    st_cell = S("Cell", fontName="Sans", fontSize=8.4, leading=11.4)
    st_cellh = S("CellH", fontName="Sans-Bold", fontSize=8.4, leading=11.4, textColor=C_WHITE)
    st_note = S("Note", fontName="Sans", fontSize=9.6, leading=14.2, textColor=C_INK)
    st_cover_title = S("CoverTitle", fontName="Serif-Bold", fontSize=30, leading=36,
                       textColor=C_WHITE, alignment=TA_CENTER, spaceAfter=10)
    st_cover_sub = S("CoverSub", fontName="Serif-Italic", fontSize=14.5, leading=20,
                     textColor=colors.HexColor("#E8D9B0"), alignment=TA_CENTER, spaceAfter=8)
    st_cover_eye = S("CoverEye", fontName="Sans-Bold", fontSize=10, leading=14,
                     textColor=colors.HexColor("#C7CEDA"), alignment=TA_CENTER, spaceAfter=10)
    st_cover_meta = S("CoverMeta", fontName="Sans", fontSize=10.5, leading=16,
                      textColor=C_WHITE, alignment=TA_CENTER, spaceAfter=3)
    st_caption = S("Caption", fontName="Sans", fontSize=8.8, leading=12, alignment=TA_CENTER,
                   textColor=colors.HexColor("#4A5A6A"), spaceBefore=4, spaceAfter=12)
    st_toc_t = S("TocTitle", fontName="Serif-Bold", fontSize=22, leading=28,
                 textColor=C_NAVY, spaceAfter=12)

    def inline(s, style_font="Serif"):
        import html as _h
        s = _h.escape(s)
        s = re.sub(r"`([^`]*)`", r'<font name="Sans-Bold">\1</font>', s)
        s = re.sub(r"\*\*([^*]*)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"\*([^*]*)\*", r"<i>\1</i>", s)
        return s

    short_title = meta.get("short_title", meta.get("title", "Programme Document"))

    def on_cover(canv, doc):
        canv.saveState()
        canv.setFillColor(C_NAVY); canv.rect(0, 0, W, H, stroke=0, fill=1)
        canv.setFillColor(C_NAVY_D); canv.rect(0, H - 26 * mm, W, 26 * mm, stroke=0, fill=1)
        canv.setFillColor(C_GOLD); canv.rect(0, 22 * mm, W, 1.2 * mm, stroke=0, fill=1)
        canv.setFillColor(colors.HexColor("#C7CEDA")); canv.setFont("Sans", 8.5)
        canv.drawCentredString(W / 2, 14 * mm, INSTITUTION)
        canv.setFont("Sans", 7.5); canv.setFillColor(colors.HexColor("#8E9BB0"))
        canv.drawCentredString(W / 2, 9.5 * mm, meta.get("website", ""))
        canv.restoreState()

    def on_body(canv, doc):
        canv.saveState()
        canv.setStrokeColor(C_GOLD); canv.setLineWidth(1.4)
        canv.line(M, H - 13 * mm, W - M, H - 13 * mm)
        canv.setFillColor(C_SLATE); canv.setFont("Sans", 7)
        canv.drawString(M, H - 10.5 * mm, short_title.upper())
        canv.setFont("Sans", 7)
        canv.drawString(M, 12 * mm, INSTITUTION)
        canv.drawRightString(W - M, 12 * mm, f"Page {canv.getPageNumber()}")
        _status = meta.get("status_line", "DRAFT FOR REVIEW").split(" — ")[0].split(" - ")[0]
        canv.setFont("Sans", 6.5)
        canv.drawCentredString(W / 2 + 12 * mm, 12 * mm, _status[:44])
        canv.restoreState()

    class Doc(BaseDocTemplate):
        def afterFlowable(self, fl):
            if isinstance(fl, Paragraph):
                st = fl.style.name
                if st in ("H1", "H2"):
                    lvl = 0 if st == "H1" else 1
                    txt = fl.getPlainText()
                    self.notify("TOCEntry", (lvl, txt, self.page))

    doc = Doc(out_path, pagesize=A4, leftMargin=M, rightMargin=M,
              topMargin=18 * mm, bottomMargin=16 * mm,
              title=meta.get("title", ""), author=INSTITUTION)
    cover_frame = Frame(M, 30 * mm, TEXTW, H - 62 * mm, id="cover")
    body_frame = Frame(M, 16 * mm, TEXTW, H - 34 * mm, id="body")
    doc.addPageTemplates([PageTemplate(id="Cover", frames=[cover_frame], onPage=on_cover),
                          PageTemplate(id="Body", frames=[body_frame], onPage=on_body)])

    story = []
    story.append(Spacer(1, 26 * mm))
    story.append(Paragraph(meta.get("eyebrow", "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA"),
                           st_cover_eye))
    story.append(Paragraph(inline(meta.get("title", "")), st_cover_title))
    if meta.get("subtitle"):
        story.append(Paragraph(inline(meta["subtitle"]), st_cover_sub))
    story.append(Spacer(1, 4 * mm))
    story.append(HRFlowable(width="36%", thickness=1.6, color=C_GOLD, hAlign="CENTER"))
    story.append(Spacer(1, 8 * mm))
    if meta.get("slogan"):
        story.append(Paragraph(inline(meta["slogan"]), st_cover_sub))
        story.append(Spacer(1, 4 * mm))
    for key, lab in (("doc_label", None), ("organiser", "Organising Institution"),
                     ("mode", "Mode of Delivery"), ("duration", "Programme Duration"),
                     ("website", "Website"), ("president", "President / Chancellor"),
                     ("status_line", "Document Status")):
        if meta.get(key):
            txt = f"<b>{lab}:</b> {inline(meta[key])}" if lab else inline(meta[key])
            story.append(Paragraph(txt, st_cover_meta))
    story.append(NextPageTemplate("Body")); story.append(PageBreak())

    toc = TableOfContents()
    toc.levelStyles = [
        ParagraphStyle("TOC1", fontName="Sans-Bold", fontSize=10.5, leading=17,
                       textColor=C_NAVY, leftIndent=2),
        ParagraphStyle("TOC2", fontName="Sans", fontSize=9.5, leading=15,
                       textColor=C_INK, leftIndent=14),
    ]
    story.append(Paragraph("Contents", st_toc_t))
    story.append(toc)
    story.append(PageBreak())

    counters = {}
    for kind, payload in blks:
        if kind == "pagebreak":
            story.append(PageBreak())
        elif kind == "hr":
            story.append(HRFlowable(width="100%", thickness=0.8, color=C_GOLD,
                                    spaceBefore=6, spaceAfter=10))
        elif kind == "h":
            lvl, txt = payload
            st = {1: st_h1, 2: st_h2, 3: st_h3, 4: st_h4}[lvl]
            story.append(Paragraph(inline(txt), st))
        elif kind == "image":
            alt, rel = payload
            ipath = rel if os.path.isabs(rel) else os.path.join(src_dir, rel)
            if os.path.exists(ipath):
                from PIL import Image as PILImage
                iw, ih = PILImage.open(ipath).size
                scale = TEXTW / iw
                img = RLImage(ipath, width=TEXTW, height=ih * scale)
                story.append(Spacer(1, 4)); story.append(img)
                story.append(Paragraph(inline(alt), st_caption))
            else:
                story.append(Paragraph(inline(f"[Figure missing: {alt}]"), st_caption))
        elif kind == "quote":
            inner = [[Paragraph(inline(payload), st_note)]]
            t = Table(inner, colWidths=[TEXTW - 12])
            t.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor(IVORY)),
                ("BOX", (0, 0), (-1, -1), 0.8, C_GOLD),
                ("LINEBEFORE", (0, 0), (0, -1), 3, C_GOLD),
                ("LEFTPADDING", (0, 0), (-1, -1), 10), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                ("TOPPADDING", (0, 0), (-1, -1), 8), ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]))
            story.append(Spacer(1, 2)); story.append(t); story.append(Spacer(1, 6))
        elif kind == "list":
            counters = {}
            for lvl, marker, txt in payload:
                checkbox = txt.startswith("[ ] ")
                if checkbox:
                    txt = txt[4:]
                if marker[0].isdigit():
                    counters[lvl] = counters.get(lvl, 0) + 1
                    prefix = f"{counters[lvl]}."
                else:
                    prefix = "☐" if checkbox else "•"
                ind = 14 + lvl * 16
                st = ParagraphStyle(f"L{lvl}", parent=st_list, leftIndent=ind,
                                    firstLineIndent=-11, spaceAfter=3)
                story.append(Paragraph(f"{prefix}&nbsp;&nbsp;{inline(txt)}", st))
        elif kind == "table":
            rows = payload
            ncols = max(len(r) for r in rows)
            weights = []
            for c in range(ncols):
                mx = max(len(strip_md(r[c])) if c < len(r) else 4 for r in rows)
                wgt = max(6.0, min(46.0, mx ** 0.62))
                if rows and c < len(rows[0]) and strip_md(rows[0][c]).upper() == "ID":
                    wgt *= 2.3  # keep identifiers such as BTS-PM-001 unbroken
                weights.append(wgt)
            tot = sum(weights)
            widths = [TEXTW * w / tot for w in weights]
            data = []
            for ri, r in enumerate(rows):
                row = []
                for c in range(ncols):
                    txt = r[c] if c < len(r) else ""
                    row.append(Paragraph(inline(txt), st_cellh if ri == 0 else st_cell))
                data.append(row)
            t = Table(data, colWidths=widths, repeatRows=1)
            style = [
                ("BACKGROUND", (0, 0), (-1, 0), C_NAVY),
                ("LINEBELOW", (0, 0), (-1, 0), 1.6, C_GOLD),
                ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C4CEDA")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]
            for ri in range(1, len(data)):
                if ri % 2 == 0:
                    style.append(("BACKGROUND", (0, ri), (-1, ri), C_LIGHT))
            t.setStyle(TableStyle(style))
            story.append(Spacer(1, 3)); story.append(t); story.append(Spacer(1, 8))
        elif kind == "para":
            story.append(Paragraph(inline(payload), st_body))
    doc.multiBuild(story)
    return out_path


# ------------------------------------------------------------------- DOCX --
def build_docx(meta, blks, out_path, src_dir='.'):
    from docx import Document
    from docx.shared import Pt, Mm, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
    from docx.enum.table import WD_TABLE_ALIGNMENT
    from docx.enum.section import WD_SECTION
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement

    def rgb(h):
        return RGBColor(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16))

    doc = Document()
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Mm(297), Mm(210)
    sec.top_margin = sec.bottom_margin = Mm(18)
    sec.left_margin = sec.right_margin = Mm(17)
    sec.different_first_page_header_footer = True

    normal = doc.styles["Normal"]
    normal.font.name = "Inter"; normal.font.size = Pt(10.5)
    normal.font.color.rgb = rgb(INK)
    normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.line_spacing = 1.22
    for nm, size, col, font in (("Heading 1", 16, NAVY, "Montserrat"),
                                ("Heading 2", 13, NAVY, "Montserrat"),
                                ("Heading 3", 11.5, "#33465C", "Montserrat")):
        st = doc.styles[nm]
        st.font.name = font; st.font.size = Pt(size); st.font.bold = True
        st.font.color.rgb = rgb(col)
        st.paragraph_format.space_before = Pt(14); st.paragraph_format.space_after = Pt(6)
        st.paragraph_format.keep_with_next = True

    def rich(par, text, size=10.5, font="Inter", italic=False, bold=False,
             color=None, align=None):
        tokens = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text)
        for tok in tokens:
            if not tok:
                continue
            is_b = is_i = False
            if tok.startswith("**") and tok.endswith("**"):
                tok = tok[2:-2]; is_b = True
            elif tok.startswith("*") and tok.endswith("*"):
                tok = tok[1:-1]; is_i = True
            elif tok.startswith("`") and tok.endswith("`"):
                tok = tok[1:-1]; is_b = True
            r = par.add_run(tok)
            r.font.name = font; r.font.size = Pt(size)
            r.bold = bold or is_b; r.italic = italic or is_i
            if color:
                r.font.color.rgb = rgb(color)
        if align is not None:
            par.alignment = align
        return par

    def shade(cell, hexcol):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd"); shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), hexcol[1:]); tcPr.append(shd)

    def page_field(par):
        r = par.add_run()
        f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = " PAGE "
        f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
        r._r.append(f1); r._r.append(it); r._r.append(f2)

    footer = sec.footer.paragraphs[0]
    rich(footer, f"{INSTITUTION}  |  {meta.get('status_line','DRAFT FOR REVIEW')}  |  Page ", size=7.5)
    page_field(footer)

    # cover
    for _ in range(4):
        doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rich(p, meta.get("eyebrow", INSTITUTION), size=11, font="Montserrat", bold=True, color=SLATE)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rich(p, meta.get("title", ""), size=28, font="Montserrat", bold=True, color=NAVY)
    if meta.get("subtitle"):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rich(p, meta["subtitle"], size=13, italic=True, color=GOLD_D)
    if meta.get("slogan"):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rich(p, meta["slogan"], size=11, italic=True, color=GOLD_D)
    doc.add_paragraph()
    for key, lab in (("doc_label", None), ("organiser", "Organising Institution"),
                     ("mode", "Mode of Delivery"), ("duration", "Programme Duration"),
                     ("website", "Website"), ("president", "President / Chancellor"),
                     ("status_line", "Document Status")):
        if meta.get(key):
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            rich(p, f"{lab}: {meta[key]}" if lab else meta[key], size=10.5)
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rich(p, INSTITUTION, size=9, bold=True, color=GOLD_D)
    p.add_run().add_break(WD_BREAK.PAGE)

    # contents field (updates in Word/LibreOffice)
    doc.add_heading("Contents", level=1)
    p = doc.add_paragraph()
    r = p.add_run()
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve")
    it.text = ' TOC \\o "1-2" \\h \\z \\u '
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate")
    f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end")
    r._r.append(f1); r._r.append(it); r._r.append(f2); r._r.append(f3)
    p = doc.add_paragraph()
    rich(p, "Right-click and choose “Update Field” in Word to refresh page numbers "
            "after editing.", size=8.5, italic=True, color=SLATE)
    p.add_run().add_break(WD_BREAK.PAGE)

    counters = {}
    for kind, payload in blks:
        if kind == "pagebreak":
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif kind == "hr":
            p = doc.add_paragraph()
            pPr = p._p.get_or_add_pPr(); pbdr = OxmlElement("w:pBdr")
            bot = OxmlElement("w:bottom"); bot.set(qn("w:val"), "single")
            bot.set(qn("w:sz"), "8"); bot.set(qn("w:space"), "4"); bot.set(qn("w:color"), GOLD[1:])
            pbdr.append(bot); pPr.append(pbdr)
        elif kind == "h":
            lvl, txt = payload
            h = doc.add_heading(level=min(lvl, 3))
            rich(h, strip_md(txt), size={1: 16, 2: 13, 3: 11.5}.get(lvl, 11.5),
                 font="Montserrat", bold=True, color={1: NAVY, 2: NAVY, 3: "#33465C"}.get(lvl, NAVY))
        elif kind == "image":
            alt, rel = payload
            ipath = rel if os.path.isabs(rel) else os.path.join(src_dir, rel)
            pcap = doc.add_paragraph(); pcap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if os.path.exists(ipath):
                run = pcap.add_run(); run.add_picture(ipath, width=Mm(168))
                pc = doc.add_paragraph(); pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
                rich(pc, alt, size=9, italic=True, color=SLATE)
            else:
                rich(pcap, f"[Figure missing: {alt}]", size=9, italic=True)
        elif kind == "quote":
            t = doc.add_table(rows=1, cols=1); t.style = "Table Grid"
            cell = t.rows[0].cells[0]; shade(cell, IVORY)
            rich(cell.paragraphs[0], payload, size=9.5)
            doc.add_paragraph()
        elif kind == "list":
            counters = {}
            for lvl, marker, txt in payload:
                checkbox = txt.startswith("[ ] ")
                if checkbox:
                    txt = txt[4:]
                if marker[0].isdigit():
                    counters[lvl] = counters.get(lvl, 0) + 1
                    prefix = f"{counters[lvl]}. "
                else:
                    prefix = "☐ " if checkbox else "• "
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Mm(8 + lvl * 6)
                p.paragraph_format.first_line_indent = Mm(-5)
                p.paragraph_format.space_after = Pt(3)
                rich(p, prefix + txt, size=10.5)
        elif kind == "table":
            rows = payload
            ncols = max(len(r) for r in rows)
            t = doc.add_table(rows=len(rows), cols=ncols)
            t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
            for ri, rdata in enumerate(rows):
                for ci in range(ncols):
                    cell = t.rows[ri].cells[ci]
                    txt = rdata[ci] if ci < len(rdata) else ""
                    par = cell.paragraphs[0]
                    if ri == 0:
                        shade(cell, NAVY)
                        rich(par, txt, size=9, bold=True, color="#FFFFFF")
                    else:
                        if ri % 2 == 0:
                            shade(cell, LIGHT)
                        rich(par, txt, size=9)
            doc.add_paragraph()
        elif kind == "para":
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            rich(p, payload, size=10.5)
    doc.core_properties.title = meta.get("title", "")
    doc.core_properties.author = INSTITUTION
    doc.save(out_path)
    return out_path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source"); ap.add_argument("--out-dir", default=None)
    args = ap.parse_args()
    meta, lines = parse_source(args.source)
    blks = list(blocks(lines))
    out_dir = args.out_dir or os.path.dirname(os.path.abspath(args.source))
    base = os.path.splitext(os.path.basename(args.source))[0]
    pdf = os.path.join(out_dir, base + ".pdf")
    docx = os.path.join(out_dir, base + ".docx")
    src_dir = os.path.dirname(os.path.abspath(args.source))
    build_pdf(meta, blks, pdf, src_dir)
    build_docx(meta, blks, docx, src_dir)
    import fitz
    with fitz.open(pdf) as d:
        pages = d.page_count
    print(f"BUILT {pdf} ({pages} pages) + {docx}")
    return pages


if __name__ == "__main__":
    sys.exit(0 if main() else 1)
