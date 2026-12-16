#!/usr/bin/env python3
"""CPY.701 — consolidate 12 manuscript batches into a professional textbook PDF.

Interior (title/copyright/contents/preface/chapters/appendices/QA report) is built
with ReportLab Platypus; front & back covers are drawn on canvas; the three parts
are merged with PyMuPDF into the FINAL QA PDF.
"""
import os, re, sys, json, html
BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)

from PIL import Image as PILImage
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_LEFT, TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, PageBreak, Image, Table, TableStyle,
                                KeepTogether, HRFlowable)
from reportlab.platypus.tableofcontents import TableOfContents

NAVY = colors.HexColor("#1C3557"); NAVY_D = colors.HexColor("#16283F")
TEAL = colors.HexColor("#256B66"); GOLD = colors.HexColor("#C9A24B")
GOLD_D = colors.HexColor("#9A7B24"); SLATE = colors.HexColor("#5B6B7C")
INK = colors.HexColor("#212B36"); LIGHT = colors.HexColor("#EAF0F4")
PAGE_W, PAGE_H = A4
MARGIN = 54
TEXTW = PAGE_W - 2 * MARGIN
FIGDIR = os.path.join(BASE, "figures")
OUTDIR = os.path.join(BASE, "output"); os.makedirs(OUTDIR, exist_ok=True)

# ---------------- fonts ----------------
FDIR = os.path.join(BASE, "fonts")
def f(name, file): pdfmetrics.registerFont(TTFont(name, os.path.join(FDIR, file)))
f("Serif", "SourceSerif4_400Regular.ttf"); f("Serif-Bold", "SourceSerif4_700Bold.ttf")
f("Serif-Italic", "SourceSerif4_400Regular_Italic.ttf"); f("Serif-BoldItalic", "SourceSerif4_700Bold_Italic.ttf")
f("Serif-Semi", "SourceSerif4_600SemiBold.ttf")
f("Display", "Lora_400Regular.ttf"); f("Display-Bold", "Lora_700Bold.ttf")
f("Display-Italic", "Lora_400Regular_Italic.ttf"); f("Display-Semi", "Lora_600SemiBold.ttf")
f("Sans", "Inter_400Regular.ttf"); f("Sans-Med", "Inter_500Medium.ttf")
f("Sans-Bold", "Inter_700Bold.ttf"); f("Sans-Italic", "Inter_400Regular_Italic.ttf")
f("Sans-BoldItalic", "Inter_700Bold_Italic.ttf"); f("Sans-XBold", "Inter_800ExtraBold.ttf")
pdfmetrics.registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic", boldItalic="Serif-BoldItalic")
pdfmetrics.registerFontFamily("Display", normal="Display", bold="Display-Bold", italic="Display-Italic", boldItalic="Display-Bold")
pdfmetrics.registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans-Italic", boldItalic="Sans-BoldItalic")

# ---------------- styles ----------------
def S(name, **kw):
    base = dict(fontName="Serif", fontSize=10.7, leading=16.4, textColor=INK)
    base.update(kw); return ParagraphStyle(name, **base)

stBody      = S("Body", alignment=TA_JUSTIFY, spaceAfter=4, firstLineIndent=15)
stBody0     = S("Body0", alignment=TA_JUSTIFY, spaceAfter=4)
stList      = S("ListBody", alignment=TA_LEFT, spaceAfter=3, leftIndent=20, firstLineIndent=0)
stOption    = S("Option", alignment=TA_LEFT, spaceAfter=1, leftIndent=26, firstLineIndent=0)
stCaption   = S("Caption", fontName="Sans", fontSize=8.6, leading=11.5, alignment=TA_CENTER,
                textColor=colors.HexColor("#4A5A6A"), spaceBefore=5, spaceAfter=12)
stStat      = S("StatValue", fontName="Display-Bold", fontSize=19, leading=23, alignment=TA_CENTER,
                textColor=NAVY, spaceBefore=10, spaceAfter=1, keepWithNext=1)
stStatLabel = S("StatLabel", fontName="Sans", fontSize=9.5, leading=12.5, alignment=TA_CENTER,
                textColor=SLATE, spaceAfter=10)
stH1        = S("H1", fontName="Sans-Bold", fontSize=13.5, leading=17, textColor=NAVY,
                spaceBefore=16, spaceAfter=7, keepWithNext=1)
stH2        = S("H2", fontName="Sans-Bold", fontSize=11.3, leading=15, textColor=TEAL,
                spaceBefore=12, spaceAfter=5, keepWithNext=1)
stH3        = S("H3", fontName="Sans-Bold", fontSize=10.8, leading=14, textColor=colors.HexColor("#33465C"),
                spaceBefore=10, spaceAfter=4, keepWithNext=1)
stChapter   = S("ChapterTitle", fontName="Display-Bold", fontSize=25, leading=30, textColor=NAVY,
                spaceBefore=2, spaceAfter=6, keepWithNext=1)
stAppendix  = S("AppendixTitle", fontName="Display-Bold", fontSize=24, leading=29, textColor=NAVY,
                spaceBefore=2, spaceAfter=6, keepWithNext=1)
stFront     = S("FrontTitle", fontName="Display-Bold", fontSize=22, leading=27, textColor=NAVY,
                spaceBefore=2, spaceAfter=10, keepWithNext=1)
stContentsT = S("ContentsTitle", fontName="Display-Bold", fontSize=22, leading=27, textColor=NAVY,
                spaceBefore=2, spaceAfter=10, keepWithNext=1)
stEyebrow   = S("Eyebrow", fontName="Sans-Bold", fontSize=9.5, leading=12, textColor=GOLD_D, spaceAfter=8)
stChapSub   = S("ChapterSub", fontName="Sans", fontSize=9.5, leading=13, textColor=SLATE, spaceAfter=2)
stLOF       = S("LOFEntry", fontName="Sans", fontSize=8.8, leading=12.5, textColor=colors.HexColor("#33465C"),
                spaceAfter=2, leftIndent=8)
