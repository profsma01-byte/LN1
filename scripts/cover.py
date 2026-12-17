"""Front-cover proof, typeset in the book's own fonts and palette.

No generated or stock imagery: the thread motif is drawn as vector paths, so the
cover is resolution-independent, prints at any trim, and matches the interior
exactly. Front cover only. A wraparound needs the printer's stock thickness to
compute the spine, so it is deliberately not guessed here.

    .venv/bin/python scripts/cover.py            # proof, with the PROOF slug
    .venv/bin/python scripts/cover.py --clean    # no slug, once approved
"""
from __future__ import annotations

import argparse
import math
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

from model import ROOT, load_book
from theme import (IVORY, FOREST, AMBER, GOLD, FONT_FILES, font_path)

W, H = 432.0, 648.0                     # 6 x 9 in
OUT = ROOT / "deliverables" / "cover"
DISPLAY = "SourceSerif4Display-Semibold"
DISPLAY_L = "SourceSerif4Display-Light"
SANS = "SourceSans3-Regular"
SANS_L = "SourceSans3-Light"
SANS_B = "SourceSans3-Semibold"


def register():
    for name in (DISPLAY, DISPLAY_L, SANS, SANS_L, SANS_B):
        pdfmetrics.registerFont(TTFont(name, str(font_path(name))))


def tracked(c, x, y, text, font, size, tracking, color, align="left"):
    """Draw letter-spaced text; returns its width."""
    width = sum(pdfmetrics.stringWidth(ch, font, size) for ch in text)
    width += tracking * (len(text) - 1)
    if align == "center":
        x -= width / 2.0
    elif align == "right":
        x -= width
    c.saveState()
    c.setFillColor(color)
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setCharSpace(tracking)
    t.textOut(text)
    c.drawText(t)
    c.restoreState()
    return width


def wrap(text, font, size, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if pdfmetrics.stringWidth(trial, font, size) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def threads(c, top, bottom, left, right, ivory, gold, amber):
    """Vertical strands; one leaves the rhythm and re-enters on a new path."""
    n = 26
    step = (right - left) / (n - 1)
    diverge, target = 15, 20
    ymid = top - (top - bottom) * 0.40
    ylow = top - (top - bottom) * 0.68
    c.saveState()
    c.setLineCap(1)
    for i in range(n):
        x = left + i * step
        if i == diverge:
            continue
        stop = ylow if i == target else bottom
        # weight and colour fall off towards the edges: a woven, not printed, feel
        d = abs(i - (n - 1) / 2.0) / ((n - 1) / 2.0)
        col = gold if i % 5 == 0 else ivory
        c.setStrokeColor(col)
        c.setStrokeAlpha(0.30 + 0.34 * (1 - d))
        c.setLineWidth(0.55 if i % 5 else 0.8)
        amp = 3.2 + 2.6 * math.sin(i * 0.7)
        p = c.beginPath()
        p.moveTo(x, stop)
        segs = 6
        for s in range(segs):
            y0 = stop + (top - stop) * s / segs
            y1 = stop + (top - stop) * (s + 1) / segs
            sway = amp * math.sin(i * 0.9 + s * 1.15)
            sway2 = amp * math.sin(i * 0.9 + (s + 1) * 1.15)
            p.curveTo(x + sway, y0 + (y1 - y0) * 0.34,
                      x + sway2, y0 + (y1 - y0) * 0.68,
                      x + sway2, y1)
        c.drawPath(p, stroke=1, fill=0)

    # the strand that changes course: it keeps the rhythm, leaves it, and
    # rejoins the weave four columns along. Tangents are vertical at both
    # joins so the curve reads as one continuous thread, not a kink.
    x = left + diverge * step
    x2 = left + target * step
    c.setStrokeColor(amber)
    c.setStrokeAlpha(0.95)
    c.setLineWidth(1.5)
    p = c.beginPath()
    p.moveTo(x, top)
    p.curveTo(x + 2.4, top - (top - ymid) * 0.36,
              x, ymid + (top - ymid) * 0.30, x, ymid)
    p.curveTo(x, ymid - (ymid - ylow) * 0.55,
              x2, ylow + (ymid - ylow) * 0.55, x2, ylow)
    p.curveTo(x2, ylow - (ylow - bottom) * 0.4,
              x2 + 1.8, bottom + (ylow - bottom) * 0.3, x2, bottom)
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()


def front_panel(c, book, proof=True, slug=True):
    """Draw the front cover into the current 432 x 648 coordinate space."""
    ivory, gold, amber = HexColor(IVORY), HexColor(GOLD), HexColor(AMBER)
    c.setFillColor(HexColor(FOREST))
    c.rect(0, 0, W, H, stroke=0, fill=1)

    M = 52.0
    # ---- title block, upper third
    y = H - 96
    tracked(c, M, y, "FIRST EDITION", SANS, 7.4, 2.2, gold)
    y -= 16
    c.setStrokeColor(gold)
    c.setStrokeAlpha(0.55)
    c.setLineWidth(0.6)
    c.line(M, y, M + 46, y)
    c.setStrokeAlpha(1)

    title_lines = ["The Patterns", "We Carry"]
    y -= 46
    c.setFillColor(ivory)
    for ln in title_lines:
        c.setFont(DISPLAY, 39.5)
        c.drawString(M, y, ln)
        y -= 44

    y -= 6
    c.setFillColor(gold)
    for ln in wrap(book["subtitle"], SANS_L, 11.4, W - 2 * M - 6):
        c.setFont(SANS_L, 11.4)
        c.drawString(M, y, ln)
        y -= 16.5

    # ---- motif, middle and lower half
    threads(c, top=y - 34, bottom=118.0, left=M + 2, right=W - M - 2,
            ivory=ivory, gold=gold, amber=amber)

    # ---- author
    c.setStrokeColor(gold)
    c.setStrokeAlpha(0.45)
    c.line(M, 96, W - M, 96)
    c.setStrokeAlpha(1)
    name = book["author"].replace(" (PhD)", "")
    w = tracked(c, M, 72, name.upper(), SANS_B, 12.0, 2.6, ivory)
    tracked(c, M + w + 10, 72.4, "PhD", SANS, 9.0, 1.2, gold)

    if proof and slug:
        tracked(c, W - M, 34, "PROOF \u00b7 NOT FOR PUBLICATION", SANS, 6.2, 1.5,
                gold, align="right")


def make(proof: bool = True):
    register()
    book = load_book()
    OUT.mkdir(parents=True, exist_ok=True)
    pdf = OUT / "The_Patterns_We_Carry_Cover.pdf"
    c = canvas.Canvas(str(pdf), pagesize=(W, H))
    c.setTitle(f"{book['title']} — front cover proof")
    c.setAuthor(book["author"])
    c.setSubject("Front cover proof, 6 x 9 in, vector artwork")
    front_panel(c, book, proof=proof)
    c.showPage()
    c.save()

    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    png = OUT / "The_Patterns_We_Carry_Cover_300dpi.png"
    doc[0].render(scale=300 / 72.0).to_pil().save(png)
    prev = OUT / "cover_preview.png"
    doc[0].render(scale=1.9).to_pil().save(prev)
    print(f"cover  {pdf.relative_to(ROOT)}  {pdf.stat().st_size:,} B")
    print(f"       {png.name}  {png.stat().st_size:,} B  (1800 x 2700, 300 dpi)")
    return pdf, prev


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--clean", action="store_true",
                    help="omit the PROOF slug (only once the cover is approved)")
    a = ap.parse_args()
    make(proof=not a.clean)
