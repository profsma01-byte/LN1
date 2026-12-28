#!/usr/bin/env python3
"""Generate generic, labelled schematic figures for textbook Chapters 1-2.

Style: clean technical schematics (not photographs, not to scale), programme
palette on white. Text is rendered from embedded Inter fonts so labels are
legible and accurate. Output PNGs are embedded by build_document.py.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(os.path.dirname(HERE), "assets", "fonts")
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "03_Comprehensive_Textbook", "figures")
os.makedirs(OUT, exist_ok=True)

NAVY = (20, 38, 63); GOLD = (201, 162, 75); GOLD_D = (154, 123, 36)
GREY = (90, 106, 124); LIGHT = (238, 242, 245); BLUE = (35, 92, 168)
RED = (180, 35, 24); BROWN = (146, 90, 32); INK = (33, 43, 54)


def font(name, size):
    files = {"bold": "Inter_700Bold.ttf", "xbold": "Inter_800ExtraBold.ttf",
             "reg": "Inter_400Regular.ttf", "med": "Inter_500Medium.ttf"}
    return ImageFont.truetype(os.path.join(FONTDIR, files[name]), size)


def centre(d, xy, text, fnt, fill=NAVY):
    x, y = xy
    w = d.textlength(text, font=fnt)
    d.text((x - w / 2, y), text, font=fnt, fill=fill)


def arrow(d, start, end, colour=GOLD_D, width=7):
    d.line([start, end], fill=colour, width=width)
    ex, ey = end; sx, sy = start
    import math
    ang = math.atan2(ey - sy, ex - sx)
    for da in (2.6, -2.6):
        d.line([end, (ex + 26 * math.cos(ang + da), ey + 26 * math.sin(ang + da))],
               fill=colour, width=width)


def save(img, name):
    path = os.path.join(OUT, name)
    img.save(path)
    print("FIGURE", path, img.size)


# ---------------------------------------------------------------- layouts --
def vehicle_layouts():
    W, H = 2400, 1800
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Generic vehicle layouts — top view (not to scale)", font("xbold", 52))
    panels = [
        ("Front engine — FWD", 70, 170), ("Front engine — RWD / AWD", 1240, 170),
        ("Mid engine", 70, 980), ("Rear engine", 1240, 980)]
    pw, ph = 1090, 660
    for title, x, y in panels:
        d.rounded_rectangle([x, y + 90, x + pw, y + 90 + ph], 60, outline=NAVY, width=8)
        # wheels
        for wx in (x + 60, x + pw - 140):
            for wy in (y + 70, y + 90 + ph - 120):
                d.rectangle([wx, wy, wx + 80, wy + 150], fill=(30, 30, 30))
        # cabin
        d.rounded_rectangle([x + pw * 0.36, y + 90 + 90, x + pw * 0.64, y + 90 + ph - 90],
                            30, fill=LIGHT, outline=GREY, width=4)
        centre(d, (x + pw * 0.50, y + 90 + 150), "CABIN", font("bold", 40), GREY)
        if "FWD" in title:
            d.rounded_rectangle([x + 70, y + 90 + 120, x + 330, y + 90 + ph - 120], 18,
                                fill=GOLD, outline=NAVY, width=4)
            centre(d, (x + 200, y + 90 + ph // 2 - 20), "ENGINE", font("bold", 38), NAVY)
            centre(d, (x + 200, y + 90 + ph // 2 + 34), "(transverse)", font("reg", 32), NAVY)
        elif "RWD" in title:
            d.rounded_rectangle([x + 70, y + 90 + 150, x + 330, y + 90 + ph - 150], 18,
                                fill=GOLD, outline=NAVY, width=4)
            centre(d, (x + 200, y + 90 + ph // 2 - 20), "ENGINE", font("bold", 38), NAVY)
            d.line([x + 330, y + 90 + ph // 2, x + pw - 160, y + 90 + ph // 2], fill=GREY, width=8)
            centre(d, (x + pw * 0.62, y + 90 + ph // 2 + 22), "propshaft", font("reg", 32), GREY)
            d.rectangle([x + pw - 230, y + 90 + ph // 2 - 42, x + pw - 90, y + 90 + ph // 2 + 42],
                        fill=NAVY)
        elif "Mid" in title:
            d.rounded_rectangle([x + pw * 0.68, y + 90 + 120, x + pw * 0.86, y + 90 + ph - 120], 18,
                                fill=GOLD, outline=NAVY, width=4)
            centre(d, (x + pw * 0.77, y + 90 + ph // 2 - 20), "ENGINE", font("bold", 38), NAVY)
        else:
            d.rounded_rectangle([x + pw - 330, y + 90 + 120, x + pw - 70, y + 90 + ph - 120], 18,
                                fill=GOLD, outline=NAVY, width=4)
            centre(d, (x + pw - 200, y + 90 + ph // 2 - 20), "ENGINE", font("bold", 38), NAVY)
        centre(d, (x + pw // 2, y + 18), title, font("bold", 46))
    save(img, "CH01_vehicle_layouts.png")


# -------------------------------------------------------------------- VIN --
def vin_structure():
    W, H = 2400, 920
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 40), "Vehicle Identification Number — 17-character structure (generic)", font("xbold", 50))
    x0, y0, cw, chh = 90, 210, 128, 190
    groups = [(0, 3, NAVY, "WMI — manufacturer"), (3, 9, BLUE, "VDS — vehicle description"),
              (9, 10, GOLD_D, "Year"), (10, 11, GOLD_D, "Plant"),
              (11, 17, NAVY, "Serial number")]
    fills = {0: NAVY, 1: BLUE, 2: GOLD, 3: GOLD, 4: (70, 86, 108)}
    for i in range(17):
        x = x0 + i * (cw + 6)
        col = NAVY if i < 3 else BLUE if i < 9 else GOLD if i < 11 else (70, 86, 108)
        d.rounded_rectangle([x, y0, x + cw, y0 + chh], 12, fill=col)
        centre(d, (x + cw // 2, y0 + 62), str(i + 1), font("xbold", 58), "white")
    ly = y0 + chh + 46
    for a, b, col, lab in groups:
        xa = x0 + a * (cw + 6); xb = x0 + b * (cw + 6) - 6
        d.line([xa, ly, xb, ly], fill=col, width=8)
        centre(d, ((xa + xb) // 2, ly + 20), lab, font("bold", 40), NAVY)
    centre(d, (W // 2, ly + 150),
           "Positions 1–3 identify the maker; 4–9 describe the vehicle; 10 is the model-year code;", font("reg", 40), INK)
    centre(d, (W // 2, ly + 210),
           "11 the assembly plant; 12–17 complete the individual serial. Always decode against manufacturer data.", font("reg", 40), INK)
    save(img, "CH01_vin_structure.png")


# -------------------------------------------------------------- four stroke --
def four_stroke():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Four-stroke petrol engine cycle — generic schematic", font("xbold", 52))
    stages = [
        ("1  INTAKE", "piston down", "inlet OPEN", "exhaust closed", "down", True, False, 460),
        ("2  COMPRESSION", "piston up", "both valves CLOSED", "mixture squeezed", "up", False, False, 150),
        ("3  POWER", "spark ignition", "both valves CLOSED", "burning gases push", "down", False, False, 470),
        ("4  EXHAUST", "piston up", "exhaust OPEN", "inlet closed", "up", False, True, 170)]
    cw = 560
    for idx, (name, sub, v1, v2, direction, inlet_open, exh_open, piston_y) in enumerate(stages):
        x = 60 + idx * (cw + 20)
        centre(d, (x + cw // 2, 150), name, font("xbold", 44))
        centre(d, (x + cw // 2, 214), sub, font("reg", 38), GREY)
        cx, cy = x + cw // 2, 330
        # cylinder walls
        d.line([cx - 150, cy, cx - 150, cy + 620], fill=NAVY, width=8)
        d.line([cx + 150, cy, cx + 150, cy + 620], fill=NAVY, width=8)
        d.line([cx - 150, cy + 620, cx + 150, cy + 620], fill=NAVY, width=8)
        # head + valves + spark
        d.rectangle([cx - 150, cy - 46, cx + 150, cy], fill=LIGHT, outline=NAVY, width=5)
        d.rectangle([cx - 96, cy - 4, cx - 30, cy + 34], fill=BLUE if inlet_open else GREY, outline=NAVY, width=4)
        d.rectangle([cx + 30, cy - 4, cx + 96, cy + 34], fill=BROWN if exh_open else GREY, outline=NAVY, width=4)
        d.rectangle([cx - 16, cy - 70, cx + 16, cy], fill=GOLD, outline=NAVY, width=4)
        # piston
        py = cy + piston_y
        d.rectangle([cx - 140, py, cx + 140, py + 84], fill=NAVY)
        d.rectangle([cx - 140, py + 14, cx + 140, py + 26], fill=GOLD)
        d.line([cx, py + 84, cx, py + 200], fill=GREY, width=8)
        # direction arrow beside piston
        ax = cx + 200
        if direction == "down":
            arrow(d, (ax, py - 90), (ax, py + 60), BLUE if idx == 0 else RED)
        else:
            arrow(d, (ax, py + 150), (ax, py - 10), GREY)
        if inlet_open:
            arrow(d, (cx - 63, cy - 72), (cx - 63, cy - 16), BLUE)
        if exh_open:
            arrow(d, (cx + 63, cy + 16), (cx + 63, cy - 72), BROWN)
        centre(d, (x + cw // 2, cy + 680), v1, font("bold", 38), NAVY)
        centre(d, (x + cw // 2, cy + 736), v2, font("reg", 38), GREY)
    save(img, "CH02_four_stroke.png")


# ------------------------------------------------------------- lubrication --
def lubrication():
    W, H = 2400, 1680
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Engine lubrication circuit — generic wet-sump schematic", font("xbold", 50))

    def box(x, y, w, h, title, sub, fill=LIGHT, tsize=42):
        d.rounded_rectangle([x, y, x + w, y + h], 26, fill=fill, outline=NAVY, width=6)
        centre(d, (x + w // 2, y + 24), title, font("bold", tsize))
        centre(d, (x + w // 2, y + 86), sub, font("reg", 36), GREY)

    box(80, 240, 520, 160, "Oil sump + pickup", "oil drawn from lowest point")
    box(760, 240, 520, 160, "Oil pump", "pressurises the oil")
    box(1440, 240, 520, 160, "Oil filter", "removes contaminants")
    box(1440, 540, 520, 160, "Main gallery", "distributes pressurised oil")
    arrow(d, (600, 320), (760, 320)); arrow(d, (1280, 320), (1440, 320))
    arrow(d, (1700, 400), (1700, 540))
    # distribution manifold from gallery to the three uses
    gx, gy = 1700, 700
    d.line([gx, gy, gx, 790], fill=GOLD_D, width=7)
    uses = [(80, "Crankshaft bearings", "main + big-end journals"),
            (860, "Camshaft and valves", "top-end journals and followers"),
            (1640, "Turbocharger (if fitted)", "high-speed bearing feed")]
    for ux, title, sub in uses:
        box(ux, 880, 680, 170, title, sub, tsize=40)
        ucx = ux + 340
        d.line([gx, 790, ucx, 790], fill=GOLD_D, width=7)
        arrow(d, (ucx, 790), (ucx, 880))
    # drain-back manifold
    d.line([420, 1050, 420, 1150], fill=GREY, width=7)
    d.line([1200, 1050, 1200, 1150], fill=GREY, width=7)
    d.line([1980, 1050, 1980, 1150], fill=GREY, width=7)
    d.line([420, 1150, 1980, 1150], fill=GREY, width=7)
    box(850, 1220, 700, 160, "Gravity drain-back", "oil returns to the sump by gravity")
    arrow(d, (1200, 1150), (1200, 1220))
    # return to sump along the left edge
    d.line([850, 1300, 40, 1300], fill=GREY, width=7)
    d.line([40, 1300, 40, 320], fill=GREY, width=7)
    arrow(d, (40, 320), (80, 320))
    centre(d, (W // 2, 1500),
           "Pressure feed to bearings; return by gravity. Oil grade and change interval: manufacturer specification only.", font("reg", 40), INK)
    save(img, "CH02_lubrication_circuit.png")

if __name__ == "__main__":
    vehicle_layouts(); vin_structure(); four_stroke(); lubrication()
