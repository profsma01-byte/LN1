#!/usr/bin/env python3
"""Generate Phase 07 Lecture Presentations (BTS-PR-01) and 4K slide images (BTS-PR-02).

One shared slide-data model extracted from each verified textbook chapter is
rendered twice: (a) a 16:9 PPTX deck (institutional footer, no logo, speaker
notes citing source sections) and (b) an individual 3840x2160 PNG per slide
(Pillow, palette-quantised for file size). Content slide bullets are taken
from section lead text; question/answer material is never included (mirrors
the workbook separation). 

Usage: generate_presentations.py [chapter]     e.g. 1  (default: all 14)
Outputs: 06_Lecture_Presentations/BTS_DAYnn_Presentation.pptx
         06_Lecture_Presentations/slide_images/BTS_DAYnn_Slide_sss_4K.png
"""
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, "..", ".."))
TB_DIR = os.path.join(ROOT, "03_Comprehensive_Textbook")
OUT_DIR = os.path.join(ROOT, "06_Lecture_Presentations")
IMG_DIR = os.path.join(OUT_DIR, "slide_images")
FONT_DIR = os.path.join(ROOT, "00_Production_Management", "assets", "fonts")

NAVY = (20, 38, 63)
GOLD = (193, 154, 61)
INK = (35, 42, 51)
BG = (250, 247, 242)
W, H = 3840, 2160
MX = 150  # margin px

