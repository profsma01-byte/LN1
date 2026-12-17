"""Dual renderer for the original diagrams.

One specification in data/figures.json, two renderers:
  * draw_vector(canvas, spec, x, y, w) -> height   (PDF, resolution independent)
  * draw_png(spec, path, ppu)                      (DOCX / EPUB, 14 px per unit)

Virtual space is 100 units wide; y increases downwards.
"""
from __future__ import annotations

import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics

from model import load_figure_specs
from theme import CHARCOAL, INK_SOFT, IVORY, font_path, mono_hex


def HC(value):
    """Colour honouring the monochrome mode."""
    return HexColor(mono_hex(value))

SPECS = load_figure_specs()


def spec(fid: str) -> dict:
    if fid not in SPECS:
        raise KeyError(f"unknown figure id '{fid}'")
    return SPECS[fid]


def _node(spec_, nid):
    for nd in spec_.get("nodes", []):
        if nd["id"] == nid:
            return nd
    raise KeyError(f"unknown node '{nid}' in figure '{spec_['id']}'")


def _rect_exit(nd, tx, ty, gap):
    """Point on the node border along the line towards (tx, ty), plus gap."""
    cx, cy = nd["x"] + nd["w"] / 2.0, nd["y"] + nd["h"] / 2.0
    dx, dy = tx - cx, ty - cy
    if dx == 0 and dy == 0:
        return cx, cy
    hw, hh = nd["w"] / 2.0, nd["h"] / 2.0
    sx = hw / abs(dx) if dx else math.inf
    sy = hh / abs(dy) if dy else math.inf
    t = min(sx, sy)
    px, py = cx + dx * t, cy + dy * t
    ln = math.hypot(dx, dy)
    return px + dx / ln * gap, py + dy / ln * gap


def _edge_geom(spec_, e):
    a, b = _node(spec_, e["from"]), _node(spec_, e["to"])
    gap = e.get("gap", 1.5)
    anchor = e.get("anchor")
    acx, acy = a["x"] + a["w"] / 2.0, a["y"] + a["h"] / 2.0
    bcx, bcy = b["x"] + b["w"] / 2.0, b["y"] + b["h"] / 2.0
    if anchor == "bottom":
        p0 = (acx, a["y"] + a["h"] + gap)
        p2 = (bcx, b["y"] + b["h"] + gap)
    elif anchor == "top":
        p0 = (acx, a["y"] - gap)
        p2 = (bcx, b["y"] - gap)
    else:
        p0 = _rect_exit(a, bcx, bcy, gap)
        p2 = _rect_exit(b, acx, acy, gap)
    curve = e.get("curve", 0)
    if not curve:
        return p0, None, p2
    mx, my = (p0[0] + p2[0]) / 2.0, (p0[1] + p2[1]) / 2.0
    dx, dy = p2[0] - p0[0], p2[1] - p0[1]
    ln = math.hypot(dx, dy) or 1.0
    px, py = -dy / ln, dx / ln
    c = (mx + px * curve, my + py * curve)
    return p0, c, p2


def _bez(p0, c, p2, t):
    u = 1 - t
    return (u * u * p0[0] + 2 * u * t * c[0] + t * t * p2[0],
            u * u * p0[1] + 2 * u * t * c[1] + t * t * p2[1])


def _arrow(p_from, p_to, size):
    dx, dy = p_to[0] - p_from[0], p_to[1] - p_from[1]
    ln = math.hypot(dx, dy) or 1.0
    ux, uy = dx / ln, dy / ln
    px, py = -uy, ux
    base = (p_to[0] - ux * size, p_to[1] - uy * size)
    return [(p_to[0], p_to[1]),
            (base[0] + px * size * 0.45, base[1] + py * size * 0.45),
            (base[0] - px * size * 0.45, base[1] - py * size * 0.45)]