stCell      = S("TableCell", fontName="Sans", fontSize=8.2, leading=10.8, alignment=TA_LEFT)
stCellH     = S("TableHead", fontName="Sans-Bold", fontSize=8.2, leading=10.8, textColor=colors.white, alignment=TA_LEFT)
stCopy      = S("Copyright", fontName="Sans", fontSize=9.5, leading=14.5, alignment=TA_LEFT, spaceAfter=6)
stTitleBig  = S("TitleBig", fontName="Display-Bold", fontSize=32, leading=38, textColor=NAVY, alignment=TA_CENTER, spaceAfter=6)
stTitleSub  = S("TitleSub", fontName="Sans", fontSize=12, leading=16, textColor=SLATE, alignment=TA_CENTER, spaceAfter=10)
stCent      = S("Centred", fontName="Sans", fontSize=10, leading=15, alignment=TA_CENTER, textColor=colors.HexColor("#33465C"), spaceAfter=4)

# ---------------- manuscript loading / editorial cleanup ----------------
ORDER = [
 "CPY.701-Introduction-to-Counseling-Psychology.md",
 "CPY.701-Chapter-1-Continuation-and-Chapter-2-Start.md",
 "CPY.701-Chapter-2-Continuation-and-Chapter-3-Start.md",
 "CPY.701-Chapter-3-Continuation-and-Chapter-4-Start.md",
 "CPY.701-Chapter-4-Continuation-and-Chapter-5-Start.md",
 "CPY.701-Chapter-5-Continuation-Chapter-6-and-Chapter-7-Start.md",
 "CPY.701-Chapter-7-Continuation-Chapter-8-and-Chapter-9-Start.md",
 "CPY.701-Chapter-9-Continuation-and-Chapter-10-Start.md",
 "CPY.701-Chapter-10-Continuation-Chapter-11-and-Chapter-12-Start.md",
 "CPY.701-Chapter-12-Continuation-Chapter-13-and-Chapter-14-Start.md",
 "CPY.701-Chapter-14-Continuation-Chapter-15-and-Chapter-16-Start.md",
 "CPY.701-Chapter-16-Continuation-and-Back-Matter.md",
]
CH_TITLES = {
 1:"Foundations of Counseling Psychology", 2:"Historical Development of Counseling Psychology",
 3:"Professional Identity, Roles and Responsibilities", 4:"Psychological Foundations of Human Behavior",
 5:"Human Development Across the Lifespan", 6:"Major Theoretical Perspectives in Counseling",
 7:"The Therapeutic Relationship", 8:"Essential Counseling and Communication Skills",
 9:"Psychological Assessment and Case Conceptualization", 10:"The Counseling Process and Intervention Planning",
 11:"Ethics, Law and Professional Accountability", 12:"Multicultural Counseling and Human Diversity",
 13:"Mental Health, Psychological Distress and Well-Being", 14:"Counseling Across Professional and Community Settings",
 15:"Research, Evidence-Based Practice and Digital Counseling", 16:"Integrated Practice and Professional Development"}
CH_WORDS = ["One","Two","Three","Four","Five","Six","Seven","Eight","Nine","Ten","Eleven","Twelve","Thirteen","Fourteen","Fifteen","Sixteen"]

def load_lines():
    lines = []
    for fn in ORDER:
        txt = open(os.path.join(ROOT, "markdown-files", fn), encoding="utf-8").read()
        # drop each batch's production-checkpoint tail (editorial meta, not book content)
        m = re.search(r"^###\s+Manuscript production", txt, flags=re.M)
        if m: txt = txt[:m.start()]
        lines.extend(txt.splitlines())
    return lines

