"""Full wraparound cover: back, spine, front, with bleed.

Spine width is not a design choice. It is the page count of the final interior
PDF multiplied by the printer's paper thickness, and it moves when either
changes. The figures below are Amazon KDP's, from its own help page
(Create a Paperback Cover, G201953020), checked 30 November 2026:

    black and white, white paper    0.002252 in per page
    black and white, cream paper    0.0025   in per page
    standard colour, white paper    0.002252 in per page
    premium colour, white paper     0.002347 in per page

    cover width  = bleed + back + spine + front + bleed
    cover height = bleed + trim height + bleed
    bleed        = 0.125 in on the top, bottom and outside edges only

KDP rounds the page count up to an even number, so a 687-page interior is
printed as 688 and the spine is calculated on 688. Spine text needs at least 79
pages (80 in Cover Creator) and at least 0.0625 in of clearance from each fold;
this module keeps lettering 0.125 in inside each fold to absorb binding drift.

Nothing here is a submission file until the front cover and the back-cover copy
are approved: every output carries a PROOF slug, and the guide overlay is a
separate file that must never be uploaded to a printer.

    .venv/bin/python scripts/wrap.py                 # cream and white, plus guides
    .venv/bin/python scripts/wrap.py --stock cream
    .venv/bin/python scripts/wrap.py --pages 688 --per-page 0.0025
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor

from model import ROOT, load_book
from theme import IVORY, FOREST, AMBER, GOLD
import cover as cv

OUT = ROOT / "deliverables" / "cover"
PROD = ROOT / "production"
BLEED = 0.125 * 72.0
PT = 72.0
STOCKS = {"white": 0.002252, "cream": 0.0025,
          "standard-colour": 0.002252, "premium-colour": 0.002347}


def interior_pages() -> int:
    import pypdf
    pdf = ROOT / "deliverables" / "The_Patterns_We_Carry.pdf"
    n = len(pypdf.PdfReader(str(pdf)).pages)
    return n + (n % 2)                      # KDP rounds up to an even count


def back_copy() -> list:
    """The back-cover paragraphs from the unapproved marketing draft."""
    src = (PROD / "MARKETING_DRAFT.md").read_text(encoding="utf-8")
    section = src.split("## 3. Back-cover copy")[1].split("## 4.")[0]
    # the split leaves the rest of the heading line ("(about 200 words)");
    # drop it before reading the quoted paragraphs
    section = section.split("\n", 1)[1]
    blocks, buf = [], []
    for ln in section.splitlines():
        t = re.sub(r"^>\s?", "", ln).rstrip()
        if not t.strip():
            if buf:
                blocks.append(" ".join(buf).strip())
                buf = []
            continue
        buf.append(t.strip())
    if buf:
        blocks.append(" ".join(buf).strip())
    return [b.replace("*The Patterns We Carry*", "The Patterns We Carry")
            for b in blocks if len(b) > 2]


def draw_back(c, book, proof=True):
    ivory, gold = HexColor(IVORY), HexColor(GOLD)
    M = 54.0
    y = cv.H - 88
    cv.tracked(c, M, y, "PSYCHOLOGY", cv.SANS, 7.4, 2.2, gold)
    y -= 26
    c.setFillColor(ivory)
    hook = "You can understand a pattern perfectly and still perform it."
    for ln in cv.wrap(hook, cv.DISPLAY_L, 15.5, cv.W - 2 * M):
        c.setFont(cv.DISPLAY_L, 15.5)
        c.drawString(M, y, ln)
        y -= 20
    y -= 10
    c.setStrokeColor(gold)
    c.setStrokeAlpha(0.5)
    c.setLineWidth(0.6)
    c.line(M, y, M + 46, y)
    c.setStrokeAlpha(1)
    y -= 22

    # barcode reserve: 2 x 1.2 in, bottom right, clear of the trim
    bw, bh = 2.0 * PT, 1.2 * PT
    bx, by = cv.W - M - bw, 50.0
    floor = by + bh + 14          # copy must stop above the reserve

    paras = back_copy()
    width = cv.W - 2 * M
    # fit the copy to the space rather than letting it run into the barcode
    size, lead, gap = 10.2, 14.4, 8.0
    while size > 8.4:
        lines = [cv.wrap(p, "SourceSerif4-Regular", size, width) for p in paras]
        need = sum(len(l) for l in lines) * lead + (len(paras) - 1) * gap
        if y - need >= floor:
            break
        size -= 0.2
        lead -= 0.25
        gap -= 0.2
    c.setFillColor(ivory)
    for lines in lines:
        for ln in lines:
            c.setFont("SourceSerif4-Regular", size)
            c.drawString(M, y, ln)
            y -= lead
        y -= gap

    c.setFillColor(HexColor("#FFFFFF"))
    c.rect(bx, by, bw, bh, stroke=0, fill=1)
    if proof:
        c.setFillColor(HexColor("#9A9A96"))
        c.setFont(cv.SANS, 6.4)
        c.drawCentredString(bx + bw / 2, by + bh / 2 - 3, "BARCODE AREA — LEAVE CLEAR")
        cv.tracked(c, M, 30, "PROOF · NOT FOR PUBLICATION", cv.SANS, 6.2, 1.5, gold)


def draw_spine(c, book, spine_w, proof=True):
    ivory, gold = HexColor(IVORY), HexColor(GOLD)
    clear = 0.125 * PT
    usable = spine_w - 2 * clear
    if usable < 12:
        return
    c.saveState()
    c.translate(spine_w / 2.0, cv.H - 96)
    c.rotate(-90)
    c.setFillColor(ivory)
    size = min(15.0, usable * 0.55)
    c.setFont(cv.DISPLAY, size)
    c.drawString(0, -size * 0.35, book["title"])
    title_w = c.stringWidth(book["title"], cv.DISPLAY, size)
    c.setFillColor(gold)
    c.setFont(cv.SANS, min(9.5, usable * 0.34))
    c.drawString(title_w + 26, -size * 0.32, "Abili")
    c.restoreState()


def guides(c, total_w, total_h, spine_w):
    """Trim, fold and safe-zone overlay. Checking only; never submitted."""
    c.saveState()
    c.setLineWidth(0.5)
    c.setStrokeColor(HexColor("#E0332E"))
    c.setDash(3, 2)
    c.rect(BLEED, BLEED, total_w - 2 * BLEED, total_h - 2 * BLEED, stroke=1, fill=0)
    x_back_fold = BLEED + cv.W
    x_front_fold = x_back_fold + spine_w
    for x in (x_back_fold, x_front_fold):
        c.line(x, 0, x, total_h)
    c.setStrokeColor(HexColor("#2E7DE0"))
    safe = 0.125 * PT
    c.rect(BLEED + safe, BLEED + safe, cv.W - 2 * safe, cv.H - 2 * safe, stroke=1, fill=0)
    c.rect(x_front_fold + safe, BLEED + safe, cv.W - 2 * safe, cv.H - 2 * safe,
           stroke=1, fill=0)
    c.setDash()
    c.setFillColor(HexColor("#E0332E"))
    c.setFont(cv.SANS, 7)
    c.drawString(BLEED + 4, total_h - BLEED - 10, "trim")
    c.drawString(x_back_fold + 3, total_h - 12, f"spine {spine_w/72:.3f} in")
    c.setFillColor(HexColor("#2E7DE0"))
    c.drawString(BLEED + safe + 4, BLEED + safe + 4, "safe zone 0.125 in inside trim")
    c.restoreState()


def build(stock: str, pages: int, per_page: float, proof: bool = True,
          with_guides: bool = False):
    cv.register()
    cv.pdfmetrics.registerFont(cv.TTFont("SourceSerif4-Regular",
                                         str(cv.font_path("SourceSerif4-Regular"))))
    book = load_book()
    OUT.mkdir(parents=True, exist_ok=True)
    spine = pages * per_page * PT
    total_w = 2 * BLEED + 2 * cv.W + spine
    total_h = cv.H + 2 * BLEED
    name = f"The_Patterns_We_Carry_Cover_Wrap_{stock}"
    if with_guides:
        name += "_GUIDES"
    pdf = OUT / f"{name}.pdf"
    c = canvas.Canvas(str(pdf), pagesize=(total_w, total_h))
    c.setTitle(f"{book['title']} — wraparound cover {'proof' if proof else 'print file'}")
    c.setAuthor(book["author"])
    c.setSubject(f"{pages} pages, {stock}, spine {spine/PT:.4f} in, 0.125 in bleed")

    # one continuous ground across the whole wrap: no hard edge at either fold
    c.setFillColor(HexColor(FOREST))
    c.rect(0, 0, total_w, total_h, stroke=0, fill=1)

    c.saveState()
    c.translate(BLEED, BLEED)
    draw_back(c, book, proof=proof)
    c.restoreState()

    c.saveState()
    c.translate(BLEED + cv.W, BLEED)
    draw_spine(c, book, spine, proof=proof)
    c.restoreState()

    c.saveState()
    c.translate(BLEED + cv.W + spine, BLEED)
    cv.front_panel(c, book, proof=proof, slug=False)
    c.restoreState()

    if proof:
        c.setFillColor(HexColor(GOLD))
        cv.tracked(c, total_w - BLEED - 52, 20, "PROOF · NOT FOR PUBLICATION",
                   cv.SANS, 6.2, 1.5, HexColor(GOLD), align="right")
    if with_guides:
        guides(c, total_w, total_h, spine)
    c.showPage()
    c.save()

    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    png = OUT / f"{name}.png"
    doc[0].render(scale=150 / 72.0).to_pil().save(png)
    return {"stock": stock, "pages": pages, "per_page_in": per_page,
            "spine_in": round(spine / PT, 4),
            "wrap_w_in": round(total_w / PT, 4),
            "wrap_h_in": round(total_h / PT, 4),
            "pdf": str(pdf.relative_to(ROOT)), "png": str(png.relative_to(ROOT)),
            "bytes": pdf.stat().st_size}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stock", default="both", choices=["both", *STOCKS])
    ap.add_argument("--pages", type=int, default=None)
    ap.add_argument("--per-page", type=float, default=None)
    ap.add_argument("--clean", action="store_true")
    a = ap.parse_args()
    pages = a.pages or interior_pages()
    stocks = ["cream", "white"] if a.stock == "both" else [a.stock]
    rows = []
    for s in stocks:
        pp = a.per_page if a.per_page is not None else STOCKS[s]
        rows.append(build(s, pages, pp, proof=not a.clean))
    if not a.clean:
        rows.append(build(stocks[0], pages,
                          a.per_page if a.per_page is not None else STOCKS[stocks[0]],
                          proof=True, with_guides=True))
    for r in rows:
        print(f"{r['stock']:16} {r['pages']} pp  spine {r['spine_in']:.4f} in  "
              f"wrap {r['wrap_w_in']:.3f} x {r['wrap_h_in']:.3f} in  "
              f"{r['bytes']:,} B  {Path(r['pdf']).name}")
    (ROOT / "_tmp").mkdir(exist_ok=True)
    import json
    (ROOT / "_tmp" / "wrap_specs.json").write_text(
        json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