# --------------------------------------------------------------------------- PDF
def draw_vector(canv, sp: dict, x: float, y: float, w: float) -> float:
    s = w / float(sp["width"])
    h = sp["height"] * s

    def X(vx):
        return x + vx * s

    def Y(vy):
        return y + h - vy * s

    canv.saveState()
    canv.setFillColor(HC(sp.get("paper", IVORY)))
    canv.rect(x, y, w, h, stroke=0, fill=1)

    for b in sp.get("bands", []):
        canv.setLineWidth(b.get("lw", 0.4) * s)
        canv.setStrokeColor(HC(b.get("stroke", "#D9CDAE")))
        canv.setFillColor(HC(b.get("fill", IVORY)))
        canv.roundRect(X(b["x"]), Y(b["y"] + b["h"]), b["w"] * s, b["h"] * s,
                       1.2 * s, stroke=1, fill=1)

    for e in sp.get("edges", []):
        p0, c, p2 = _edge_geom(sp, e)
        canv.setLineWidth(0.42 * s)
        canv.setStrokeColor(HC("#8A8578"))
        canv.setFillColor(HC("#8A8578"))
        if e.get("style") == "dashed":
            canv.setDash(1.6 * s, 1.4 * s)
        else:
            canv.setDash()
        path = canv.beginPath()
        path.moveTo(X(p0[0]), Y(p0[1]))
        if c:
            path.curveTo(X(c[0]), Y(c[1]), X(c[0]), Y(c[1]), X(p2[0]), Y(p2[1]))
        else:
            path.lineTo(X(p2[0]), Y(p2[1]))
        canv.drawPath(path, stroke=1, fill=0)
        canv.setDash()
        tail = _bez(p0, c, p2, 0.9) if c else p0
        tri = _arrow(tail, p2, 1.9)
        ap = canv.beginPath()
        ap.moveTo(X(tri[0][0]), Y(tri[0][1]))
        ap.lineTo(X(tri[1][0]), Y(tri[1][1]))
        ap.lineTo(X(tri[2][0]), Y(tri[2][1]))
        ap.close()
        canv.drawPath(ap, stroke=0, fill=1)
        if e.get("label"):
            fs = e.get("labelsize", 2.6) * s
            mid = _bez(p0, c, p2, 0.5) if c else ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2)
            canv.setFont("SourceSerif4-It", fs)
            # Knock the line out behind the label: on a curved edge the arc
            # otherwise runs through the words and reads as a strikethrough.
            tw = pdfmetrics.stringWidth(e["label"], "SourceSerif4-It", fs)
            bx, by = X(mid[0]) - tw / 2.0 - 1.2 * s, Y(mid[1] + 3.4) - 0.9 * s
            canv.setFillColor(HC(IVORY))
            canv.rect(bx, by, tw + 2.4 * s, fs * 1.18, stroke=0, fill=1)
            canv.setFillColor(HC(INK_SOFT))
            canv.drawCentredString(X(mid[0]), Y(mid[1] + 3.4), e["label"])

    for nd in sp.get("nodes", []):
        canv.setLineWidth(0.62 * s)
        canv.setStrokeColor(HC(nd.get("stroke", "#1F3D2E")))
        canv.setFillColor(HC(nd.get("fill", IVORY)))
        canv.roundRect(X(nd["x"]), Y(nd["y"] + nd["h"]), nd["w"] * s, nd["h"] * s,
                       1.6 * s, stroke=1, fill=1)
        cx = nd["x"] + nd["w"] / 2.0
        fs = nd.get("size", 3.1) * s
        ss = nd.get("subsize", 2.5) * s
        if nd.get("sub"):
            canv.setFont("SourceSans3-Semibold", fs)
            canv.setFillColor(HC(CHARCOAL))
            canv.drawCentredString(X(cx), Y(nd["y"] + nd["h"] * 0.42), nd["label"])
            canv.setFont("SourceSerif4-It", ss)
            canv.setFillColor(HC(INK_SOFT))
            _centred_lines(canv, nd["sub"], X(cx), Y(nd["y"] + nd["h"] * 0.60),
                           nd["w"] * s * 0.92, ss, ss * 1.12)
        else:
            canv.setFont("SourceSans3-Semibold", fs)
            canv.setFillColor(HC(CHARCOAL))
            canv.drawCentredString(X(cx), Y(nd["y"] + nd["h"] * 0.58), nd["label"])

    for lb in sp.get("labels", []):
        fs = lb.get("size", 2.8) * s
        canv.setFont(lb.get("font", "SourceSerif4-Regular"), fs)
        canv.setFillColor(HC(lb.get("color", CHARCOAL)))
        if lb.get("align") == "center":
            canv.drawCentredString(X(lb["x"]), Y(lb["y"]) - fs * 0.34, lb["text"])
        else:
            canv.drawString(X(lb["x"]), Y(lb["y"]) - fs * 0.34, lb["text"])
    canv.restoreState()
    return h


def _centred_lines(canv, text, cx, y_top, max_w, fs, lead):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if canv.stringWidth(trial, "SourceSerif4-It", fs) > max_w and cur:
            lines.append(cur)
            cur = wd
        else:
            cur = trial
    if cur:
        lines.append(cur)
    for i, ln in enumerate(lines):
        canv.drawCentredString(cx, y_top - i * lead, ln)