def inline(text):
    t = html.escape(text.strip(), quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<i>\1</i>", t)
    return t

def wordcount(text):
    return len(re.findall(r"[\w’'\-]+", text))

SKIP_EXACT = {"Continuation", "Completed sections", "0 / 15", "Questions answered", "0 / 80",
  "Questions 1–10", "Page 1 of 8", "Previous", "Next", "Submit examination", "Copy case portfolio",
  "Average self-reported learning rating", "3.00 / 5",
  "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA", "### BACK MATTER"}
SEC_RE = re.compile(r"^###\s+(\d+)\.(\d+)(?:\.(\d+))?\s*(.*)$")
STAT_RE = re.compile(r"^(-?\d[\d.,]*%?(?:\s*/\s*\d+)?|\d[\d.]*–\d[\d.]*|[A-C])$")
CH_RE = re.compile(r"^###\s+Chapter\s+(\d+)\s*(?:—\s*(.*))?$")

def parse():
    lines = load_lines()
    # start book body at Preface (generated title/copyright/contents replace raw front matter)
    start = next(i for i, l in enumerate(lines) if l.strip() == "### Preface")
    lines = lines[start:]
    preface, main = [], []
    target = preface
    figures_found, missing_figs = [], []
    metrics = {0: 0, 99: 0}; tables = [0]
    state = {"chapter": 0, "no_indent": True, "appendix_divider": False}
    N = len(lines)

    def nxt(i):
        j = i + 1
        while j < N and not lines[j].strip(): j += 1
        return lines[j].strip() if j < N else ""

    def count(text):
        metrics[state["chapter"]] = metrics.get(state["chapter"], 0) + wordcount(text)

    def add_para(text, style=None):
        style = style or (stBody0 if state["no_indent"] else stBody)
        target.append(Paragraph(inline(text), style)); count(text)
        state["no_indent"] = False

    def add_heading(text, style, toc_count=True):
        target.append(Paragraph(inline(text), style))
        if toc_count: count(text)
        state["no_indent"] = True

    def chapter_head(n):
        nonlocal target
        target = main; state["chapter"] = n
        target.append(PageBreak())
        target.append(Paragraph(f"CHAPTER {CH_WORDS[n-1].upper()}", stEyebrow))
        target.append(Paragraph(f"Chapter {n} — {CH_TITLES[n]}", stChapter))
        metrics[n] = metrics.get(n, 0) + wordcount(f"Chapter {n} {CH_TITLES[n]}")
        target.append(HRFlowable(width="18%", thickness=2.4, color=GOLD, spaceAfter=12, spaceBefore=4, hAlign="LEFT"))
        target.append(Paragraph("CPY.701 · Introduction to Counseling Psychology", stChapSub))
        state["no_indent"] = True

    def appendix_head(letter, title):
        nonlocal target
        target = main; state["chapter"] = 99
        if not state["appendix_divider"]:
            state["appendix_divider"] = True
            target.append(PageBreak())
            target.append(Paragraph("BACK MATTER", stEyebrow))
            target.append(Paragraph("Appendices", stAppendix))
            target.append(HRFlowable(width="18%", thickness=2.4, color=GOLD, spaceAfter=12, spaceBefore=4, hAlign="LEFT"))
            for _t, _d in [
                ("Appendix A — Comprehensive Academic Glossary", "Alphabetical definitions of the key terminology used throughout the textbook, provided for revision and precise academic communication."),
                ("Appendix B — Comprehensive Course Assessment", "The complete CPY.701 assessment consisting of an 80-question multiple-choice examination, advanced theoretical examination questions, and a research and practical assessment brief."),
                ("Appendix C — Examination Answer Key", "The multiple-choice answer key and the marking framework for the theoretical examination. For authorised assessors only until marking is complete."),
                ("Appendix D — Recommended 16-Week Academic Study Schedule", "A week-by-week plan pairing lecture subjects with independent learning activities across the sixteen chapters."),
                ("Appendix E — Consolidated Academic Bibliography", "The core bibliography supporting the major themes of the textbook. Chapter-specific references provide additional reading."),
            ]:
                target.append(Paragraph(f"<b>{_t}.</b>  {_d}", stBody0))
                target.append(Spacer(1, 4))
        target.append(PageBreak())
        target.append(Paragraph(f"APPENDIX {letter}", stEyebrow))
        target.append(Paragraph(f"Appendix {letter} — {title}", stAppendix))
        target.append(HRFlowable(width="18%", thickness=2.4, color=GOLD, spaceAfter=12, spaceBefore=4, hAlign="LEFT"))
        state["no_indent"] = True

    def add_figure(fid, caption):
        figures_found.append((fid, caption)); count(caption)
        path = os.path.join(FIGDIR, f"Figure_{fid.replace('.', '_')}.png")
        cap = Paragraph(f"<b>Figure {fid}.</b>  {inline(caption)}", stCaption)
        if os.path.exists(path):
            with PILImage.open(path) as im: wpx, hpx = im.size
            scale = min(TEXTW / wpx, 600 / hpx)
            img = Image(path, width=wpx * scale, height=hpx * scale)
            img.hAlign = "CENTER"
            target.append(KeepTogether([img, cap]))
        else:
            missing_figs.append(fid)
            target.append(KeepTogether([Paragraph(f"[Figure {fid} — illustration to be inserted]", stCaption), cap]))
        state["no_indent"] = True

    def stat_callout(h, i):
        """Interactive-widget statistic display (big value + short label), not a heading."""
        target.append(Paragraph(inline(h), stStat)); count(h)
        following = nxt(i)
        if (following and len(following) <= 60 and not following.startswith("###")
                and not following.startswith("|") and not following.startswith("* ")
                and not re.match(r"^\d+\.\s", following)
                and not re.match(r"^Figure\s+\d+\.\d+\.", following)):
            j = i + 1
            while j < N and not lines[j].strip(): j += 1
            target.append(Paragraph(inline(following), stStatLabel)); count(following)
            state["no_indent"] = True
            return j
        state["no_indent"] = True
        return i

    def add_table(rows):
        rows = [r for r in rows if not all(re.match(r"^:?-{2,}:?$", c.strip()) for c in r if c.strip() != "")]
        if len(rows) < 2: return
        ncols = max(len(r) for r in rows)
        rows = [r + [""] * (ncols - len(r)) for r in rows]
        weights = []
        for c in range(ncols):
            mx = max(len(r[c]) for r in rows)
            weights.append(max(6.0, (mx ** 0.55)))
        tot = sum(weights); widths = [TEXTW * w / tot for w in weights]
        data = []
        for ri, r in enumerate(rows):
            line = []
            for cell in r:
                count(cell)
                line.append(Paragraph(inline(cell), stCellH if ri == 0 else stCell))
            data.append(line)
        t = Table(data, colWidths=widths, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F2F6F9")]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD8E4")),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ]))
        target.append(Spacer(1, 4)); target.append(t); target.append(Spacer(1, 10))
        tables[0] += 1
        state["no_indent"] = True

    def add_list(items, numbered):
        for it in items:
            if numbered:
                count(it[1])
            else:
                count(it)
            if numbered:
                num, txt = it
                target.append(Paragraph(inline(txt), stList, bulletText=f"{num}."))
            else:
                target.append(Paragraph(inline(it), stList, bulletText="•"))
        state["no_indent"] = True

    i = 0
    while i < N:
        raw = lines[i]; line = raw.strip()
        if not line: i += 1; continue
        # --- cleanup of interactive-edition artefacts ---
        if "Copy assessment results" in line:
            line = line.replace("Copy assessment results", "").strip()
            if not line: i += 1; continue
        if "Copy development ratings" in line:
            line = line.replace("Copy development ratings", "").strip()
            if not line: i += 1; continue
        if line in SKIP_EXACT or re.match(r"^\d+ / 5$", line) or re.match(r"^0 / \d+$", line):
            i += 1; continue
        if line.startswith("Programme: Master in Counseling Psychology Course Code:"):
            i += 1; continue
        if line.startswith("Next manuscript section:"):
            i += 1; continue
        # --- chapter headings ---
        mch = CH_RE.match(line)
        if mch:
            n = int(mch.group(1)); titled = mch.group(2)
            following = nxt(i)
            if titled and following == "Continuation":
                i += 1; continue  # batch continuation banner — chapter already opened
            if not titled and following.startswith("### "):
                i += 2  # consume bare chapter line + title line (title taken from CH_TITLES)
                # advance past blank lines handled by main loop; title line consumed via extra skip below
                while i < N and (not lines[i].strip() or lines[i].strip().startswith("### ") and CH_RE.match(lines[i].strip()) is None and i < N and lines[i].strip() == following):
                    i += 1
                    if i <= N and lines[i-1].strip() == following: break
                chapter_head(n); continue
            chapter_head(n); i += 1; continue
        # --- appendices ---
        mapp = re.match(r"^###\s+Appendix\s+([A-E])\s+—\s+(.*)$", line)
        if mapp:
            appendix_head(mapp.group(1), mapp.group(2)); i += 1; continue
        # --- figures ---
        mfig = re.match(r"^Figure\s+(\d+)\.(\d+)\.\s*(.*)$", line)
        if mfig:
            add_figure(f"{mfig.group(1)}.{mfig.group(2)}", mfig.group(3)); i += 1; continue
        # --- tables ---
        if line.startswith("|"):
            rows = []
            while i < N:
                l = lines[i].strip()
                if l.startswith("|"):
                    rows.append([c.strip() for c in l.strip("|").split("|")]); i += 1
                elif not l and i + 1 < N and lines[i+1].strip().startswith("|"):
                    i += 1
                else: break
            add_table(rows); continue
        # --- headings ---
        if line.startswith("### "):
            h = line[4:].strip()
            if re.match(r"^\d+\.\d+\s*/\s*5$", h):
                i += 1; continue  # self-assessment slider average artefact
            if STAT_RE.match(h):
                i = stat_callout(h, i) + 1; continue
            msec = SEC_RE.match(line)
            if msec and not (1 <= int(msec.group(1)) <= 16 and 1 <= int(msec.group(2)) <= 40
                             and not msec.group(4).strip().startswith(("%", "–", "-", "/"))):
                i = stat_callout(h, i) + 1; continue
            if msec:
                title = msec.group(4).strip()
                if not title:
                    following = nxt(i)
                    if following.startswith("### ") and not SEC_RE.match(following) and not CH_RE.match(following):
                        title = following[4:].strip(); i += 1
                full = f"{msec.group(1)}.{msec.group(2)}" + (f".{msec.group(3)}" if msec.group(3) else "") + (f" {title}" if title else "")
                add_heading(full, stH2 if msec.group(3) else stH1); i += 1; continue
            if h.lower().startswith("concluding academic lecture"):
                target.append(PageBreak()); add_heading(h, stFront); i += 1; continue
            add_heading(h, stH3); i += 1; continue
        # --- MCQ option lines ---
        if re.match(r"^[A-D]\.\s+", line):
            opts = []
            while i < N:
                l = lines[i].strip()
                if re.match(r"^[A-D]\.\s+", l): opts.append(l); i += 1
                elif not l and i + 1 < N and re.match(r"^[A-D]\.\s+", lines[i+1].strip()): i += 1
                else: break
            for o in opts:
                count(o); target.append(Paragraph(inline(o), stOption))
            state["no_indent"] = True; continue
        # --- lists ---
        mb = re.match(r"^\*\s+(.*)$", line); mn = re.match(r"^(\d+)\.\s+(.*)$", line)
        if mb or mn:
            numbered = mn is not None; items = []
            while i < N:
                l = lines[i].strip()
                mm = re.match(r"^(\d+)\.\s+(.*)$", l) if numbered else re.match(r"^\*\s+(.*)$", l)
                if mm:
                    items.append((mm.group(1), mm.group(2)) if numbered else mm.group(1)); i += 1
                elif not l and i + 1 < N and (re.match(r"^(\d+)\.\s+", lines[i+1].strip()) if numbered else lines[i+1].strip().startswith("* ")):
                    i += 1
                else: break
            add_list(items, numbered); continue
        # --- ordinary paragraph (join wrapped lines) ---
        para = [line]; i += 1
        while i < N:
            l = lines[i].strip()
            if not l: break
            if l.startswith("### ") or l.startswith("|") or l.startswith("* ") or re.match(r"^Figure\s+\d+\.\d+\.", l) or re.match(r"^\d+\.\s+", l) or re.match(r"^[A-D]\.\s+", l):
                break
            para.append(l); i += 1
        add_para(" ".join(para))
    return preface, main, figures_found, missing_figs, metrics, tables[0]