_font_cache = {}
def font(name, size):
    key = (name, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    return _font_cache[key]

F_TITLE = "Inter_800ExtraBold.ttf"
F_BOLD = "Inter_700Bold.ttf"
F_MED = "Inter_600SemiBold.ttf"
F_REG = "Inter_400Regular.ttf"
F_SERIF = "SourceSerif4_600SemiBold.ttf"

# ---------------------------------------------------------------- extraction

def clean(s):
    s = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", s)
    s = s.replace("**", "").replace("*", "").replace("`", "")
    s = re.sub(r"^[-*]\s+", "", s.strip())
    s = re.sub(r"^\d+[.)]\s+", "", s.strip())
    return " ".join(s.split())

def truncate(s, n=118):
    s = clean(s)
    if len(s) <= n:
        return s
    cut = s.rfind(" ", 0, n)
    return (s[:cut] if cut > 40 else s[:n]).rstrip(" ,;:.") + "…"

def sentences(text, maxn=5, n=118):
    text = clean(text)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", text)
    out = []
    for p in parts:
        p = p.strip().rstrip(".")
        if len(p) >= 25:
            out.append(truncate(p, n))
        if len(out) >= maxn:
            break
    return out

def section_body(md, heading_substr):
    m = re.search(r"^## [^\n]*" + re.escape(heading_substr) + r"[^\n]*$", md, flags=re.M)
    if not m:
        return ""
    r = md[m.end():]
    nx = re.search(r"^## ", r, flags=re.M)
    return r[:nx.start()] if nx else r

def all_sections(md):
    out = []
    heads = list(re.finditer(r"^## (.+)$", md, flags=re.M))
    for i, m in enumerate(heads):
        end = heads[i + 1].start() if i + 1 < len(heads) else len(md)
        out.append((m.group(1).strip(), md[m.end():end]))
    return out

def numbered_items(text):
    parts = re.split(r"(?m)^(?=\d+\.\s)", text)
    out = []
    for p in parts:
        p = p.strip()
        if re.match(r"\d+\.\s", p):
            out.append(clean(re.sub(r"^\d+\.\s+", "", p)))
    return [o for o in out if o]

def bullets_or_numbered(text):
    bl = [clean(l.strip()[2:]) for l in text.splitlines() if l.strip().startswith(("- ", "* "))]
    return bl if bl else numbered_items(text)

def parse_terms(sec_text):
    terms, seen = [], set()
    for line in sec_text.splitlines():
        l = line.strip()
        term = definition = ""
        if l.startswith("|"):
            cells = [c.strip().strip("*") for c in l.strip("|").split("|")]
            if len(cells) >= 2:
                term, definition = cells[0], cells[1]
        m = re.match(r"^-?\s*\*\*(.+?):\*\*\s*(.*)$", l)
        if m:
            term, definition = m.group(1).strip(), m.group(2).strip()
        if term and term.lower() != "term" and not set(term) <= set("-: ") and term not in seen:
            seen.add(term)
            terms.append((term, clean(definition)))
    return terms

SKIP = ("Learning objectives", "Key technical terminology", "Practical exercises",
        "Review questions", "Answer guide", "References and recommended reading")

def build_slides(n):
    md = open(os.path.join(TB_DIR, f"BTS_Textbook_CH{n:02d}.md"), encoding="utf-8").read()
    subtitle = re.search(r"^subtitle: (.+)$", md, flags=re.M).group(1).strip()
    disp = re.sub(r"^Chapter \d+ — ", "", subtitle)
    slides = [dict(kind="title", title=f"Chapter {n} — {disp}",
                   sub=f"BTS-TB-{n:02d} · Lecture Presentation BTS-PR-01 · Day {n}",
                   source=f"Textbook Chapter {n}")]
    obj = numbered_items(section_body(md, "Learning objectives"))
    slides.append(dict(kind="bullets", title="Learning objectives",
                       bullets=[truncate(o, 110) for o in obj[:8]] +
                               ([f"… plus {len(obj)-8} more in the chapter (§{n}.2)"] if len(obj) > 8 else []),
                       source=f"Chapter {n} §{n}.2"))
    terms = parse_terms(section_body(md, "Key technical terminology") or section_body(md, "Glossary"))
    slides.append(dict(kind="bullets", title="Key terms used in this chapter",
                       bullets=[truncate(f"{t} — {d.split('. ')[0]}", 112) for t, d in terms[:9]],
                       source=f"Chapter {n} terminology"))
    content, safety, pitfalls, summary, worked, cases = [], "", "", "", "", []
    for head, body in all_sections(md):
        hl = head.lower()
        if any(k.lower() in hl for k in SKIP):
            continue
        if "glossary" in hl:
            continue
        if "common professional mistakes" in hl or hl.strip().endswith("common mistakes") or "common mistakes" in hl:
            pitfalls = body
        elif "chapter summary" in hl:
            summary = body
        elif "safety" in hl and not safety:
            safety = body
        elif "worked examples" in hl:
            worked = body
        elif "case study" in hl or "cases from practice" in hl:
            cases.append((head, body))
        elif re.search(r"exercises\s*$", hl):
            continue
        else:
            content.append((head, body))
    if content:
        slides.insert(3, dict(kind="bullets", title="Chapter roadmap",
                               bullets=[truncate(re.sub(r"^[\d.]+\s*", "", h).strip(), 100) for h, _ in content[:10]],
                               source=f"Chapter {n} structure"))
    for head, body in content[:12]:
        title = re.sub(r"^[\d.]+\s*", "", head).strip()
        slides.append(dict(kind="bullets", title=title, bullets=sentences(body, 5),
                           source=f"Chapter {n} {head.split()[0] if head.split() else ''}"))
    figs = re.findall(r"!\[([^\]]*)\]\((figures/[^)]+)\)", md)
    for cap, path in figs[:2]:
        slides.append(dict(kind="figure", title=f"Figure — {disp}", image=os.path.join(TB_DIR, path),
                           caption=clean(cap), source=f"Chapter {n} figure"))
    if worked:
        titles = re.findall(r"\*\*Worked Example ([\d.]+) — ([^*]+)\*\*", worked)
        bl = [truncate(f"Example {a} — {b.strip().rstrip('.')}", 112) for a, b in titles]
        bl.append("Methods are worked live in session; full steps in the chapter.")
        slides.append(dict(kind="bullets", title="Worked examples", bullets=bl, source=f"Chapter {n} worked examples"))
    for head, body in cases[:2]:
        title = re.sub(r"^[\d.]+\s*", "", head).strip()
        slides.append(dict(kind="bullets", title=title[:80], bullets=sentences(body, 4),
                           source=f"Chapter {n} case study (simulated)"))
    if safety:
        slides.append(dict(kind="bullets", title="Safety and boundaries for this chapter",
                           bullets=sentences(safety, 5), source=f"Chapter {n} safety"))
    if pitfalls:
        items = bullets_or_numbered(pitfalls)
        slides.append(dict(kind="bullets", title="Professional pitfalls to avoid",
                           bullets=[truncate(i.split(". ")[0], 115) for i in items[:6]],
                           source=f"Chapter {n} common mistakes"))
    if summary:
        slides.append(dict(kind="bullets", title="Chapter summary — key takeaways",
                           bullets=sentences(summary, 5), source=f"Chapter {n} summary"))
    slides.append(dict(kind="bullets", title="Close — references and next steps",
                       bullets=[f"Full references: textbook Chapter {n}, closing section.",
                                f"Practical work: Workbook Unit {n} (BTS-WB-01) tasks and records.",
                                "Questions & discussion."],
                       source=f"Chapter {n}"))
    if len(slides) < 21 and len(terms) > 9:
        slides.insert(3, dict(kind="bullets", title="Key terms (continued)",
                               bullets=[truncate(f"{t} — {d.split('. ')[0]}", 112) for t, d in terms[9:18]],
                               source=f"Chapter {n} terminology"))
    if len(slides) < 20:
        cand = max((x for x in slides if x["kind"] == "bullets" and len(x.get("bullets", [])) >= 4),
                   key=lambda x: len(x["bullets"]))
        half = len(cand["bullets"]) // 2
        cont = dict(kind="bullets", title=cand["title"][:60] + " (continued)",
                    bullets=cand["bullets"][half:], source=cand["source"])
        cand["bullets"] = cand["bullets"][half:]
        slides.insert(slides.index(cand) + 1, cont)
    return slides, disp

# ---------------------------------------------------------------- PNG rendering

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_bullets(draw, bullets, x, y, maxw, fnt, line_h, gap):
    for b in bullets:
        for j, ln in enumerate(wrap(draw, b, fnt, maxw - 90)):
            if j == 0:
                draw.text((x, y), "•", font=fnt, fill=GOLD)
            draw.text((x + 80, y), ln, font=fnt, fill=INK)
            y += line_h
        y += gap
    return y

def render_png(slide, idx, total, day, disp):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    foot = f"BTS-PR-01 · Day {day} · Slide {idx}/{total}"
    if slide["kind"] == "title":
        d.rectangle([0, 0, W, H], fill=NAVY)
        d.rectangle([MX, 760, MX + 520, 772], fill=GOLD)
        y = 830
        for ln in wrap(d, slide["title"], font(F_SERIF, 128), W - 2 * MX):
            d.text((MX, y), ln, font=font(F_SERIF, 128), fill=(255, 255, 255))
            y += 168
        d.text((MX, y + 30), slide["sub"], font=font(F_MED, 56), fill=GOLD)
        d.text((MX, H - 210), "Triune Biblical University Global Extension USA",
               font=font(F_REG, 44), fill=(205, 214, 226))
        d.text((W - MX - d.textlength(foot, font=font(F_REG, 44)), H - 210), foot,
               font=font(F_REG, 44), fill=(205, 214, 226))
    else:
        title_f = font(F_TITLE, 84)
        y = 105
        for ln in wrap(d, slide["title"], font(F_TITLE, 84), W - 2 * MX)[:2]:
            d.text((MX, y), ln, font=title_f, fill=NAVY)
            y += 108
        d.rectangle([MX, y + 18, MX + 420, y + 30], fill=GOLD)
        y += 110
        if slide["kind"] == "figure":
            fig = Image.open(slide["image"]).convert("RGB")
            maxw, maxh = W - 2 * MX, 1420
            fig.thumbnail((maxw, maxh))
            img.paste(fig, ((W - fig.width) // 2, y))
            d = ImageDraw.Draw(img)
            cy = y + fig.height + 45
            for ln in wrap(d, slide["caption"], font(F_REG, 46), W - 2 * MX)[:2]:
                d.text((MX, cy), ln, font=font(F_REG, 46), fill=INK)
                cy += 64
        else:
            bl = slide.get("bullets", [])
            if len(bl) > 7:
                half = (len(bl) + 1) // 2
                draw_bullets(d, bl[:half], MX, y, (W - 2 * MX - 70) // 2, font(F_REG, 50), 68, 30)
                draw_bullets(d, bl[half:], MX + (W - 2 * MX) // 2 + 70, y, (W - 2 * MX - 70) // 2, font(F_REG, 50), 68, 30)
            else:
                draw_bullets(d, bl, MX, y, W - 2 * MX, font(F_REG, 56), 76, 38)
        d.rectangle([0, H - 118, W, H], fill=NAVY)
        d.text((MX, H - 82), "Triune Biblical University Global Extension USA",
               font=font(F_REG, 42), fill=(255, 255, 255))
        d.text((W - MX - d.textlength(foot, font=font(F_REG, 42)), H - 82), foot,
               font=font(F_REG, 42), fill=(255, 255, 255))
    q = img.convert("P", palette=Image.ADAPTIVE, colors=256)
    return q

# ---------------------------------------------------------------- PPTX rendering

def render_pptx(slides, day, disp, path):
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.text import PP_ALIGN
    from pptx.util import Inches, Pt

    def C(t):
        return RGBColor(*t)
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    total = len(slides)
    for idx, s in enumerate(slides, 1):
        sl = prs.slides.add_slide(blank)
        bg = sl.shapes.add_shape(1, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = C(NAVY) if s["kind"] == "title" else C(BG)
        bg.line.fill.background()
        bg.shadow.inherit = False
        if s["kind"] == "title":
            tb = sl.shapes.add_textbox(Inches(0.65), Inches(2.5), Inches(12.0), Inches(2.2)).text_frame
            tb.word_wrap = True
            p = tb.paragraphs[0]
            p.text = s["title"]
            p.font.size = Pt(44); p.font.bold = True; p.font.name = "Georgia"
            p.font.color.rgb = C((255, 255, 255))
            tb2 = sl.shapes.add_textbox(Inches(0.65), Inches(4.9), Inches(12.0), Inches(0.8)).text_frame
            tb2.word_wrap = True
            p2 = tb2.paragraphs[0]
            p2.text = s["sub"]
            p2.font.size = Pt(20); p2.font.name = "Calibri"; p2.font.color.rgb = C(GOLD)
        else:
            tb = sl.shapes.add_textbox(Inches(0.65), Inches(0.35), Inches(12.0), Inches(1.5)).text_frame
            tb.word_wrap = True
            p = tb.paragraphs[0]
            p.text = s["title"]
            p.font.size = Pt(30); p.font.bold = True; p.font.name = "Calibri"; p.font.color.rgb = C(NAVY)
            bar = sl.shapes.add_shape(1, Inches(0.65), Inches(1.55), Inches(1.6), Inches(0.05))
            bar.fill.solid(); bar.fill.fore_color.rgb = C(GOLD); bar.line.fill.background(); bar.shadow.inherit = False
            if s["kind"] == "figure":
                sl.shapes.add_picture(s["image"], Inches(1.2), Inches(1.85), width=Inches(10.9))
                tb3 = sl.shapes.add_textbox(Inches(0.65), Inches(6.35), Inches(12.0), Inches(0.6)).text_frame
                tb3.word_wrap = True
                p3 = tb3.paragraphs[0]
                p3.text = s["caption"]
                p3.font.size = Pt(13); p3.font.name = "Calibri"; p3.font.color.rgb = C(INK)
            else:
                tb4 = sl.shapes.add_textbox(Inches(0.65), Inches(1.85), Inches(12.0), Inches(4.9)).text_frame
                tb4.word_wrap = True
                for j, b in enumerate(s.get("bullets", [])):
                    pp = tb4.paragraphs[0] if j == 0 else tb4.add_paragraph()
                    pp.text = "•  " + b
                    pp.font.size = Pt(17); pp.font.name = "Calibri"; pp.font.color.rgb = C(INK)
                    pp.space_after = Pt(9); pp.line_spacing = 1.12
        strip = sl.shapes.add_shape(1, 0, prs.slide_height - Inches(0.42), prs.slide_width, Inches(0.42))
        strip.fill.solid(); strip.fill.fore_color.rgb = C(NAVY); strip.line.fill.background(); strip.shadow.inherit = False
        tf = strip.text_frame
        tf.word_wrap = True
        pf = tf.paragraphs[0]
        pf.text = "Triune Biblical University Global Extension USA"
        pf.font.size = Pt(10.5); pf.font.name = "Calibri"; pf.font.color.rgb = C((255, 255, 255))
        tf2 = sl.shapes.add_textbox(Inches(11.2), prs.slide_height - Inches(0.4), Inches(1.9), Inches(0.35)).text_frame
        tf2.word_wrap = True
        pr_ = tf2.paragraphs[0]
        pr_.alignment = PP_ALIGN.RIGHT
        pr_.text = f"BTS-PR-01 · Day {day} · {idx}/{total}"
        pr_.font.size = Pt(10.5); pr_.font.name = "Calibri"; pr_.font.color.rgb = C((255, 255, 255))
        sl.notes_slide.notes_text_frame.text = f"Source: {s.get('source','')} (Textbook Chapter {day})."
    prs.save(path)

def main():
    days = range(1, 15)
    if len(sys.argv) > 1:
        days = [int(sys.argv[1])]
    os.makedirs(IMG_DIR, exist_ok=True)
    for n in days:
        slides, disp = build_slides(n)
        pptx_path = os.path.join(OUT_DIR, f"BTS_DAY{n:02d}_Presentation.pptx")
        render_pptx(slides, n, disp, pptx_path)
        for i, s in enumerate(slides, 1):
            img = render_png(s, i, len(slides), n, disp)
            img.save(os.path.join(IMG_DIR, f"BTS_DAY{n:02d}_Slide_{i:03d}_4K.png"), optimize=True)
        print(f"Day {n:02d}: {len(slides)} slides -> {os.path.basename(pptx_path)} + {len(slides)} PNGs")

if __name__ == "__main__":
    main()