# --------------------------------------------------------------------------- raster
def _pil_font(name, px):
    return ImageFont.truetype(str(font_path(name)), max(1, int(round(px))))


def draw_png(sp: dict, path: Path, ppu: int = 14) -> Path:
    W = int(sp["width"] * ppu)
    H = int(sp["height"] * ppu)
    img = Image.new("RGB", (W, H), sp.get("paper", IVORY))
    d = ImageDraw.Draw(img)

    def pt(vx, vy):
        return (vx * ppu, vy * ppu)

    for b in sp.get("bands", []):
        d.rounded_rectangle([pt(b["x"], b["y"]), pt(b["x"] + b["w"], b["y"] + b["h"])],
                            radius=int(1.2 * ppu), fill=b.get("fill", IVORY),
                            outline=b.get("stroke", "#D9CDAE"),
                            width=max(1, int(b.get("lw", 0.4) * ppu)))

    for e in sp.get("edges", []):
        p0, c, p2 = _edge_geom(sp, e)
        col = "#8A8578"
        lw = max(1, int(0.42 * ppu))
        if c:
            pts = [_bez(p0, c, p2, i / 60.0) for i in range(61)]
        else:
            pts = [p0, p2]
        pix = [pt(*p) for p in pts]
        if e.get("style") == "dashed":
            step = max(2, int(1.6 * ppu))
            for i in range(0, len(pix) - 1, step * 2):
                d.line([pix[i], pix[min(i + step, len(pix) - 1)]], fill=col, width=lw)
        else:
            d.line(pix, fill=col, width=lw)
        tri = _arrow(pts[-6] if c else p0, p2, 1.9)
        d.polygon([pt(*p) for p in tri], fill=col)
        if e.get("label"):
            fs = e.get("labelsize", 2.6) * ppu
            f = _pil_font("SourceSerif4-It", fs)
            mid = _bez(p0, c, p2, 0.5) if c else ((p0[0] + p2[0]) / 2, (p0[1] + p2[1]) / 2)
            anchor_pt = pt(mid[0], mid[1] + 3.4)
            bb = d.textbbox(anchor_pt, e["label"], font=f, anchor="mm")
            pad = max(2, int(0.9 * ppu))
            d.rectangle([bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad], fill=IVORY)
            d.text(anchor_pt, e["label"], font=f, fill=INK_SOFT, anchor="mm")

    for nd in sp.get("nodes", []):
        d.rounded_rectangle([pt(nd["x"], nd["y"]), pt(nd["x"] + nd["w"], nd["y"] + nd["h"])],
                            radius=int(1.6 * ppu), fill=nd.get("fill", IVORY),
                            outline=nd.get("stroke", "#1F3D2E"),
                            width=max(1, int(0.62 * ppu)))
        cx = nd["x"] + nd["w"] / 2.0
        f = _pil_font("SourceSans3-Semibold", nd.get("size", 3.1) * ppu)
        if nd.get("sub"):
            d.text(pt(cx, nd["y"] + nd["h"] * 0.36), nd["label"], font=f,
                   fill=CHARCOAL, anchor="mm")
            sf = _pil_font("SourceSerif4-It", nd.get("subsize", 2.5) * ppu)
            maxw = nd["w"] * ppu * 0.92
            words, lines, cur = nd["sub"].split(), [], ""
            for wd in words:
                trial = (cur + " " + wd).strip()
                if d.textlength(trial, font=sf) > maxw and cur:
                    lines.append(cur)
                    cur = wd
                else:
                    cur = trial
            if cur:
                lines.append(cur)
            lead = nd.get("subsize", 2.5) * ppu * 1.14
            y0 = nd["y"] + nd["h"] * 0.62
            for i, ln in enumerate(lines):
                d.text(pt(cx, y0 / 1 + i * lead / ppu), ln, font=sf, fill=INK_SOFT, anchor="mm")
        else:
            d.text(pt(cx, nd["y"] + nd["h"] * 0.5), nd["label"], font=f,
                   fill=CHARCOAL, anchor="mm")

    for lb in sp.get("labels", []):
        f = _pil_font(lb.get("font", "SourceSerif4-Regular"), lb.get("size", 2.8) * ppu)
        anchor = "mm" if lb.get("align") == "center" else "lm"
        d.text(pt(lb["x"], lb["y"]), lb["text"], font=f,
               fill=lb.get("color", CHARCOAL), anchor=anchor)

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.save(path, "PNG", optimize=True)
    return path