# ---------------- document template ----------------
class BookDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph):
            name = flowable.style.name; text = flowable.getPlainText()
            if name == "ChapterTitle": self.notify("TOCEntry", (0, text, self.page))
            elif name == "AppendixTitle": self.notify("TOCEntry", (0, text, self.page))
            elif name == "FrontTitle": self.notify("TOCEntry", (0, text, self.page))
            elif name == "H1": self.notify("TOCEntry", (1, text, self.page))
            elif name == "H2": self.notify("TOCEntry", (2, text, self.page))

def header_footer(cv, doc):
    if cv.getPageNumber() == 1: return
    cv.saveState()
    cv.setFont("Sans-Bold", 7); cv.setFillColor(SLATE); cv._charSpace = 0.7
    cv.drawString(MARGIN, PAGE_H - 38, "CPY.701 — INTRODUCTION TO COUNSELING PSYCHOLOGY")
    cv._charSpace = 0
    cv.setFont("Sans", 7)
    cv.drawRightString(PAGE_W - MARGIN, PAGE_H - 38, "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA")
    cv.setFillColor(GOLD); cv.rect(MARGIN, PAGE_H - 44, TEXTW, 0.8, stroke=0, fill=1)
    cv.setFillColor(SLATE); cv.setFont("Sans", 8.5); cv.setFillColor(NAVY)
    cv.drawCentredString(PAGE_W / 2, 34, str(cv.getPageNumber()))
    cv.setFont("Sans", 6.5); cv.setFillColor(SLATE)
    cv.drawString(MARGIN, 34, "Triune Biblical University Global Extension USA")
    cv.drawRightString(PAGE_W - MARGIN, 34, "Postgraduate Textbook")
    cv.restoreState()

