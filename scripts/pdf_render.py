"""Typeset PDF interior (ReportLab). 6 x 9 in, mirrored margins, recto openings.

Page-parity work is done through ActionFlowable subclasses: ReportLab defers
page begins onto ``doc._hanging``, so a flowable that wants to control the
parity of the page it lands on must flush that queue itself.
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT, TA_RIGHT
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (ActionFlowable, BaseDocTemplate, CondPageBreak,
                                Flowable, Frame, NextPageTemplate, PageBreak,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

import figures as figs
from model import runs_to_plain
from theme import (BOX_WEIGHT, AMBER, AMBER_TINT, BODY, BODY_B, BODY_BI, BODY_I, BOX_STYLE,
                   CHARCOAL, DISPLAY, DISPLAY_L, FONT_FILES, FOREST, FOREST_TINT,
                   GOLD, GOLD_TINT, INK_SOFT, IVORY, NEUTRAL_TINT, ROMAN_PARTS,
                   RULE, SANS, SANS_B, TYPE, font_path, roman)

W, H = 432.0, 648.0
INNER, OUTER, TOP, BOTTOM = 64.0, 52.0, 62.0, 62.0
FW, FH = W - INNER - OUTER, H - TOP - BOTTOM

_FONTS_DONE = False


def register_fonts():
    global _FONTS_DONE
    if _FONTS_DONE:
        return
    for name in FONT_FILES:
        pdfmetrics.registerFont(TTFont(name, str(font_path(name))))
    for normal, bold, italic, bi in [
        (BODY, BODY_B, BODY_I, BODY_BI),
        ("SourceSerif4-Light", BODY_B, "SourceSerif4-LightIt", BODY_BI),
        (DISPLAY, "SourceSerif4Display-Semibold", BODY_I, BODY_BI),
        (DISPLAY_L, "SourceSerif4Display-Semibold", BODY_I, BODY_BI),
        (SANS, SANS_B, "SourceSans3-It", "SourceSans3-Bold"),
    ]:
        pdfmetrics.registerFontFamily(normal, normal=normal, bold=bold,
                                      italic=italic, boldItalic=bi)
    _FONTS_DONE = True


# --------------------------------------------------------------------------- styles
def _ps(name, font, size, lead, **kw):
    base = dict(fontName=font, fontSize=size, leading=lead,
                textColor=HexColor(CHARCOAL), hyphenationLang="en_GB",
                hyphenationMinWordLength=6, embeddedHyphenation=1,
                spaceBefore=0, spaceAfter=0,
                # Composition rule: never leave a single line of a paragraph
                # stranded at the head or foot of a page. ReportLab allows
                # widows by default; the measured first build had 39 of them.
                allowWidows=0, allowOrphans=0)
    base.update(kw)
    return ParagraphStyle(name, **base)


def styles():
    return {
        "body": _ps("body", *TYPE["body"], alignment=TA_JUSTIFY, firstLineIndent=14),
        "body_first": _ps("body_first", *TYPE["body"], alignment=TA_LEFT,
                          firstLineIndent=0),
        "h2": _ps("h2", *TYPE["h2"], textColor=HexColor(FOREST), spaceBefore=15,
                  spaceAfter=6, alignment=TA_LEFT, keepWithNext=1),
        "h3": _ps("h3", *TYPE["h3"], textColor=HexColor(AMBER), spaceBefore=10,
                  spaceAfter=4, alignment=TA_LEFT, keepWithNext=1),
        "deck": _ps("deck", *TYPE["deck"], textColor=HexColor(INK_SOFT),
                    alignment=TA_LEFT, spaceAfter=4),
        "chap_title": _ps("chap_title", *TYPE["chap_title"], textColor=HexColor(FOREST),
                          alignment=TA_LEFT, spaceAfter=7),
        "box": _ps("box", *TYPE["box_body"], alignment=TA_LEFT, spaceAfter=5.5),
        "box_title": _ps("box_title", BODY_B, 10.6, 14.0, textColor=HexColor(FOREST),
                         alignment=TA_LEFT, spaceAfter=5),
        "caption": _ps("caption", *TYPE["caption"], textColor=HexColor(INK_SOFT),
                       alignment=TA_LEFT, spaceBefore=4),
        "quote": _ps("quote", BODY_I, 11.0, 15.4, textColor=HexColor(INK_SOFT),
                     alignment=TA_LEFT, leftIndent=14, rightIndent=10,
                     spaceBefore=7, spaceAfter=7),
        "bullet": _ps("bullet", BODY, 10.4, 15.0, alignment=TA_LEFT, leftIndent=14,
                      firstLineIndent=0, spaceAfter=3.5, bulletFontName=SANS,
                      bulletFontSize=9.0, bulletIndent=1),
        "cell": _ps("cell", SANS, 8.6, 11.6, alignment=TA_LEFT),
        "cell_head": _ps("cell_head", SANS_B, 8.6, 11.6, alignment=TA_LEFT,
                         textColor=HexColor(IVORY)),
        "fm_title": _ps("fm_title", DISPLAY, 19.0, 23.0, textColor=HexColor(FOREST),
                        alignment=TA_LEFT, spaceAfter=10),
        "ref": _ps("ref", BODY, 9.4, 13.0, alignment=TA_LEFT, leftIndent=16,
                   firstLineIndent=-16, spaceAfter=6),
        "part_title": _ps("part_title", *TYPE["part_title"], textColor=HexColor(IVORY),
                          alignment=TA_LEFT),
        "idx": _ps("idx", BODY, 9.6, 13.2, alignment=TA_LEFT, leftIndent=12,
                   firstLineIndent=-12, spaceAfter=3),
    }


ST = None


def _st():
    global ST
    if ST is None:
        ST = styles()
    return ST


# --------------------------------------------------------------------------- inline
def markup(runs, nums=None, cite_color=GOLD, cite_size=7.0) -> str:
    out = []
    for r in runs:
        if "cite" in r:
            n = (nums or {}).get(r["cite"])
            if n is None:
                raise KeyError(f"unresolved citation '{r['cite']}'")
            out.append(f'<super><font color="{cite_color}" size="{cite_size}">'
                       f'{n}</font></super>')
            continue
        t = escape(r.get("text", ""))
        if r.get("b") and r.get("i"):
            t = f"<b><i>{t}</i></b>"
        elif r.get("b"):
            t = f"<b>{t}</b>"
        elif r.get("i"):
            t = f"<i>{t}</i>"
        out.append(t)
    return "".join(out)


def is_all_bold(runs) -> bool:
    txt = [r for r in runs if r.get("text", "").strip()]
    return bool(txt) and all(r.get("b") for r in txt)


# --------------------------------------------------------------------------- flowables
class TrackedText(Flowable):
    """Letter-spaced label. Paragraph has no character-spacing control."""

    def __init__(self, text, font=SANS_B, size=7.6, tracking=1.5,
                 color=GOLD, align="left", space_after=4):
        super().__init__()
        self.text, self.font, self.size = text, font, size
        self.tracking, self.color, self.align = tracking, color, align
        self.space_after = space_after

    def wrap(self, aW, aH):
        self.width = aW
        self.height = self.size * 1.25 + self.space_after
        return aW, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFont(self.font, self.size)
        c.setFillColor(HexColor(self.color))
        tw = (c.stringWidth(self.text, self.font, self.size)
              + self.tracking * max(0, len(self.text) - 1))
        x = 0
        if self.align == "center":
            x = (self.width - tw) / 2.0
        elif self.align == "right":
            x = self.width - tw
        t = c.beginText(x, self.space_after + self.size * 0.16)
        t.setFont(self.font, self.size)
        t.setCharSpace(self.tracking)
        t.textOut(self.text)
        c.drawText(t)
        c.restoreState()


class Rule(Flowable):
    def __init__(self, width=None, thickness=0.7, color=GOLD, before=4, after=8,
                 align="left"):
        super().__init__()
        self._w, self.th, self.color = width, thickness, color
        self.before, self.after, self.align = before, after, align

    def wrap(self, aW, aH):
        self.width = aW
        self.height = self.before + self.th + self.after
        return aW, self.height

    def draw(self):
        w = self._w or self.width
        x = 0
        if self.align == "center":
            x = (self.width - w) / 2.0
        elif self.align == "right":
            x = self.width - w
        self.canv.saveState()
        self.canv.setStrokeColor(HexColor(self.color))
        self.canv.setLineWidth(self.th)
        y = self.after
        self.canv.line(x, y, x + w, y)
        self.canv.restoreState()


class Diamond(Flowable):
    """Section break: hairline, gold lozenge, hairline."""

    def wrap(self, aW, aH):
        self.width = aW
        self.height = 24
        return aW, 24

    def draw(self):
        c = self.canv
        c.saveState()
        c.setStrokeColor(HexColor(RULE))
        c.setLineWidth(0.4)
        cx, cy = self.width / 2.0, 12
        c.line(0, cy, cx - 16, cy)
        c.line(cx + 16, cy, self.width, cy)
        c.setFillColor(HexColor(GOLD))
        p = c.beginPath()
        p.moveTo(cx, cy + 3.1)
        p.lineTo(cx + 3.1, cy)
        p.lineTo(cx, cy - 3.1)
        p.lineTo(cx - 3.1, cy)
        p.close()
        c.drawPath(p, stroke=0, fill=1)
        c.restoreState()


class WritingLines(Flowable):
    def __init__(self, n=2, lead=20.0):
        super().__init__()
        self.n, self.lead = max(1, min(40, n)), lead

    def wrap(self, aW, aH):
        self.width = aW
        self.height = self.n * self.lead + 6
        return aW, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setStrokeColor(HexColor(RULE))
        c.setLineWidth(0.4)
        for i in range(self.n):
            y = self.height - 6 - (i + 1) * self.lead + 4
            c.line(0, y, self.width, y)
        c.restoreState()


class FigureFlow(Flowable):
    def __init__(self, fid):
        super().__init__()
        self.fid = fid
        self.sp = figs.spec(fid)

    def wrap(self, aW, aH):
        self.width = aW
        self.height = aW * self.sp["height"] / float(self.sp["width"])
        return aW, self.height

    def draw(self):
        figs.draw_vector(self.canv, self.sp, 0, 0, self.width)


class IdentityPanel(Flowable):
    """Provisional cover stand-in. No supplied artwork exists in this workspace."""

    def __init__(self, book, height=252.0):
        super().__init__()
        self.book, self.h = book, height

    def wrap(self, aW, aH):
        self.width = aW
        self.height = self.h
        return aW, self.h

    def draw(self):
        c, w, h = self.canv, self.width, self.height
        c.saveState()
        c.setFillColor(HexColor(FOREST))
        c.rect(0, 0, w, h, stroke=0, fill=1)
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.6)
        c.rect(9, 9, w - 18, h - 18, stroke=1, fill=0)
        x = 24
        c.setFillColor(HexColor(GOLD))
        c.saveState()
        t = c.beginText(x, h - 34)
        t.setFont(SANS_B, 6.6)
        t.setCharSpace(1.6)
        t.textOut(self.book.get("edition", "First edition").upper())
        c.drawText(t)
        c.restoreState()
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.8)
        c.line(x, h - 44, x + 40, h - 44)
        title = Paragraph(escape(self.book["title"]),
                          _ps("ptitle", DISPLAY, 25.0, 28.0,
                              textColor=HexColor(IVORY), alignment=TA_LEFT))
        tw, th = title.wrap(w - 2 * x, h)
        title.drawOn(c, x, h - 62 - th)
        y = h - 74 - th
        sub = Paragraph(escape(self.book["subtitle"]),
                        _ps("psub", BODY_I, 11.2, 14.6,
                            textColor=HexColor(GOLD), alignment=TA_LEFT))
        sw, sh = sub.wrap(w - 2 * x, h)
        sub.drawOn(c, x, y - sh)
        y -= sh + 14
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.5)
        c.line(x, y, x + 40, y)
        c.setFillColor(HexColor(IVORY))
        c.setFont(BODY_B, 11.0)
        c.drawString(x, y - 20, self.book["author"])
        c.setFillColor(HexColor(GOLD))
        c.saveState()
        t = c.beginText(x, 24)
        t.setFont(SANS, 6.4)
        t.setCharSpace(1.1)
        t.textOut("TYPESET IN SOURCE SERIF 4 & SOURCE SANS 3")
        c.drawText(t)
        c.restoreState()
        c.restoreState()


def _flush(doc):
    guard = 0
    while doc._hanging and guard < 8:
        doc._hanging.pop(0).apply(doc)
        guard += 1


class RectoStart(ActionFlowable):
    """Open on a recto page, inserting an unnumbered blank verso if needed."""

    def __init__(self, running="", suppress=True):
        super().__init__(action=())
        self.running, self.suppress = running, suppress

    def apply(self, doc):
        doc.handle_pageBreak()
        if (doc.page + 1) % 2 == 0:
            doc._blank_page = True
            _flush(doc)
            doc.handle_pageBreak()
        if self.running:
            doc.running = self.running
        doc.suppress = self.suppress
        _flush(doc)


class BodyStart(ActionFlowable):
    """Switch from roman front matter to arabic body folios, on a recto.

    When a part is supplied the same page becomes the part title page, so the
    transition costs no extra leaf.
    """

    def __init__(self, running="", part=None):
        super().__init__(action=())
        self.running, self.part = running, part

    def apply(self, doc):
        doc.handle_pageBreak()
        if (doc.page + 1) % 2 == 0:
            doc._blank_page = True
            _flush(doc)
            doc.handle_pageBreak()
        doc.section = "body"
        doc.front_page_offset = doc.page
        doc.running = self.running
        doc.suppress = True
        if self.part is not None:
            NextPageTemplate("part").apply(doc)
            doc.part_data = self.part
            doc._setPageTemplate()
        _flush(doc)


class PartStart(ActionFlowable):
    """Part title page on a recto, painted by the 'part' page template."""

    def __init__(self, part):
        super().__init__(action=())
        self.part = part

    def apply(self, doc):
        doc.handle_pageBreak()
        if (doc.page + 1) % 2 == 0:
            doc._blank_page = True
            _flush(doc)
            doc.handle_pageBreak()
        NextPageTemplate("part").apply(doc)
        doc.part_data = self.part
        doc._setPageTemplate()
        doc.suppress = True
        _flush(doc)


class PartEnd(ActionFlowable):
    def __init__(self):
        super().__init__(action=())

    def apply(self, doc):
        NextPageTemplate("body").apply(doc)


class Anchor(Flowable):
    """Zero-height bookmark, outline entry and contents anchor."""

    def __init__(self, key, text, level=0, outline=True):
        super().__init__()
        self.key, self.text, self.level, self.outline = key, text, level, outline
        self.width = self.height = 0

    def wrap(self, aW, aH):
        return 0, 0

    def draw(self):
        self.canv.bookmarkPage(self.key)


class TocLine(Flowable):
    """One contents line with a real dot leader and a right-aligned folio."""

    def __init__(self, key, text, folio, level=0):
        super().__init__()
        self.key, self.text, self.folio, self.level = key, text, folio, level

    def wrap(self, aW, aH):
        self.width = aW
        self.lead = 15.0 if self.level == 0 else 13.6
        self.height = self.lead + (5 if self.level == 0 else 0)
        return aW, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        font = BODY_B if self.level == 0 else BODY
        size = 10.2 if self.level == 0 else 9.7
        x = 0 if self.level == 0 else 15
        base = self.height - self.lead + 3.4
        col = FOREST if self.level == 0 else CHARCOAL
        c.setFont(font, size)
        c.setFillColor(HexColor(col))
        c.drawString(x, base, self.text)
        tw = c.stringWidth(self.text, font, size)
        fol = self.folio or ""
        c.setFont(BODY_B if self.level == 0 else BODY, size)
        fw = c.stringWidth(fol, BODY_B if self.level == 0 else BODY, size)
        c.setFillColor(HexColor(FOREST))
        c.drawRightString(self.width, base, fol)
        gap0, gap1 = x + tw + 5, self.width - fw - 6
        if gap1 > gap0:
            c.setFont(BODY, size)
            c.setFillColor(HexColor(RULE))
            dot = c.stringWidth(". ", BODY, size)
            n = int((gap1 - gap0) / dot)
            c.drawString(gap0, base, ". " * max(0, n))
        c.linkRect("", self.key, (0, base - 3, self.width, base + size),
                   relative=1, thickness=0)
        c.restoreState()


# --------------------------------------------------------------------------- blocks
def box_flowables(b, nums, width=None):
    width = width or FW
    label, accent, bg = BOX_STYLE.get(b["kind"], ("Note", INK_SOFT, GOLD_TINT))
    inner = [TrackedText(label.upper(), size=7.4, tracking=1.7, color=accent,
                         space_after=5)]
    if b["title"]:
        inner.append(Paragraph(escape(b["title"]), _st()["box_title"]))
    inner += blocks_to_flowables(b["blocks"], nums, in_box=True, width=width - 23)
    t = Table([[inner]], colWidths=[width], splitByRow=1, splitInRow=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), HexColor(bg)),
        ("LINEBEFORE", (0, 0), (0, -1),
         BOX_WEIGHT.get(b["kind"], 2.4), HexColor(accent)),
        ("LEFTPADDING", (0, 0), (-1, -1), 12),
        ("RIGHTPADDING", (0, 0), (-1, -1), 11),
        ("TOPPADDING", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ]))
    # never leave a box label stranded at the foot of a page
    return [CondPageBreak(84), Spacer(1, 7), t, Spacer(1, 9)]


def table_flowable(b, nums, width=None):
    width = width or FW
    ncol = len(b["header"])
    data = [[Paragraph(markup(c, nums), _st()["cell_head"]) for c in b["header"]]]
    for row in b["rows"]:
        cells = list(row) + [[]] * (ncol - len(row))
        data.append([Paragraph(markup(c, nums), _st()["cell"]) for c in cells[:ncol]])
    weights = []
    for i in range(ncol):
        wmax = len(runs_to_plain(b["header"][i]))
        for row in b["rows"]:
            if i < len(row):
                wmax = max(wmax, len(runs_to_plain(row[i])))
        weights.append(max(6, wmax) ** 0.72)
    tot = sum(weights)
    widths = [max(width * 0.13, width * w / tot) for w in weights]
    scale = width / sum(widths)
    widths = [w * scale for w in widths]
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    cmds = [
        ("BACKGROUND", (0, 0), (-1, 0), HexColor(FOREST)),
        ("LINEBELOW", (0, 0), (-1, 0), 0.9, HexColor(GOLD)),
        ("GRID", (0, 1), (-1, -1), 0.3, HexColor(RULE)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    for r in range(1, len(data)):
        cmds.append(("BACKGROUND", (0, r), (-1, r),
                     HexColor(GOLD_TINT if r % 2 == 0 else IVORY)))
    t.setStyle(TableStyle(cmds))
    return [CondPageBreak(58), Spacer(1, 6), t, Spacer(1, 8)]


def blocks_to_flowables(blocks, nums, in_box=False, width=None, opening=False,
                        para_style=None):
    width = width or FW
    out = []
    prev = None
    for idx, b in enumerate(blocks):
        t = b["type"]
        if t == "para":
            if para_style == "idx":
                # hanging indent for entries only; the intro and closing note
                # are ordinary prose paragraphs
                plain = "".join(r.get("text", "") if isinstance(r, dict) else str(r)
                                for r in b["text"])
                key = "idx" if " \u2014 " in plain else "body"
            elif para_style:
                key = para_style
            elif in_box:
                key = "box"
            elif prev in (None, "heading", "box", "list", "table", "figure",
                          "break", "lines") or is_all_bold(b["text"]):
                key = "body_first"
            else:
                key = "body"
            if opening and idx == 0 and not in_box and not para_style:
                out.append(opening_paragraph(b["text"]))
            else:
                out.append(Paragraph(markup(b["text"], nums), _st()[key]))
        elif t == "heading":
            style = _st()["h2" if b["level"] <= 2 else "h3"]
            # keepWithNext alone did not hold: a heading still landed as the
            # last line on a page. Reserve room for the heading plus three
            # body lines so a section never opens at the foot of a page.
            need = (style.spaceBefore + style.leading * 1.35
                    + style.spaceAfter + TYPE["body"][2] * 3)
            out.append(CondPageBreak(need))
            out.append(Paragraph(markup(b["text"], nums), style))
        elif t == "quote":
            out.append(Paragraph(markup(b["text"], nums), _st()["quote"]))
        elif t == "list":
            for i, it in enumerate(b["items"]):
                bullet = f"{i + 1}." if b["ordered"] else "\u2013"
                out.append(Paragraph(markup(it, nums), _st()["bullet"],
                                     bulletText=bullet))
        elif t == "table":
            out += table_flowable(b, nums, width)
        elif t == "box":
            out += box_flowables(b, nums, width)
        elif t == "figure":
            out.append(Spacer(1, 6))
            out.append(FigureFlow(b["id"]))
            out.append(Paragraph("<b>Figure.</b> " + markup(b["caption"], nums),
                                 _st()["caption"]))
            out.append(Spacer(1, 8))
        elif t == "lines":
            out.append(Spacer(1, 4))
            out.append(WritingLines(b["n"]))
        elif t == "break":
            out.append(Diamond())
        prev = t
    return out


def opening_paragraph(runs):
    """Four-word semibold lead-in, flush left; the rest of the paragraph justified."""
    plain = runs_to_plain(runs)
    words = plain.split()
    lead = " ".join(words[:4])
    rest = plain[len(lead):]
    head = f'<font name="{BODY_B}" size="9.7">{escape(lead.upper())}</font>'
    return Paragraph(head + escape(rest), _st()["body_first"])


def section_head(title, kind="fm"):
    return [TrackedText(kind.upper() if kind != "fm" else "FRONT MATTER",
                        size=7.6, tracking=1.8, color=GOLD, space_after=7),
            Paragraph(escape(title), _st()["fm_title"]),
            Rule(width=46, thickness=0.8, before=0, after=12)]


def chapter_opener(n, spec, part):
    out = [TrackedText(f"PART {ROMAN_PARTS[part['n']].upper()} \u00b7 "
                       f"{part['title'].upper()}", size=7.0, tracking=1.4,
                       color=GOLD, space_after=10),
           TrackedText(f"CHAPTER {n}", size=8.0, tracking=2.2, color=AMBER,
                       space_after=6),
           Paragraph(escape(spec["title"]), _st()["chap_title"]),
           Rule(width=46, thickness=0.8, before=2, after=10)]
    if spec.get("deck"):
        out.append(Paragraph(escape(spec["deck"]), _st()["deck"]))
        out.append(Spacer(1, 10))
    return out


# --------------------------------------------------------------------------- document
class BookDoc(BaseDocTemplate):
    def __init__(self, path, **kw):
        super().__init__(str(path), pagesize=(W, H),
                         leftMargin=INNER, rightMargin=OUTER,
                         topMargin=TOP, bottomMargin=BOTTOM,
                         title=kw.pop("title", ""), author=kw.pop("author", ""),
                         subject=kw.pop("subject", ""), **kw)
        self.toc_labels = {}
        self.running = ""
        self.section = "front"
        self.suppress = True
        self._blank_page = False
        self.part_data = None
        self.front_page_offset = 0
        self._book_title = ""
        self._chapter_titles = {}
        body = Frame(INNER, BOTTOM, FW, FH, id="body",
                     leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        part = Frame(INNER, BOTTOM, FW, FH, id="part",
                     leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([
            PageTemplate(id="body", frames=[body], onPage=self._on_body),
            PageTemplate(id="part", frames=[part], onPage=self._on_part),
        ])

    def _mirror(self):
        x = INNER if self.page % 2 == 1 else OUTER
        for fr in self.pageTemplate.frames:
            fr._x1 = x
            fr._width = FW
            fr._y1 = BOTTOM
            fr._height = FH

    def _folio_label(self):
        if self.section == "front":
            return roman(self.page)
        return str(self.page - self.front_page_offset)

    def _on_body(self, c, doc):
        self._mirror()
        c.saveState()
        c.setFillColor(HexColor(IVORY))
        c.rect(0, 0, W, H, stroke=0, fill=1)
        blank = self._blank_page
        self._blank_page = False
        suppress = self.suppress
        self.suppress = False
        if not blank and not suppress and self.page > 2:
            recto = self.page % 2 == 1
            c.setFont(BODY_I, 8.2)
            c.setFillColor(HexColor(INK_SOFT))
            if recto:
                c.drawRightString(W - OUTER, H - 44, self.running)
                x0, x1 = INNER, W - OUTER
            else:
                c.drawString(OUTER, H - 44, self._book_title)
                x0, x1 = OUTER, W - INNER
            c.setStrokeColor(HexColor(RULE))
            c.setLineWidth(0.4)
            c.line(x0, H - 50, x1, H - 50)
        if not blank and self.page > 2:
            c.setFont(SANS, 8.6)
            c.setFillColor(HexColor(FOREST if self.section == "body" else INK_SOFT))
            lab = self._folio_label()
            if self.section == "front":
                c.drawCentredString(W / 2.0, 38, lab)
            elif self.page % 2 == 1:
                c.drawRightString(W - OUTER, 38, lab)
            else:
                c.drawString(OUTER, 38, lab)
        c.restoreState()

    def _on_part(self, c, doc):
        self._mirror()
        self.suppress = False
        c.saveState()
        c.setFillColor(HexColor(FOREST))
        c.rect(0, 0, W, H, stroke=0, fill=1)
        p = self.part_data or {}
        x = INNER if self.page % 2 == 1 else OUTER
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.8)
        c.line(x, H - 92, x + 46, H - 92)
        c.setFillColor(HexColor(GOLD))
        c.saveState()
        t = c.beginText(x, H - 118)
        t.setFont(SANS_B, 8.4)
        t.setCharSpace(2.0)
        t.textOut(f"PART {ROMAN_PARTS.get(p.get('n', 1), 'One').upper()}")
        c.drawText(t)
        c.restoreState()
        title = Paragraph(escape(p.get("title", "")), _st()["part_title"])
        tw, th = title.wrap(FW, FH)
        title.drawOn(c, x, H - 150 - th)
        y = H - 158 - th
        strap = Paragraph(escape(p.get("strapline", "")),
                          _ps("strap", BODY_I, 12.0, 16.0,
                              textColor=HexColor(GOLD), alignment=TA_LEFT))
        sw, sh = strap.wrap(FW, FH)
        strap.drawOn(c, x, y - sh)
        y -= sh + 16
        c.setStrokeColor(HexColor(GOLD))
        c.line(x, y, x + 46, y)
        y -= 22
        blurb = Paragraph(escape(p.get("blurb", "")),
                          _ps("blurb", BODY, 10.4, 15.0,
                              textColor=HexColor(IVORY), alignment=TA_LEFT))
        bw, bh = blurb.wrap(FW, FH)
        blurb.drawOn(c, x, y - bh)
        y -= bh + 28
        for cn in p.get("chapters", []):
            spec = doc._chapter_titles.get(cn, (str(cn), ""))
            c.setFillColor(HexColor(GOLD))
            c.setFont(SANS, 9.0)
            c.drawString(x, y, f"{cn:02d}")
            c.setFillColor(HexColor(IVORY))
            c.setFont(BODY, 10.0)
            c.drawString(x + 22, y, spec[1])
            y -= 16
        c.setStrokeColor(HexColor(GOLD))
        c.setLineWidth(0.8)
        c.line(x, BOTTOM + 6, x + 46, BOTTOM + 6)
        c.restoreState()

    def afterFlowable(self, f):
        if isinstance(f, Anchor):
            self.toc_labels[f.key] = self._folio_label()
            if f.outline:
                self.canv.addOutlineEntry(f.text, f.key, level=f.level, closed=False)


def make_pdf(path: Path, story_fn, book: dict, passes: int = 4):
    """Multi-pass build; story_fn(toc_labels) returns a fresh flowable list."""
    register_fonts()
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    seen: dict = {}
    for _ in range(passes):
        doc = BookDoc(path, title=book["title"], author=book["author"],
                      subject=book["subtitle"],
                      creator="The Patterns We Carry — production toolchain",
                      keywords=("inherited behaviour, family patterns, attachment, "
                                "emotion, avoidance, repair, behaviour change, "
                                "psychology, production build"),
                      lang="en-GB")
        doc._book_title = book["title"]
        doc._chapter_titles = {c["n"]: (c["slug"], c["title"]) for c in book["chapters"]}
        doc.build(story_fn(seen))
        if doc.toc_labels == seen:
            break
        seen = dict(doc.toc_labels)
    return seen


def toc_flowables(entries, labels):
    out = [TrackedText("CONTENTS", size=8.6, tracking=2.0, color=GOLD, space_after=14)]
    for key, text, level in entries:
        out.append(TocLine(key, text, labels.get(key, ""), level))
    return out