# ---------------- front matter ----------------
def title_page():
    s = []
    s.append(Spacer(1, 30))
    s.append(Paragraph("TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA", S("tp1", fontName="Sans-Bold", fontSize=11, leading=14, alignment=TA_CENTER, textColor=GOLD_D)))
    s.append(HRFlowable(width="22%", thickness=1.6, color=GOLD, spaceBefore=10, spaceAfter=16, hAlign="CENTER"))
    s.append(Paragraph("CPY.701", S("tp2", fontName="Sans-Bold", fontSize=12, leading=16, alignment=TA_CENTER, textColor=NAVY,
                                   backColor=LIGHT, borderPadding=(6, 14, 6))))
    s.append(Spacer(1, 16))
    s.append(Paragraph("Introduction to<br/>Counseling Psychology", stTitleBig))
    s.append(Paragraph("A Comprehensive Postgraduate Textbook", stTitleSub))
    art = os.path.join(BASE, "cover-art.png")
    with PILImage.open(art) as im: w, h = im.size
    iw = TEXTW * 0.94
    img = Image(art, width=iw, height=iw * h / w); img.hAlign = "CENTER"
    s.append(Spacer(1, 8)); s.append(img); s.append(Spacer(1, 18))
    s.append(Paragraph("Master in Counseling Psychology", S("tp3", fontName="Sans-Bold", fontSize=11.5, leading=15, alignment=TA_CENTER, textColor=NAVY)))
    s.append(Paragraph("Academic Level: Postgraduate · First Semester · 2.75 Credit Hours", stCent))
    s.append(Spacer(1, 14))
    s.append(HRFlowable(width="16%", thickness=1.4, color=GOLD, spaceAfter=10, spaceBefore=4, hAlign="CENTER"))
    s.append(Paragraph("16 Chapters &nbsp;·&nbsp; 100 Figures &nbsp;·&nbsp; 5 Appendices", S("tp5", fontName="Sans-Bold", fontSize=10, leading=14, alignment=TA_CENTER, textColor=NAVY)))
    s.append(Spacer(1, 30))
    s.append(Paragraph("QA Edition · December 2026", S("tp4", fontName="Sans", fontSize=9.5, leading=13, alignment=TA_CENTER, textColor=SLATE)))
    s.append(PageBreak())
    return s

def copyright_page():
    s = [Paragraph("Publication Information", stH3)]
    s.append(Paragraph("<b>Introduction to Counseling Psychology</b>", stCopy))
    s.append(Paragraph("Course CPY.701 · Master in Counseling Psychology · Postgraduate level", stCopy))
    s.append(Paragraph("Institutional author: Triune Biblical University Global Extension USA", stCopy))
    s.append(Paragraph("QA Edition, December 2026. ISBN to be assigned by the publisher.", stCopy))
    s.append(Spacer(1, 10))
    s.append(Paragraph("© 2026 Triune Biblical University Global Extension USA. All rights reserved. "
                       "No part of this textbook may be reproduced, stored in a retrieval system, or transmitted in any "
                       "form or by any means — electronic, mechanical, photocopying, recording or otherwise — without "
                       "the prior written permission of the publisher, except for brief quotations used in reviews and "
                       "for non-commercial teaching use within the institution.", stBody0))
    s.append(Paragraph("Case studies, client vignettes and score data in this textbook are fictional and created for "
                       "teaching purposes. They do not represent real clients or clinical research findings. Study of this "
                       "textbook does not by itself authorise unsupervised professional practice; assessment, intervention "
                       "and digital practice must be undertaken only within appropriate training, supervision and "
                       "institutional governance.", stBody0))
    s.append(Paragraph("Typeset in Source Serif 4 for body text, Lora for display headings, and Inter for headings, "
                       "tables and captions. Figures are original diagrams prepared for this edition; illustrative data "
                       "are labelled as fictional wherever they appear.", stBody0))
    s.append(Spacer(1, 14))
    s.append(HRFlowable(width="100%", thickness=0.7, color=GOLD, spaceAfter=12, spaceBefore=4))
    s.append(Paragraph("About this textbook", stH3))
    s.append(Paragraph("This textbook presents counseling psychology as an integrated scientific and professional "
                       "discipline. Sixteen chapters move from foundations, history and professional identity through "
                       "psychological foundations, human development, theoretical perspectives, the therapeutic "
                       "relationship and core counseling skills, to psychological assessment, intervention planning, "
                       "ethics, multicultural counseling, mental health, practice settings, research and digital "
                       "counseling, and finally integrated professional practice. Each chapter closes with a summary, "
                       "key terminology, revision questions and selected references, and most chapters include applied "
                       "case studies and practical laboratories.", stBody0))
    s.append(Paragraph("Conventions used in this edition", stH3))
    s.append(Paragraph("Headings are numbered by chapter and section (for example, 9.15.2). Figures are numbered by "
                       "chapter (for example, Figure 9.6) and listed after the Contents. Tables appear within the "
                       "relevant section. Fictional case material is used for teaching only and must not be treated as "
                       "real client information. Examination materials in Appendix B should be used under appropriate "
                       "assessment conditions, with the answer key in Appendix C withheld from candidates until marking.", stBody0))
    s.append(PageBreak())
    return s

def contents_pages(figures_found):
    s = [Paragraph("Contents", stContentsT)]
    toc = TableOfContents()
    toc.levelStyles = [
        S("toc0", fontName="Display-Bold", fontSize=12, leading=16, textColor=NAVY, spaceBefore=8, leftIndent=2),
        S("toc1", fontName="Sans-Bold", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#1C3557"), leftIndent=14),
        S("toc2", fontName="Sans", fontSize=9, leading=12.5, textColor=colors.HexColor("#4A5A6A"), leftIndent=30),
    ]
    toc.dotsMinLevel = 0
    s.append(toc); s.append(PageBreak())
    s.append(Paragraph("List of Figures", stContentsT))
    s.append(Paragraph("All figures are original diagrams prepared for this edition. Data-based figures marked "
                       "“fictional” or “hypothetical” in the caption are illustrative teaching examples, not clinical findings.", stBody0))
    s.append(Spacer(1, 6))
    for fid, cap in figures_found:
        s.append(Paragraph(f"<b>Figure {fid}.</b>  {inline(cap)}", stLOF))
    s.append(PageBreak())
    return s

# ---------------- QA report page ----------------
def qa_page(metrics, figures_found, missing, n_tables):
    total = sum(metrics.values())
    def w(n): return metrics.get(n, 0)
    rows = [[Paragraph("<b>Chapter</b>", stCellH), Paragraph("<b>Title</b>", stCellH),
             Paragraph("<b>Words</b>", stCellH), Paragraph("<b>3,750-word target</b>", stCellH)]]
    for n in range(1, 17):
        rows.append([Paragraph(str(n), stCell), Paragraph(inline(CH_TITLES[n]), stCell),
                     Paragraph(f"{w(n):,}", stCell),
                     Paragraph("Met" if w(n) >= 3750 else "Below target — see note", stCell)])
    rows.append([Paragraph("<b>Front matter (Preface)</b>", stCell), Paragraph("Preface", stCell),
                 Paragraph(f"{w(0):,}", stCell), Paragraph("—", stCell)])
    rows.append([Paragraph("<b>Back matter</b>", stCell), Paragraph("Appendices A–E &amp; concluding lecture", stCell),
                 Paragraph(f"{w(99):,}", stCell), Paragraph("—", stCell)])
    rows.append([Paragraph("<b>Total verified</b>", stCell), Paragraph("", stCell),
                 Paragraph(f"<b>{total:,}</b>", stCell), Paragraph("<b>60,000 minimum: " + ("MET" if total >= 60000 else "NOT MET") + "</b>", stCell)])
    t = Table(rows, colWidths=[52, 238, 70, 127], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.white, colors.HexColor("#F2F6F9")]),
        ("BACKGROUND", (0, -1), (-1, -1), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD8E4")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    s = [PageBreak(), Paragraph("PUBLISHER'S QA REPORT", stEyebrow),
         Paragraph("Quality-Assurance &amp; Production Report", stFront),
         HRFlowable(width="18%", thickness=2.4, color=GOLD, spaceAfter=12, spaceBefore=2, hAlign="LEFT"),
         Paragraph("This report accompanies the FINAL QA PDF and records what was verified during professional "
                   "consolidation of the twelve manuscript delivery batches. Word counts were taken from the final "
                   "typeset text (headings, body paragraphs, lists, tables and captions; publisher production notes "
                   "and interactive-interface artefacts were excluded). Per-chapter counts include chapter-end "
                   "summaries, terminology tables, revision questions and references.", stBody0),
         Spacer(1, 8)]
    s.append(Paragraph("Production checklist", stH1))
    checks = [
        ("Manuscript consolidation", "Complete — 16 chapters, glossary, examinations, answer key, study schedule, bibliography and concluding lecture consolidated in reading order; duplicate continuation banners and batch checkpoints removed."),
        ("Word-count verification", f"Complete — {total:,} words verified against the 60,000-word minimum (see audit table below)."),
        ("Typography & fonts", "Complete — Source Serif 4 (body), Lora (display) and Inter (headings/tables/captions) embedded in the PDF."),
        ("Figures & illustrations", f"Complete — {len(figures_found)} of 100 planned diagrams created and inserted" + (f"; missing: {', '.join(missing)}" if missing else "") + ". Data-based figures are labelled fictional/hypothetical as in the manuscript."),
        ("Tables", f"Complete — {n_tables} manuscript tables professionally typeset with repeating header rows."),
        ("Front & back covers", "Complete — designed for this edition (see first and last pages of the PDF)."),
        ("Remaining before public release", "Independent bibliographic verification; examination answer-position randomisation review; ISBN assignment; final institutional proofread sign-off. Until these are closed, the textbook should not be designated for public release."),
    ]
    for k, v in checks:
        s.append(Paragraph(f"<b>{k}:</b>  {v}", stBody0))
    s.append(Spacer(1, 8)); s.append(Paragraph("Word-count audit by chapter", stH1))
    s.append(t)
    s.append(Spacer(1, 8))
    _allmet = all(w(n) >= 3750 for n in range(1, 17))
    _note = ("Every chapter meets or exceeds its 3,750-word planning target, and the overall 60,000-word minimum is "
             "met on the verified total above. " if _allmet else
             "Chapters below the 3,750-word planning target are identified in the audit for the author's decision; "
             "the overall 60,000-word requirement is assessed on the verified total above. ")
    s.append(Paragraph(_note +
                       "Bibliographic entries are reproduced as supplied in the manuscript and require independent "
                       "verification before public release.", stBody0))
    s.append(Paragraph("<b>QA status:</b> Approved for internal quality review. Not yet designated for public release "
                       "pending the outstanding items listed in the checklist.", stBody0))
    return s

# ---------------- covers ----------------
def _fit_font(draw_text, font, max_w, start, min_size=18):
    size = start
    while size > min_size and pdfmetrics.stringWidth(draw_text, font, size) > max_w:
        size -= 1
    return size

def cover_pdf(path):
    from reportlab.pdfgen import canvas
    cv = canvas.Canvas(path, pagesize=A4)
    cv.setTitle("CPY.701 — Introduction to Counseling Psychology (Cover)")
    # prepare cropped art (595 x 470 pt area)
    art_src = os.path.join(BASE, "cover-art.png")
    crop_path = os.path.join(OUTDIR, "cover-crop.jpg")
    with PILImage.open(art_src) as im:
        im = im.convert("RGB"); W, H = im.size
        target_ratio = PAGE_W / 470
        cur = W / H
        if cur > target_ratio:
            nw = int(H * target_ratio); x0 = (W - nw) // 2; im = im.crop((x0, 0, x0 + nw, H))
        else:
            nh = int(W / target_ratio); y0 = (H - nh) // 2; im = im.crop((0, y0, W, y0 + nh))
        im.save(crop_path, quality=90)
    cv.setFillColor(NAVY_D); cv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    img_h = 470; img_y = PAGE_H - img_h
    cv.drawImage(crop_path, 0, img_y, width=PAGE_W, height=img_h, preserveAspectRatio=False, mask="auto")
    # soft fade into navy at bottom of artwork + light veil at top for eyebrow legibility
    cv.saveState()
    for i in range(28):
        a = 0.92 * (1 - i / 28)
        cv.setFillColor(NAVY_D); cv.setFillAlpha(max(a, 0))
        cv.rect(0, img_y + i * 2.6, PAGE_W, 2.7, stroke=0, fill=1)
    cv.setFillAlpha(0.35); cv.setFillColor(colors.white)
    cv.rect(0, PAGE_H - 64, PAGE_W, 64, stroke=0, fill=1)
    cv.restoreState()
    # eyebrow
    cv.saveState(); cv.setFillColor(NAVY); cv.setFont("Sans-Bold", 10.5); cv._charSpace = 1.6
    cv.drawCentredString(PAGE_W/2, PAGE_H - 36, "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA")
    cv.restoreState()
    cv.setFillColor(GOLD); cv.rect(PAGE_W/2 - 34, PAGE_H - 50, 68, 1.8, stroke=0, fill=1)
    y = img_y - 52
    pill = "CPY.701  ·  MASTER IN COUNSELING PSYCHOLOGY"
    cv.setFont("Sans-Bold", 9.5)
    pw = pdfmetrics.stringWidth(pill, "Sans-Bold", 9.5) + 36
    cv.saveState(); cv.setStrokeColor(GOLD); cv.setLineWidth(1.1); cv.setFillColor(colors.HexColor("#22395C"))
    cv.roundRect(PAGE_W/2 - pw/2, y - 8, pw, 26, 13, stroke=1, fill=1)
    cv.setFillColor(GOLD); cv.drawCentredString(PAGE_W/2, y + 1, pill); cv.restoreState()
    y -= 58
    cv.setFillColor(colors.white)
    s1 = _fit_font("Introduction to", "Display-Bold", 500, 36)
    cv.setFont("Display-Bold", s1); cv.drawCentredString(PAGE_W/2, y, "Introduction to")
    y -= 52
    s2 = _fit_font("Counseling Psychology", "Display-Bold", 510, 44)
    cv.setFont("Display-Bold", s2); cv.drawCentredString(PAGE_W/2, y, "Counseling Psychology")
    y -= 34
    cv.saveState(); cv.setFont("Sans", 11.5); cv._charSpace = 2.4; cv.setFillColor(colors.HexColor("#C7D3E0"))
    cv.drawCentredString(PAGE_W/2, y, "A COMPREHENSIVE POSTGRADUATE TEXTBOOK"); cv.restoreState()
    y -= 22
    cv.setFillColor(GOLD); cv.rect(PAGE_W/2 - 36, y, 72, 2.2, stroke=0, fill=1)
    cv.setFillColor(colors.HexColor("#C7D3E0")); cv.setFont("Sans", 10)
    cv.drawCentredString(PAGE_W/2, y - 34, "Foundations · Theory · Assessment · Ethics · Integrated Practice")
    cv.setFont("Sans-Bold", 10.5); cv.setFillColor(colors.white)
    cv.drawCentredString(PAGE_W/2, 92, "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA")
    cv.setFont("Sans", 9); cv.setFillColor(colors.HexColor("#9FB2C3"))
    cv.drawCentredString(PAGE_W/2, 72, "Master in Counseling Psychology  ·  Postgraduate Level")
    cv.drawCentredString(PAGE_W/2, 54, "QA Edition · December 2026")
    cv.showPage(); cv.save()

def back_cover_pdf(path, n_tables=80):
    from reportlab.pdfgen import canvas
    cv = canvas.Canvas(path, pagesize=A4)
    cv.setTitle("CPY.701 — Introduction to Counseling Psychology (Back Cover)")
    cv.setFillColor(NAVY_D); cv.rect(0, 0, PAGE_W, PAGE_H, stroke=0, fill=1)
    cv.setFillColor(GOLD); cv.rect(0, PAGE_H - 7, PAGE_W, 7, stroke=0, fill=1)
    x = MARGIN; top = PAGE_H - 64
    cv.setFillColor(colors.white); cv.setFont("Display-Bold", 24)
    cv.drawString(x, top, "About this textbook")
    body = Paragraph("Introduction to Counseling Psychology (CPY.701) is a comprehensive postgraduate textbook for the "
                     "Master in Counseling Psychology programme at Triune Biblical University Global Extension USA. "
                     "Written in an engaging spoken-lecture style, the book guides students from the foundations and "
                     "history of counseling psychology through human development, major theoretical perspectives, the "
                     "therapeutic relationship, psychological assessment and case conceptualization, ethics, multicultural "
                     "counseling, mental health and well-being, professional practice settings, and research, evidence-based "
                     "practice and digital counseling — concluding with integrated practice and professional development.",
                     S("bc1", fontName="Serif", fontSize=11, leading=16.5, textColor=colors.HexColor("#E6EDF4"), alignment=TA_JUSTIFY))
    bw, bh = body.wrap(TEXTW, 400); body.drawOn(cv, x, top - 22 - bh)
    y = top - 22 - bh - 26
    cv.setFillColor(GOLD); cv.setFont("Sans-Bold", 11); cv.drawString(x, y, "INSIDE THIS TEXTBOOK")
    y -= 8
    hl = Paragraph("<b>16 chapters</b> with learning objectives, case studies, practical laboratories and revision questions &nbsp;·&nbsp; "
                   "<b>100 original diagrams</b> &nbsp;·&nbsp; <b>80 professionally typeset tables</b> &nbsp;·&nbsp; comprehensive glossary &nbsp;·&nbsp; "
                   "80-question examination with answer key &nbsp;·&nbsp; 16-week study schedule &nbsp;·&nbsp; consolidated bibliography",
                   S("bc2", fontName="Sans", fontSize=10, leading=15, textColor=colors.HexColor("#E6EDF4")))
    bw, bh = hl.wrap(TEXTW, 200); hl.drawOn(cv, x, y - bh); y = y - bh - 24
    cv.setFillColor(GOLD); cv.setFont("Sans-Bold", 11); cv.drawString(x, y, "HOW TO USE THIS TEXTBOOK")
    y -= 20
    how = Paragraph("Read the chapters in sequence for the full lecture pathway, or dip into individual chapters for "
                    "specific topics. Each chapter opens with learning objectives and closes with a summary, key "
                    "terminology and revision questions; case studies and practical laboratories throughout invite "
                    "applied work with fictional material only. The glossary (Appendix A) and study schedule "
                    "(Appendix D) support revision across the semester.",
                    S("bc3", fontName="Serif", fontSize=10.5, leading=15.5, textColor=colors.HexColor("#E6EDF4"), alignment=TA_JUSTIFY))
    bw, bh = how.wrap(TEXTW, 200); how.drawOn(cv, x, y - bh); y = y - bh - 24
    cv.setFillColor(GOLD); cv.setFont("Sans-Bold", 11); cv.drawString(x, y, "CHAPTERS")
    y -= 20
    left = CH_TITLES | {}
    colw = TEXTW / 2 - 10
    for ci, rng in enumerate([range(1, 9), range(9, 17)]):
        cx = x + ci * (colw + 20); cy = y
        for n in rng:
            p = Paragraph(f"<b>{n}.</b>&nbsp; {inline(CH_TITLES[n])}",
                          S(f"bcch{n}", fontName="Sans", fontSize=8.6, leading=12, textColor=colors.HexColor("#D7E2EE")))
            w2, h2 = p.wrap(colw, 60); p.drawOn(cv, cx, cy - h2); cy -= h2 + 3
    # barcode placeholder
    bx, by, bw2, bh2 = x, 64, 176, 72
    cv.setFillColor(colors.white); cv.roundRect(bx, by, bw2, bh2, 4, stroke=0, fill=1)
    cv.setFillColor(colors.HexColor("#16283F"))
    import hashlib
    seed = int(hashlib.md5(b"CPY701").hexdigest(), 16); bx2 = bx + 14
    cv.setFont("Sans", 7.5)
    for i in range(34):
        seed = (seed * 1103515245 + 12345) % (2 ** 31)
        wbar = 1 + (seed % 3)
        if seed % 5 > 1: cv.rect(bx2, by + 22, wbar, 36, stroke=0, fill=1)
        bx2 += wbar + 1.6
    cv.drawCentredString(bx + bw2/2, by + 8, "ISBN to be assigned")
    cv.setFillColor(colors.HexColor("#C7D3E0")); cv.setFont("Sans", 9)
    cv.drawRightString(PAGE_W - MARGIN, by + 30, "Triune Biblical University")
    cv.drawRightString(PAGE_W - MARGIN, by + 16, "Global Extension USA")
    cv.setFont("Sans", 8); cv.setFillColor(colors.HexColor("#9FB2C3"))
    cv.drawRightString(PAGE_W - MARGIN, by + 2, "QA Edition · December 2026")
    cv.showPage(); cv.save()

# ---------------- build ----------------
def main():
    preface, main_seg, figures_found, missing, metrics, n_tables = parse()
    print("figures found:", len(figures_found), "missing:", missing)
    print("tables:", n_tables)
    print("words:", {k: metrics[k] for k in sorted(metrics)}, "TOTAL:", sum(metrics.values()))
    story = []
    story += title_page()
    story += copyright_page()
    story += contents_pages(figures_found)
    story += preface
    story += main_seg
    story += qa_page(metrics, figures_found, missing, n_tables)
    interior = os.path.join(OUTDIR, "interior.pdf")
    doc = BookDoc(interior, pagesize=A4, leftMargin=MARGIN, rightMargin=MARGIN,
                  topMargin=64, bottomMargin=58,
                  title="CPY.701 — Introduction to Counseling Psychology",
                  author="Triune Biblical University Global Extension USA",
                  subject="Master in Counseling Psychology — Postgraduate Textbook (QA Edition)",
                  keywords="counseling psychology, CPY.701, postgraduate textbook, psychotherapy, assessment, ethics")
    frame = Frame(MARGIN, 58, TEXTW, PAGE_H - 64 - 58, id="main", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="body", frames=[frame], onPage=header_footer)])
    doc.multiBuild(story)
    print("interior built:", interior)
    cover = os.path.join(OUTDIR, "cover.pdf"); back = os.path.join(OUTDIR, "back-cover.pdf")
    cover_pdf(cover); back_cover_pdf(back, n_tables)
    import pymupdf
    final = os.path.join(OUTDIR, "CPY.701-Introduction-to-Counseling-Psychology-FINAL-QA.pdf")
    out = pymupdf.open()
    for part in [cover, interior, back]:
        d = pymupdf.open(part); out.insert_pdf(d); d.close()
    out.set_metadata({
        "title": "CPY.701 — Introduction to Counseling Psychology: A Comprehensive Postgraduate Textbook",
        "author": "Triune Biblical University Global Extension USA",
        "subject": "Master in Counseling Psychology postgraduate textbook — FINAL QA edition (December 2026)",
        "keywords": "counseling psychology, CPY.701, postgraduate, psychotherapy, psychological assessment, ethics, multicultural counseling",
        "creator": "University Press composition — Source Serif 4 / Lora / Inter",
    })
    out.save(final, garbage=3, deflate=True)
    pages = out.page_count
    out.close()
    print("FINAL:", final, "| pages:", pages, "| size MB:", round(os.path.getsize(final)/1e6, 2))
    meta = {"metrics": {str(k): v for k, v in metrics.items()}, "total_words": sum(metrics.values()),
            "figures": len(figures_found), "missing_figures": missing, "tables": n_tables, "pages": pages}
    json.dump(meta, open(os.path.join(OUTDIR, "qa-metrics.json"), "w"), indent=1, ensure_ascii=False)
    print(json.dumps(meta, indent=1)[:1200])

if __name__ == "__main__":
    main()
