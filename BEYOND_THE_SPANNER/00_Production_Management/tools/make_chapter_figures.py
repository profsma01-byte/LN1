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



# ------------------------------------------------------------- CH03 circuit --
def circuit_ohms():
    W, H = 2400, 1300
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Simple series circuit and Ohm's law (generic schematic)", font("xbold", 50))
    x0, y0, x1, y1 = 420, 320, 1980, 1020
    # wires
    d.rectangle([x0, y0, x1, y0], fill=NAVY); d.rectangle([x0, y1, x1, y1], fill=NAVY)
    d.rectangle([x0, y0, x0, y1], fill=NAVY); d.rectangle([x1, y0, x1, y1], fill=NAVY)
    # battery on left side
    d.rectangle([x0 - 26, y0 + 250, x0 + 26, y0 + 330], fill=GOLD)
    d.rectangle([x0 - 60, y0 + 330, x0 + 60, y0 + 380], fill=NAVY)
    centre(d, (x0 - 190, y0 + 270), "BATTERY", font("bold", 40))
    centre(d, (x0 - 190, y0 + 320), "12 V source", font("reg", 36), GREY)
    centre(d, (x0 - 190, y0 + 385), "+        −", font("bold", 44))
    # switch top
    sx, sy = 980, y0
    d.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill="white", outline=NAVY, width=7)
    d.line([sx, sy, sx + 190, sy - 120], fill=NAVY, width=9)
    centre(d, (sx + 95, sy - 210), "SWITCH", font("bold", 40))
    # load (lamp) top right
    lx, ly = 1620, y0
    d.ellipse([lx - 95, ly - 95, lx + 95, ly + 95], outline=NAVY, width=8)
    d.line([lx - 62, ly - 62, lx + 62, ly + 62], fill=GOLD_D, width=9)
    d.line([lx - 62, ly + 62, lx + 62, ly - 62], fill=GOLD_D, width=9)
    centre(d, (lx, ly - 205), "LOAD", font("bold", 40))
    centre(d, (x1 + 150, y0 + 300), "GROUND", font("bold", 40))
    centre(d, (x1 + 150, y0 + 355), "return path", font("reg", 36), GREY)
    # current arrows
    arrow(d, (760, y0), (900, y0), BLUE)
    arrow(d, (1200, y0), (1470, y0), BLUE)
    arrow(d, (x1, 700), (x1, 860), BLUE)
    centre(d, (830, y0 - 95), "current I", font("bold", 38), BLUE)
    # ohm triangle bottom centre
    tx, ty = 1200, 760
    d.polygon([(tx, ty - 130), (tx - 180, ty + 180), (tx + 180, ty + 180)], outline=NAVY, width=8)
    d.line([tx - 180, ty + 25, tx + 180, ty + 25], fill=NAVY, width=7)
    centre(d, (tx, ty - 95), "V", font("xbold", 64))
    centre(d, (tx - 88, ty + 75), "I", font("xbold", 58), BLUE)
    centre(d, (tx + 88, ty + 75), "R", font("xbold", 58), GOLD_D)
    centre(d, (tx, y1 + 78), "V = I × R        P = V × I", font("bold", 44))
    save(img, "CH03_circuit_ohms.png")


def wiring_symbols():
    W, H = 2400, 1350
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Wiring diagram symbols — generic (always confirm to manufacturer legend)", font("xbold", 46))
    syms = ["battery", "fuse", "relay coil", "relay contacts", "switch", "lamp",
            "motor", "ground", "connector", "resistor", "diode", "spliced joint"]
    cols, cw, rh = 4, 560, 330
    for i, name in enumerate(syms):
        x = 80 + (i % cols) * (cw + 20); y = 180 + (i // cols) * (rh + 30)
        d.rounded_rectangle([x, y, x + cw, y + rh], 22, outline=NAVY, width=5, fill=(250, 251, 252))
        cx, cy = x + cw // 2, y + 120
        if name == "battery":
            d.rectangle([cx - 90, cy - 12, cx + 90, cy + 12], fill=NAVY)
            d.rectangle([cx - 30, cy + 22, cx + 30, cy + 52], fill=GOLD)
            centre(d, (cx, cy - 78), "+", font("xbold", 44)); centre(d, (cx, cy + 62), "−", font("xbold", 44))
        elif name == "fuse":
            d.rectangle([cx - 110, cy - 42, cx + 110, cy + 42], outline=NAVY, width=7)
            d.line([cx - 160, cy, cx - 110, cy], fill=NAVY, width=7); d.line([cx + 110, cy, cx + 160, cy], fill=NAVY, width=7)
            centre(d, (cx, cy - 16), "FUSE", font("bold", 36))
        elif name == "relay coil":
            d.ellipse([cx - 70, cy - 70, cx + 70, cy + 70], outline=NAVY, width=7)
            d.line([cx, cy - 115, cx, cy - 70], fill=NAVY, width=6); d.line([cx, cy + 70, cx, cy + 115], fill=NAVY, width=6)
            centre(d, (cx, cy - 26), "COIL", font("bold", 36))
        elif name == "relay contacts":
            d.line([cx - 150, cy + 30, cx - 30, cy + 30], fill=NAVY, width=8)
            d.line([cx - 30, cy + 30, cx + 120, cy - 60], fill=NAVY, width=8)
            d.ellipse([cx + 140, cy - 52, cx + 176, cy - 16], fill=NAVY)
            d.line([cx + 158, cy - 52, cx + 158, cy - 110], fill=NAVY, width=6)
        elif name == "switch":
            d.ellipse([cx - 130, cy, cx - 104, cy + 26], fill=NAVY)
            d.line([cx - 117, cy + 8, cx + 110, cy - 80], fill=NAVY, width=9)
            d.ellipse([cx + 104, cy - 76, cx + 130, cy - 50], outline=NAVY, width=6)
        elif name == "lamp":
            d.ellipse([cx - 75, cy - 75, cx + 75, cy + 75], outline=NAVY, width=7)
            d.line([cx - 48, cy - 48, cx + 48, cy + 48], fill=GOLD_D, width=8)
            d.line([cx - 48, cy + 48, cx + 48, cy - 48], fill=GOLD_D, width=8)
        elif name == "motor":
            d.ellipse([cx - 80, cy - 80, cx + 80, cy + 80], outline=NAVY, width=7)
            centre(d, (cx, cy - 28), "M", font("xbold", 64))
        elif name == "ground":
            d.line([cx, cy - 90, cx, cy + 30], fill=NAVY, width=7)
            for k, wd in enumerate((180, 120, 60)):
                d.line([cx - wd // 2, cy + 30 + k * 32, cx + wd // 2, cy + 30 + k * 32], fill=NAVY, width=7)
        elif name == "connector":
            d.rectangle([cx - 150, cy - 45, cx + 150, cy + 45], outline=NAVY, width=7)
            for k in range(-1, 2):
                d.line([cx + k * 80, cy - 45, cx + k * 80, cy + 45], fill=NAVY, width=5)
        elif name == "resistor":
            d.line([cx - 170, cy, cx - 110, cy], fill=NAVY, width=7); d.line([cx + 110, cy, cx + 170, cy], fill=NAVY, width=7)
            pts = [(cx - 110, cy), (cx - 70, cy - 45), (cx - 25, cy + 45), (cx + 20, cy - 45), (cx + 65, cy + 45), (cx + 110, cy)]
            d.line(pts, fill=GOLD_D, width=8)
        elif name == "diode":
            d.line([cx - 170, cy, cx - 40, cy], fill=NAVY, width=7); d.line([cx + 40, cy, cx + 170, cy], fill=NAVY, width=7)
            d.polygon([(cx - 40, cy - 70), (cx - 40, cy + 70), (cx + 55, cy)], outline=NAVY, width=7)
            d.line([cx + 55, cy - 70, cx + 55, cy + 70], fill=NAVY, width=8)
        else:
            d.ellipse([cx - 42, cy - 42, cx + 42, cy + 42], fill=NAVY)
            d.line([cx - 170, cy, cx - 42, cy], fill=NAVY, width=7); d.line([cx + 42, cy, cx + 170, cy], fill=NAVY, width=7)
            centre(d, (cx, cy + 78), "splice", font("bold", 34), GREY)
        centre(d, (cx, y + rh - 62), name.title(), font("bold", 40))
    save(img, "CH03_wiring_symbols.png")


# ------------------------------------------------------- CH04 workflow ------
def diagnostic_workflow():
    W, H = 1700, 2350
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Systematic diagnostic workflow (generic)", font("xbold", 50))
    steps = [
        ("1  RECORD the complaint", "customer words + conditions (speed, load, hot/cold)"),
        ("2  IDENTIFY the vehicle", "VIN, engine code, service history"),
        ("3  INSPECT before testing", "visual, fluids, damage, previous work evidence"),
        ("4  RETRIEVE codes + freeze frame", "record everything BEFORE clearing anything"),
        ("5  FORM hypotheses from data", "live data, trims, counters — rank causes"),
        ("6  TEST to discriminate", "one measured test per hypothesis, in safe conditions"),
        ("7  REPAIR or REFER", "authorised work only; specified parts and procedures"),
        ("8  VERIFY the repair", "reproduce original conditions; recheck codes and monitors"),
    ]
    x, w, h, gap, y = 250, 1200, 190, 70, 170
    for i, (t1, t2) in enumerate(steps):
        fill = (250, 247, 239) if i in (3, 4) else LIGHT
        d.rounded_rectangle([x, y, x + w, y + h], 26, fill=fill, outline=NAVY, width=6)
        centre(d, (x + w // 2, y + 30), t1, font("bold", 44))
        centre(d, (x + w // 2, y + 100), t2, font("reg", 36), GREY)
        if i < len(steps) - 1:
            arrow(d, (x + w // 2, y + h + 4), (x + w // 2, y + h + gap - 8))
        y += h + gap
    centre(d, (W // 2, y + 16), "Never clear codes before recording. Never replace a part the data has not indicted.", font("bold", 38), RED)
    save(img, "CH04_diagnostic_workflow.png")


def scanner_screen():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Example scan-tool screen — SIMULATED data for training", font("xbold", 48))
    x, y, w, h = 420, 190, 1560, 1060
    d.rounded_rectangle([x, y, x + w, y + h], 40, fill=(16, 24, 38), outline=NAVY, width=8)
    centre(d, (x + w // 2, y + 34), "DIAGNOSTIC SESSION — EXAMPLE VEHICLE (SIMULATED)", font("bold", 40), (199, 206, 218))
    rows = [
        ("Stored DTC", "P0171  System Too Lean (Bank 1)", GOLD),
        ("Freeze frame", "RPM 2,100 · Load 28% · ECT 87 °C · Vehicle speed 64 km/h", "white"),
        ("Live data", "MAF 18.2 g/s · MAP 58 kPa · STFT +14% · LTFT +9%", "white"),
        ("Fuel trim total", "+23%  (ECU adding fuel beyond base calculation)", (255, 190, 120)),
        ("Readiness", "MISFIRE ✓   FUEL SYS ✓   CATALYST —   EVAP —   O2 SENS ✓", "white"),
        ("Pending codes", "none recorded in this example", "white"),
    ]
    ry = y + 150
    for lab, val, col in rows:
        d.text((x + 60, ry), lab, font=font("bold", 38), fill=(160, 175, 196))
        d.text((x + 60, ry + 52), val, font=font("med", 42), fill=col)
        ry += 140
    centre(d, (W // 2, y + h + 46),
           "Example values only — not a specification. Interpret with service information for the exact vehicle.", font("reg", 38), GREY)
    save(img, "CH04_scanner_screen.png")

def _box(d, x, y, w, h, title, sub=None, tsize=40, ssize=32):
    d.rounded_rectangle([x, y, x + w, y + h], 36, fill="white", outline=NAVY, width=7)
    if sub:
        centre(d, (x + w // 2, y + h // 2 - 52), title, font("bold", tsize))
        centre(d, (x + w // 2, y + h // 2 + 12), sub, font("reg", ssize), GREY)
    else:
        centre(d, (x + w // 2, y + h // 2 - 24), title, font("bold", tsize))


def _dash(d, p1, p2, colour=GREY, width=5, step=26, gap=18):
    import math
    x1, y1 = p1; x2, y2 = p2
    L = math.hypot(x2 - x1, y2 - y1)
    if L == 0:
        return
    ux, uy = (x2 - x1) / L, (y2 - y1) / L
    t = 0
    while t < L:
        t2 = min(t + step, L)
        d.line([(x1 + ux * t, y1 + uy * t), (x1 + ux * t2, y1 + uy * t2)], fill=colour, width=width)
        t = t2 + gap


GL = (255, 240, 200)  # light gold fill


def fuel_system():
    W, H = 2400, 1700
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Electronic fuel injection — generic port-injection layout (not to scale)", font("xbold", 50))
    # fuel lane
    _box(d, 60, 245, 400, 170, "FUEL TANK", "in-tank pump (typical)")
    _box(d, 580, 245, 340, 170, "FUEL FILTER")
    d.rounded_rectangle([1040, 285, 2260, 375], 30, fill=GL, outline=NAVY, width=7)
    centre(d, (1650, 306), "FUEL RAIL — pressurized fuel to every injector", font("bold", 36))
    arrow(d, (460, 330), (575, 330), GOLD_D)
    arrow(d, (920, 330), (1035, 330), GOLD_D)
    # regulator symbol on rail end + dashed return line
    d.ellipse([2135, 285, 2225, 375], fill="white", outline=NAVY, width=7)
    centre(d, (2180, 218), "pressure regulator", font("bold", 34))
    _dash(d, (2180, 375), (2180, 760))
    _dash(d, (2180, 760), (150, 760))
    _dash(d, (150, 760), (150, 418))
    centre(d, (1000, 706), "return to tank — return-type systems only", font("reg", 32), GREY)
    # injectors + spray cones
    for cx in (1200, 1480, 1760, 2040):
        d.rounded_rectangle([cx - 85, 415, cx + 85, 555], 24, fill="white", outline=NAVY, width=6)
        centre(d, (cx, 438), "FUEL", font("bold", 30))
        centre(d, (cx, 476), "INJECTOR", font("bold", 28))
        d.polygon([(cx - 95, 690), (cx + 95, 690), (cx, 555)], fill=GL, outline=GOLD_D, width=4)
    # air lane
    _box(d, 60, 860, 400, 170, "AIR FILTER")
    _box(d, 580, 860, 340, 170, "MAF SENSOR", "measures air mass")
    _box(d, 1040, 860, 400, 170, "THROTTLE BODY", "controls air flow")
    d.rounded_rectangle([1560, 860, 2340, 1030], 36, fill="white", outline=NAVY, width=7)
    centre(d, (1950, 908), "INTAKE MANIFOLD", font("bold", 40))
    centre(d, (1950, 972), "injectors spray here, upstream of intake valves", font("reg", 28), GREY)
    arrow(d, (460, 945), (575, 945), BLUE)
    arrow(d, (920, 945), (1035, 945), BLUE)
    arrow(d, (1440, 945), (1555, 945), BLUE)
    arrow(d, (1950, 1035), (1950, 1155), BLUE)
    _box(d, 1560, 1160, 780, 200, "CYLINDERS", "air + fuel + spark burn here")
    # ECU + dashed control lines
    _dash(d, (1060, 1310), (1150, 1310)); _dash(d, (1150, 1310), (1150, 1033))
    _dash(d, (900, 1420), (900, 1482)); _dash(d, (900, 1482), (1500, 1482)); _dash(d, (1500, 1482), (1500, 560))
    d.rounded_rectangle([60, 1200, 1060, 1420], 36, fill="white", outline=NAVY, width=7)
    centre(d, (560, 1252), "ECU — ENGINE COMPUTER", font("bold", 40))
    centre(d, (560, 1324), "calculates injector pulse width from air measurement", font("reg", 32), GREY)
    centre(d, (560, 1376), "drives throttle actuator and pump relay (types vary)", font("reg", 32), GREY)
    centre(d, (1200, 1552),
           "Generic port-injection layout. Direct-injection systems differ (injectors in the cylinder, much higher pressure).",
           font("reg", 36), GREY)
    save(img, "CH05_fuel_system.png")


def injector_pulse():
    W, H = 2400, 1450
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Injector pulse width — fuel is metered by opening time", font("xbold", 50))

    def wave(base_y, top_y, width):
        pts = [(500, base_y)]
        for sx in (560, 1180, 1800):
            pts += [(sx, base_y), (sx, top_y), (sx + width, top_y), (sx + width, base_y)]
        pts.append((2320, base_y))
        d.line(pts, fill=NAVY, width=8)

    def bracket(x1, x2, y, label_y, text):
        d.line([(x1, y), (x2, y)], fill=GOLD_D, width=6)
        d.line([(x1, y - 18), (x1, y + 18)], fill=GOLD_D, width=6)
        d.line([(x2, y - 18), (x2, y + 18)], fill=GOLD_D, width=6)
        centre(d, ((x1 + x2) // 2, label_y), text, font("bold", 38), GOLD_D)

    d.text((60, 300), "IDLE / LIGHT LOAD", font=font("bold", 40), fill=NAVY)
    d.text((60, 356), "(example pulse: a few ms)", font=font("reg", 34), fill=GREY)
    wave(560, 300, 160)
    bracket(560, 720, 215, 140, "short pulse — small fuel quantity")
    d.text((60, 830), "HIGH LOAD / FULL POWER", font=font("bold", 40), fill=NAVY)
    d.text((60, 886), "(example pulse: many ms)", font=font("reg", 34), fill=GREY)
    wave(1090, 830, 440)
    bracket(560, 1000, 715, 640, "long pulse — large fuel quantity")
    d.text((60, 1240), "Pulse width (opening time) sets the fuel quantity per cycle. Duty cycle = pulse time / cycle time (Worked Example 5.1).", font=font("reg", 36), fill=GREY)
    d.text((60, 1310), "Pulse times shown are teaching examples only — actual values are engine- and condition-specific.", font=font("reg", 36), fill=GREY)
    save(img, "CH05_injector_pulse.png")


def gearbox_schematic():
    W, H = 2400, 1680
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Manual gearbox principle — generic constant-mesh schematic (not to scale)", font("xbold", 50))
    d.line([(380, 470), (2230, 470)], fill=NAVY, width=8)      # input shaft
    d.line([(560, 890), (2230, 890)], fill=NAVY, width=8)      # countershaft
    _box(d, 60, 330, 320, 280, "ENGINE")
    d.rounded_rectangle([430, 390, 500, 550], 24, fill=GL, outline=NAVY, width=7)
    centre(d, (465, 318), "CLUTCH", font("bold", 36))
    pairs = [(850, 90, 330, True, "1st gear pair", "small to large: torque multiplied"),
             (1450, 160, 260, False, "2nd gear pair", "medium pair"),
             (1980, 210, 210, False, "3rd gear pair", "equal gears: direct drive")]
    for cx, rt, rb, sel, lab, sub in pairs:
        col = GOLD_D if sel else NAVY
        fill = GL if sel else "white"
        wd = 10 if sel else 7
        d.ellipse([cx - rt, 470 - rt, cx + rt, 470 + rt], fill=fill, outline=col, width=wd)
        d.ellipse([cx - rb, 890 - rb, cx + rb, 890 + rb], fill=fill, outline=col, width=wd)
        d.ellipse([cx - 18, 452, cx + 18, 488], fill=col)
        d.ellipse([cx - 18, 872, cx + 18, 908], fill=col)
    for cx, rt, rb, sel, lab, sub in pairs:
        centre(d, (cx, 150 if sel else 190), lab, font("bold", 40), GOLD_D if sel else NAVY)
    centre(d, (850, 1252), "small to large: torque multiplied", font("reg", 34), GREY)
    centre(d, (1450, 1192), "medium pair", font("reg", 34), GREY)
    centre(d, (1980, 1142), "equal gears: direct drive", font("reg", 34), GREY)
    d.line([(500, 470), (850, 470)], fill=GOLD_D, width=10)
    arrow(d, (850, 470), (850, 884), GOLD_D, 9)
    d.line([(850, 890), (1980, 890)], fill=GOLD_D, width=9)
    d.text((900, 640), "power flow", font=font("bold", 34), fill=GOLD_D)
    centre(d, (1200, 1352), "Input shaft (top) is driven by the engine through the clutch; the countershaft (below) carries the larger gears.", font("reg", 36), GREY)
    centre(d, (1200, 1410), "One pair at a time drives the output shaft, which is coaxial with the input shaft and leaves to the right.", font("reg", 36), GREY)
    centre(d, (1200, 1468), "Reverse uses an extra idler gear (omitted). Layouts differ: FWD transaxles combine gearbox and final drive.", font("reg", 36), GREY)
    save(img, "CH06_gearbox_schematic.png")


def gear_ratios():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Gear ratios — torque multiplication by gear (illustrative example ratios)", font("xbold", 48))
    X0, SCALE = 460, 416.7
    _dash(d, (877, 265), (877, 1085))
    centre(d, (877, 192), "1.00 : 1", font("bold", 36), GREY)
    rows = [("1st gear", 3.60, NAVY, "white", "starting gear — greatest torque multiplication, lowest road speed"),
            ("2nd gear", 2.10, NAVY, "white", "acceleration gear"),
            ("3rd gear", 1.40, NAVY, "white", "mid-range gear"),
            ("4th gear", 1.00, GOLD, NAVY, "direct drive"),
            ("5th gear", 0.80, BLUE, None, "overdrive — output faster than input"),
            ("Reverse", 3.20, (110, 122, 140), "white", "reverse — opposite direction (idler gears)")]
    y = 300
    for name, ratio, colr, tcol, desc in rows:
        w = int(ratio * SCALE)
        d.rounded_rectangle([X0, y, X0 + w, y + 74], 18, fill=colr)
        f = font("bold", 40)
        d.text((400 - d.textlength(name, font=f), y + 14), name, font=f, fill=NAVY)
        d.text((X0 + w + 24, y + 14), f"{ratio:.2f} : 1", font=f, fill=NAVY)
        fd = font("reg", 34)
        if tcol is not None:
            d.text((X0 + w - 24 - d.textlength(desc, font=fd), y + 20), desc, font=fd, fill=tcol)
        else:
            d.text((X0 + w + 24 + d.textlength(f"{ratio:.2f} : 1", font=f) + 56, y + 18), desc, font=fd, fill=GREY)
        y += 130
    d.line([(60, y + 10), (2340, y + 10)], fill=GREY, width=4)
    y += 55
    w = int(3.90 * SCALE)
    d.rounded_rectangle([X0, y, X0 + w, y + 74], 18, fill=(150, 162, 178))
    f = font("bold", 40)
    d.text((400 - d.textlength("Final drive", font=f), y + 14), "Final drive", font=f, fill=NAVY)
    d.text((X0 + w + 24, y + 14), "3.90 : 1", font=f, fill=NAVY)
    fd = font("reg", 34)
    desc = "applies in every forward gear"
    d.text((X0 + w - 24 - d.textlength(desc, font=fd), y + 20), desc, font=fd, fill="white")
    d.text((60, y + 135), "Overall ratio = gear ratio x final-drive ratio (1st gear: 3.60 x 3.90 = approx. 14.0 : 1 — see Worked Example 6.1).", font=font("reg", 36), fill=GREY)
    d.text((60, y + 200), "Example ratios for teaching only — every transmission differs. Never use these values for service.", font=font("reg", 36), fill=GREY)
    save(img, "CH06_gear_ratios.png")


ORANGE = (214, 96, 24)


def brake_system():
    W, H = 2400, 1600
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Brake hydraulics — generic layout (not to scale)", font("xbold", 50))
    _box(d, 60, 300, 340, 220, "BRAKE PEDAL", "driver effort")
    _box(d, 480, 270, 560, 280, "BOOSTER + MASTER CYLINDER", "pressurizes the circuits", tsize=31)
    _box(d, 560, 140, 380, 95, "FLUID RESERVOIR", tsize=32)
    d.text((970, 168), "hygroscopic fluid: keep sealed, level per manual", font=font("reg", 30), fill=GREY)
    arrow(d, (400, 410), (475, 410), GOLD_D)
    _box(d, 1160, 320, 420, 200, "ABS MODULATOR", "wheel pressure control")
    arrow(d, (1040, 410), (1155, 410), GOLD_D)
    arrow(d, (1580, 410), (1810, 410), GOLD_D)
    d.line([(1700, 230), (1700, 1210)], fill=NAVY, width=8)
    for i, (t1, t2) in enumerate([("FRONT LEFT", "disc brake caliper"),
                                   ("FRONT RIGHT", "disc brake caliper"),
                                   ("REAR LEFT", "disc or drum brake"),
                                   ("REAR RIGHT", "disc or drum brake")]):
        y = 250 + i * 270
        arrow(d, (1700, y + 75), (1825, y + 75), GOLD_D)
        d.rounded_rectangle([1830, y, 2310, y + 150], 30, fill="white", outline=NAVY, width=7)
        centre(d, (2070, y + 28), t1, font("bold", 38))
        centre(d, (2070, y + 82), t2, font("reg", 32), GREY)
    centre(d, (1200, 1416), "Split hydraulic circuits (diagonal or front/rear splits vary) preserve braking if one circuit fails.", font("reg", 36), GREY)
    centre(d, (1200, 1474), "ABS, brake-force distribution and stability systems modulate pressure — generic schematic only.", font("reg", 36), GREY)
    save(img, "CH07_brake_system.png")


def strut_suspension():
    W, H = 2400, 1600
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "MacPherson strut suspension and rack steering — generic schematic (side view)", font("xbold", 48))
    # ground
    d.line([(260, 1380), (2340, 1380)], fill=NAVY, width=10)
    d.text((2080, 1400), "road surface", font=font("reg", 32), fill=GREY)
    # wheel
    d.ellipse([1420, 720, 2080, 1380], fill="white", outline=NAVY, width=10)
    d.ellipse([1580, 880, 1920, 1220], fill=LIGHT, outline=NAVY, width=7)
    d.ellipse([1715, 1015, 1785, 1085], fill=NAVY)
    # strut + damper
    d.line([(1750, 300), (1750, 1000)], fill=NAVY, width=26)
    d.line([(1750, 300), (1750, 470)], fill=GREY, width=12)
    _box(d, 1610, 215, 280, 85, "TOP MOUNT", tsize=30)
    # coil spring zigzag
    pts = []
    y = 490
    x_left, x_right = 1570, 1930
    pts.append((x_left, y))
    while y < 900:
        pts.append((x_right, y + 21)); pts.append((x_left, y + 42))
        y += 42
    d.line(pts, fill=GOLD_D, width=7)
    # lower control arm + chassis pivot
    d.line([(1720, 1140), (1180, 1180)], fill=NAVY, width=22)
    d.ellipse([1680, 1005, 1760, 1085], fill=GL, outline=NAVY, width=7)
    _box(d, 940, 1115, 240, 130, "CHASSIS", tsize=32)
    d.text((1020, 1262), "to vehicle body", font=font("reg", 30), fill=GREY)
    # steering rack + tie rod
    _box(d, 660, 860, 440, 150, "STEERING RACK", "pinion from column")
    d.line([(1100, 935), (1700, 1060)], fill=BLUE, width=14)
    d.text((1330, 900), "tie rod", font=font("bold", 34), fill=BLUE)
    d.text((760, 780), "steering column to driver", font=font("reg", 32), fill=GREY)
    # labels
    def lab(x, y, text, tx, ty):
        centre(d, (x, y), text, font("bold", 36), NAVY)
        d.line([(x + 190, y + 30), (tx, ty)], fill=GREY, width=5)
    lab(1240, 600, "coil spring", 1600, 640)
    lab(1220, 740, "damper in strut", 1660, 780)
    centre(d, (1400, 1320), "lower control arm", font("bold", 36), NAVY)
    d.line([(1460, 1290), (1500, 1190)], fill=GREY, width=5)
    centre(d, (1200, 1492), "Generic MacPherson layout; wishbone, multi-link and solid-axle systems differ — use vehicle information.", font("reg", 36), GREY)
    save(img, "CH07_strut_suspension.png")


def powertrain_topology():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Hybrid and electric powertrain topologies — generic block diagrams", font("xbold", 48))
    panels = [(60, "SERIES HYBRID"), (830, "PARALLEL HYBRID"), (1600, "BATTERY ELECTRIC")]
    for x, t in panels:
        d.rounded_rectangle([x, 170, x + 740, 1245], 36, outline=NAVY, width=7)
        centre(d, (x + 370, 215), t, font("bold", 42))
    # Panel A: series
    cx = 430
    for y, t1, t2 in [(330, "ENGINE", "fuel only"), (530, "GENERATOR", "makes electricity"),
                      (730, "BATTERY + INVERTER", "buffers energy"), (930, "MOTOR + WHEELS", "electric drive only")]:
        _box(d, cx - 260, y, 520, 120, t1, t2, tsize=34, ssize=28)
    for y in (450, 650, 850):
        arrow(d, (cx, y), (cx, y + 78), GOLD_D)
    centre(d, (cx, 1085), "no mechanical engine-to-wheel path", font("reg", 30), GREY)
    # Panel B: parallel
    bx = 830
    _box(d, bx + 45, 330, 310, 120, "ENGINE", "fuel", tsize=32, ssize=26)
    _box(d, bx + 385, 330, 310, 120, "MOTOR", "electric", tsize=32, ssize=26)
    arrow(d, (bx + 200, 450), (bx + 290, 548), GOLD_D)
    arrow(d, (bx + 540, 450), (bx + 450, 548), GOLD_D)
    _box(d, bx + 130, 555, 480, 120, "GEARBOX", "shares output", tsize=34, ssize=28)
    arrow(d, (bx + 370, 675), (bx + 370, 728), GOLD_D)
    _box(d, bx + 130, 735, 480, 120, "WHEELS", None, tsize=34)
    _box(d, bx + 375, 960, 320, 120, "BATTERY", "feeds motor", tsize=32, ssize=26)
    _dash(d, (bx + 635, 960), (bx + 635, 452))
    centre(d, (bx + 370, 1085), "engine and motor can both drive", font("reg", 30), GREY)
    # Panel C: BEV
    cx = 1970
    for y, t1, t2, edge in [(330, "CHARGE PORT", "from grid supply", NAVY),
                            (520, "HV BATTERY", "traction energy store", ORANGE),
                            (710, "INVERTER", "DC to AC", NAVY),
                            (900, "MOTOR + REDUCTION", "fixed single-speed gear", NAVY),
                            (1090, "WHEELS", None, NAVY)]:
        d.rounded_rectangle([cx - 270, y, cx + 270, y + 105], 28, fill="white", outline=edge, width=10 if edge is ORANGE else 7)
        centre(d, (cx, y + 14), t1, font("bold", 34))
        if t2:
            centre(d, (cx, y + 62), t2, font("reg", 28), GREY)
    for y in (435, 625, 815, 1005):
        arrow(d, (cx, y), (cx, y + 78), GOLD_D)
    # captions
    centre(d, (1200, 1312), "Generic teaching diagrams — real systems blend modes (power-split hubs, plug-in operating strategies).", font("reg", 34), GREY)
    centre(d, (1200, 1370), "Exact architecture and voltages are manufacturer-specific. HV work: trained, authorized personnel only.", font("reg", 34), GREY)
    save(img, "CH08_powertrain_topology.png")


def ev_energy_flow():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Battery-electric energy flow — generic diagram (not a service procedure)", font("xbold", 48))
    # HV boundary
    d.rounded_rectangle([470, 175, 2380, 905], 36, outline=RED, width=6)
    d.text((520, 205), "HIGH-VOLTAGE ZONE (generic term): hundreds of volts — potentially lethal", font=font("bold", 30), fill=RED)
    centre(d, (1450, 295), "high-voltage cables (orange identification, generic convention)", font("bold", 32), ORANGE)
    boxes = [(60, 360, "CHARGE PORT", "grid charging", NAVY, 7),
             (520, 360, "HV BATTERY", "traction store", ORANGE, 10),
             (980, 360, "INVERTER", "DC to AC", NAVY, 7),
             (1440, 360, "MOTOR", "drives wheels", NAVY, 7),
             (1900, 340, "REDUCTION GEAR", "single-speed + wheels", NAVY, 7)]
    for x, w, t1, t2, edge, wd in boxes:
        d.rounded_rectangle([x, 395, x + w, 565], 30, fill="white", outline=edge, width=wd)
        centre(d, (x + w // 2, 438), t1, font("bold", 34))
        centre(d, (x + w // 2, 490), t2, font("reg", 28), GREY)
    arrow(d, (420, 480), (515, 480), GOLD_D)
    arrow(d, (880, 480), (975, 480), GOLD_D)
    arrow(d, (1340, 480), (1435, 480), GOLD_D)
    arrow(d, (1800, 480), (1895, 480), GOLD_D)
    # regenerative braking return path
    _dash(d, (1620, 570), (1620, 815), BLUE, 6)
    _dash(d, (1620, 815), (700, 815), BLUE, 6)
    _dash(d, (700, 815), (700, 575), BLUE, 6)
    arrow(d, (760, 815), (705, 815), BLUE, 5)
    centre(d, (1160, 852), "regenerative braking returns energy to the battery", font("bold", 32), BLUE)
    # 12V auxiliary
    _box(d, 60, 950, 520, 170, "12 V AUXILIARY BATTERY", "powers contactors & controls", tsize=33)
    _dash(d, (320, 950), (320, 660)); d.line([(320, 660), (518, 660)], fill=GREY, width=5)
    centre(d, (1200, 1342), "Orange cable identification is a teaching convention — always confirm identification on the exact vehicle.", font("reg", 34), GREY)
    centre(d, (1200, 1400), "Regenerative braking blends with friction brakes (Chapter 7); this diagram shows energy flow, never service steps.", font("reg", 34), GREY)
    save(img, "CH08_ev_energy_flow.png")


def sensor_ecu_loop():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Closed-loop engine control — sensors, ECU and actuators (generic)", font("xbold", 48))
    sensors = ["COOLANT TEMP (NTC)", "MANIFOLD PRESSURE", "CRANK SPEED (Hall)", "THROTTLE POSITION"]
    actuators = ["INJECTORS", "IGNITION COILS", "ELECTRONIC THROTTLE", "COOLING FAN / RELAYS"]
    for i, t in enumerate(sensors):
        y = 300 + i * 170
        _box(d, 60, y, 430, 130, t, None, tsize=32)
        arrow(d, (490, y + 65), (755, y + 65), GOLD_D)
    for i, t in enumerate(actuators):
        y = 300 + i * 170
        _box(d, 1830, y, 510, 130, t, None, tsize=32)
        arrow(d, (1645, y + 65), (1825, y + 65), GOLD_D)
    d.rounded_rectangle([760, 300, 1640, 940], 40, fill=LIGHT, outline=NAVY, width=10)
    centre(d, (1200, 350), "ECU", font("xbold", 64))
    centre(d, (1200, 480), "signal conditioning", font("bold", 38))
    centre(d, (1200, 540), "divider / filtering / analog-to-digital", font("reg", 34), GREY)
    centre(d, (1200, 650), "microcontroller + memory", font("bold", 38))
    centre(d, (1200, 710), "strategies, fuel & spark calculations", font("reg", 34), GREY)
    centre(d, (1200, 820), "output drivers", font("bold", 38))
    centre(d, (1200, 880), "PWM / switched stages to actuators", font("reg", 34), GREY)
    _dash(d, (2085, 945), (2085, 1150), GREY, 6)
    _dash(d, (2085, 1150), (275, 1150), GREY, 6)
    _dash(d, (275, 1150), (275, 945), GREY, 6)
    arrow(d, (275, 990), (275, 945), GREY, 5)
    centre(d, (1200, 1198), "engine responds — sensors report the result (feedback)", font("bold", 34), GREY)
    centre(d, (1200, 1340), "Generic architecture — exact sensors, references and strategies are manufacturer-specific.", font("reg", 36), GREY)
    save(img, "CH09_sensor_ecu_loop.png")


def can_network():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "CAN bus — generic network topology (broadcast messages)", font("xbold", 48))
    nodes = [(420, "ENGINE ECU", "engine control"), (860, "ABS / ESC", "brakes & stability"),
             (1300, "INSTRUMENT CLUSTER", "driver information"), (1740, "DIAGNOSTIC LINK", "scan tool access")]
    for x, t1, t2 in nodes:
        w = 380 if t1 == "DIAGNOSTIC LINK" else 340
        _box(d, x, 180, w, 170, t1, t2, tsize=(26 if len(t1) > 16 else 32), ssize=27)
        d.line([(x + w // 2, 350), (x + w // 2, 520)], fill=NAVY, width=8)
        d.ellipse([x + w // 2 - 14, 506, x + w // 2 + 14, 534], fill=NAVY)
    _box(d, 120, 470, 240, 175, "TERMINATION", "120 ohm", tsize=30, ssize=27)
    _box(d, 2040, 470, 240, 175, "TERMINATION", "120 ohm", tsize=30, ssize=27)
    d.line([(360, 520), (2040, 520)], fill=BLUE, width=9)
    d.line([(360, 580), (2040, 580)], fill=NAVY, width=9)
    d.text((640, 472), "CAN_H", font=font("bold", 34), fill=BLUE)
    d.text((640, 594), "CAN_L", font=font("bold", 34), fill=NAVY)
    centre(d, (1200, 800), "Every node broadcasts identified messages; all others listen and accept only theirs.", font("reg", 36), GREY)
    centre(d, (1200, 860), "A damaged pair or missing termination corrupts the whole segment (generic concept).", font("reg", 36), GREY)
    centre(d, (1200, 1240), "Exact topology, speeds and termination are vehicle-specific — diagnose by manufacturer network tests.", font("reg", 36), GREY)
    save(img, "CH09_can_network.png")


def adas_sensors():
    W, H = 2400, 1720
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "ADAS sensor coverage — generic top view (not to scale)", font("xbold", 50))
    LB = (215, 230, 250); LG = (255, 240, 200)
    d.polygon([(700, 128), (1700, 128), (1250, 360), (1150, 360)], fill=LG, outline=GOLD_D, width=4)
    d.polygon([(950, 118), (1450, 118), (1230, 345), (1170, 345)], fill=LB, outline=BLUE, width=4)
    d.polygon([(660, 170), (1085, 360), (1040, 400)], fill=LG, outline=GOLD_D, width=4)
    d.polygon([(1740, 170), (1315, 360), (1360, 400)], fill=LG, outline=GOLD_D, width=4)
    d.polygon([(950, 1540), (1450, 1540), (1230, 1255), (1170, 1255)], fill=LB, outline=BLUE, width=4)
    d.rounded_rectangle([1050, 300, 1350, 1300], 70, fill=LIGHT, outline=NAVY, width=9)
    for wx, wy in [(975, 380), (1355, 380), (975, 1020), (1355, 1020)]:
        d.rounded_rectangle([wx, wy, wx + 70, wy + 210], 18, fill=INK)
    d.ellipse([1000, 500, 1400, 900], outline=GREY, width=5)
    for sx, sy, col in [(1200, 325, BLUE), (1200, 365, GOLD_D), (1075, 365, GOLD_D), (1325, 365, GOLD_D),
                        (1200, 1275, BLUE), (1200, 700, GREY), (1085, 315, NAVY), (1315, 315, NAVY),
                        (1085, 1285, NAVY), (1315, 1285, NAVY)]:
        d.ellipse([sx - 17, sy - 17, sx + 17, sy + 17], fill=col)
    def lab(x, y, text, tx, ty, col=NAVY):
        centre(d, (x, y), text, font("bold", 36), col)
        d.line([(x + (200 if tx > x else -200), y + 24), (tx, ty)], fill=GREY, width=5)
    lab(430, 130, "front camera", 1150, 300, BLUE)
    lab(430, 240, "front radar", 1170, 360, GOLD_D)
    centre(d, (1970, 300), "corner radars", font("bold", 36), GOLD_D)
    d.line([(1780, 330), (1345, 365)], fill=GREY, width=5)
    centre(d, (1970, 1250), "rear camera / radar", font("bold", 36), BLUE)
    d.line([(1780, 1270), (1330, 1275)], fill=GREY, width=5)
    lab(430, 1250, "ultrasonic sensors", 1070, 1280)
    lab(430, 700, "lidar (where fitted)", 1020, 700, GREY)
    centre(d, (1970, 1010), "blind-spot zones", font("bold", 36), GOLD_D)
    d.line([(1760, 1030), (1430, 1060)], fill=GREY, width=5)
    centre(d, (1200, 1640), "Generic coverage illustration — sensor types, positions and ranges vary by vehicle and options.", font("reg", 36), GREY)
    save(img, "CH10_adas_sensors.png")


def digital_workflow():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Digital diagnostic workflow — vehicle data to verified repair (generic)", font("xbold", 48))
    boxes = [(60, "VEHICLE + INTERFACE", "scan tool / telematics data"),
             (640, "TECHNICIAN + GUIDED DATA", "tests, service information"),
             (1220, "AI-ASSISTED SEARCH", "summaries, pattern prompts"),
             (1800, "VERIFIED REPAIR + RECORD", "road test, documentation")]
    for x, t1, t2 in boxes:
        _box(d, x, 330, 480, 200, t1, t2, tsize=31, ssize=27)
    for x in (540, 1120, 1700):
        arrow(d, (x, 430), (x + 95, 430), GOLD_D)
    _dash(d, (2040, 535), (2040, 765), GREY, 6)
    _dash(d, (2040, 765), (300, 765), GREY, 6)
    _dash(d, (300, 765), (300, 540), GREY, 6)
    arrow(d, (300, 585), (300, 540), GREY, 5)
    centre(d, (1200, 808), "repair verified against live data — evidence loop closed", font("bold", 34), GREY)
    d.rounded_rectangle([340, 950, 2060, 1120], 36, fill=GL, outline=NAVY, width=7)
    centre(d, (1200, 985), "HUMAN VERIFICATION RULE", font("bold", 38))
    centre(d, (1200, 1045), "AI output is information to be tested, not a diagnosis — verify everything (Chapter 4 discipline).", font("reg", 30), GREY)
    centre(d, (1200, 1252), "Generic workflow — tool capabilities, subscriptions and remote-support arrangements vary by workshop and manufacturer.", font("reg", 34), GREY)
    save(img, "CH10_digital_workflow.png")


def workshop_zones():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Workshop zones — task, pedestrian and hazard separation (generic)", font("xbold", 46))
    d.rectangle([80, 170, 2320, 1260], outline=NAVY, width=8)
    # central work bay with vehicle
    d.rounded_rectangle([810, 400, 1590, 1000], 30, outline=BLUE, width=7, fill=LIGHT)
    d.rounded_rectangle([1010, 520, 1390, 880], 24, outline=NAVY, width=5)
    centre(d, (1200, 580), "VEHICLE", font("bold", 36))
    centre(d, (1200, 640), "on lift", font("reg", 32), GREY)
    centre(d, (1200, 330), "WORK BAY — task zone only", font("bold", 36))
    centre(d, (1200, 925), "exclusion while lifted / energized", font("reg", 32), GREY)
    # left column
    d.rectangle([140, 240, 620, 520], outline=NAVY, width=5)
    centre(d, (380, 320), "TOOL STORAGE", font("bold", 34))
    centre(d, (380, 380), "shadow boards, signed out", font("reg", 30), GREY)
    d.rectangle([140, 600, 620, 990], outline=NAVY, width=5)
    centre(d, (380, 690), "PPE POINT", font("bold", 36))
    centre(d, (380, 750), "eye protection + first aid", font("reg", 30), GREY)
    centre(d, (380, 800), "washing facilities", font("reg", 30), GREY)
    # right column
    d.rectangle([1780, 240, 2260, 520], outline=RED, width=6)
    centre(d, (2020, 320), "FLUID STORE", font("bold", 36), RED)
    centre(d, (2020, 380), "contained, labelled, ventilated", font("reg", 30), GREY)
    d.rectangle([1780, 600, 2260, 990], outline=NAVY, width=5)
    centre(d, (2020, 690), "CUSTOMER AREA", font("bold", 34))
    centre(d, (2020, 750), "separated from task zones", font("reg", 30), GREY)
    # pedestrian walkway
    d.rectangle([140, 1080, 2260, 1200], fill=(232, 240, 247), outline=NAVY, width=5)
    centre(d, (1200, 1115), "PEDESTRIAN WALKWAY — marked route, no storage, no vehicle movement", font("bold", 34))
    centre(d, (1200, 1345), "Generic zone layout — actual arrangements follow risk assessment, fire routes and local regulation.", font("reg", 34), GREY)
    save(img, "CH11_workshop_zones.png")


def energy_isolation():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Energy isolation concept — isolate, lock, tag, verify (generic)", font("xbold", 48))
    boxes = [(60, "ISOLATE", "disconnect the energy source"),
             (640, "LOCK", "fit personal lock / restraint"),
             (1220, "TAG", "tag + notice: do not operate"),
             (1800, "VERIFY", "test: zero energy present")]
    for x, t1, t2 in boxes:
        _box(d, x, 330, 480, 200, t1, t2, tsize=36, ssize=27)
    for x in (540, 1120, 1700):
        arrow(d, (x, 430), (x + 95, 430), GOLD_D)
    _dash(d, (2040, 535), (2040, 765), GREY, 6)
    _dash(d, (2040, 765), (300, 765), GREY, 6)
    _dash(d, (300, 765), (300, 540), GREY, 6)
    arrow(d, (300, 585), (300, 540), GREY, 5)
    centre(d, (1200, 808), "any interruption — re-isolate and re-verify before resuming", font("bold", 34), GREY)
    d.rounded_rectangle([340, 950, 2060, 1120], 36, fill=GL, outline=NAVY, width=7)
    centre(d, (1200, 985), "CONTROL STORED ENERGY TOO", font("bold", 38))
    centre(d, (1200, 1045), "Elevated loads, springs, pressure, heat and batteries need task-specific controls.", font("reg", 30), GREY)
    centre(d, (1200, 1252), "Concept figure only — isolation methods are defined by risk assessment and manufacturer/local procedure.", font("reg", 34), GREY)
    save(img, "CH11_energy_isolation.png")


def service_workflow():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Customer service workflow — from greeting to follow-up (generic)", font("xbold", 46))
    boxes = [(40, "GREET + LISTEN", "customer's words"),
             (430, "ASSESS", "inspect + record"),
             (820, "ESTIMATE", "options + prices"),
             (1210, "AUTHORIZE", "written approval"),
             (1600, "REPAIR + VERIFY", "verify by test"),
             (1990, "HANDOVER", "explain + follow up")]
    for x, t1, t2 in boxes:
        _box(d, x, 380, 350, 220, t1, t2, tsize=27, ssize=24)
    for x in (390, 780, 1170, 1560, 1950):
        arrow(d, (x, 490), (x + 40, 490), GOLD_D, 6)
    d.rounded_rectangle([300, 820, 2100, 1010], 36, fill=GL, outline=NAVY, width=7)
    centre(d, (1200, 855), "CONSENT RULE", font("bold", 38))
    centre(d, (1200, 915), "No further chargeable work beyond the authorized estimate without customer consent — recorded.", font("reg", 31), GREY)
    centre(d, (1200, 1180), "Generic workflow — workshop terms, pricing and communication channels vary; duties of honesty and consent do not.", font("reg", 33), GREY)
    save(img, "CH12_service_workflow.png")


def job_card_estimate():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Repair estimate and authorization record (generic layout)", font("xbold", 48))
    d.rounded_rectangle([460, 170, 1940, 1260], 24, outline=NAVY, width=8, fill=(252, 252, 250))
    rows = [(250, "CUSTOMER + CONTACT"), (370, "VEHICLE + ODOMETER"),
            (490, "CUSTOMER'S CONCERN — in their words"), (650, "FINDINGS — measured evidence"),
            (810, "RECOMMENDED WORK + ESTIMATE")]
    for y, lab in rows:
        d.text((540, y), lab, font=font("bold", 34), fill=NAVY)
        d.line([540, y + 58, 1860, y + 58], fill=GREY, width=3)
    d.text((540, 950), "PARTS", font=font("bold", 32), fill=NAVY); d.line([540, 1000, 1060, 1000], fill=GREY, width=3)
    d.text((1160, 950), "LABOUR", font=font("bold", 32), fill=NAVY); d.line([1160, 1000, 1600, 1000], fill=GREY, width=3)
    d.text((1660, 950), "TOTAL", font=font("bold", 32), fill=NAVY); d.line([1660, 1000, 1860, 1000], fill=GREY, width=3)
    d.text((540, 1090), "AUTHORIZATION — customer signature + date:", font=font("bold", 32), fill=NAVY)
    d.line([540, 1150, 1860, 1150], fill=NAVY, width=4)
    centre(d, (1200, 1345), "One record carries concern, evidence, options, prices and consent — the audit trail of trust.", font("reg", 34), GREY)
    save(img, "CH12_job_card_estimate.png")


def break_even_chart():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Break-even concept — revenue, costs and workshop volume (generic)", font("xbold", 46))
    x0, y0, x1, y1 = 300, 300, 2150, 1150
    d.line([x0, y1, x0, y0], fill=NAVY, width=6)
    d.line([x0, y1, x1, y1], fill=NAVY, width=6)
    for gx in range(x0 + 370, x1, 370):
        d.line([gx, y0, gx, y1], fill=(220, 228, 236), width=3)
    for gy in range(y0 + 212, y1, 212):
        d.line([x0, gy, x1, gy], fill=(220, 228, 236), width=3)
    _dash(d, (x0, 850), (x1, 850), GREY, 5)                       # fixed costs
    d.line([x0, 850, 2100, 605], fill=NAVY, width=7)              # total cost
    d.line([x0, y1, 2100, 304], fill=(35, 92, 168), width=7)      # revenue
    bx, by = 1198, 728
    d.ellipse([bx - 16, by - 16, bx + 16, by + 16], fill=RED)
    _dash(d, (bx, by), (bx, y1), RED, 4)
    _dash(d, (x0, by), (bx, by), RED, 4)
    centre(d, (1230, 640), "BREAK-EVEN POINT", font("bold", 34), RED)
    d.text((1690, 245), "REVENUE", font=font("bold", 36), fill=(35, 92, 168))
    d.text((1760, 685), "TOTAL COST", font=font("bold", 34), fill=NAVY)
    d.text((1500, 795), "FIXED COSTS", font=font("bold", 32), fill=GREY)
    centre(d, (1225, 1200), "JOBS COMPLETED PER MONTH (generic units) →", font("bold", 34))
    d.text((x0, 200), "REVENUE / COST PER MONTH (generic units)", font=font("bold", 32), fill=NAVY)
    centre(d, (1200, 1345), "Generic teaching diagram — real break-even uses the workshop's own recorded figures.", font("reg", 34), GREY)
    save(img, "CH13_break_even.png")


def business_functions():
    W, H = 2400, 1500
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "The five workshop business functions (generic)", font("xbold", 50))
    _box(d, 950, 640, 500, 190, "THE WORKSHOP", "one business, five functions", tsize=36, ssize=28)
    _box(d, 150, 280, 430, 180, "OPERATIONS", "workflow, quality, capacity", tsize=32, ssize=27)
    _box(d, 1820, 280, 430, 180, "PEOPLE", "hiring, training, retention", tsize=32, ssize=27)
    _box(d, 120, 780, 430, 180, "MARKETING", "customers found + kept", tsize=32, ssize=27)
    _box(d, 1850, 780, 430, 180, "FINANCE", "costs, pricing, cash flow", tsize=32, ssize=27)
    _box(d, 985, 1100, 430, 180, "QUALITY", "standards + customer trust", tsize=32, ssize=27)
    arrow(d, (580, 380), (950, 660), GOLD_D, 6)
    arrow(d, (1820, 380), (1450, 660), GOLD_D, 6)
    arrow(d, (550, 860), (950, 740), GOLD_D, 6)
    arrow(d, (1850, 860), (1450, 740), GOLD_D, 6)
    arrow(d, (1200, 1100), (1200, 835), GOLD_D, 6)
    centre(d, (1200, 1380), "Weakness in any one function taxes all the others — growth plans must cover the set.", font("reg", 34), GREY)
    save(img, "CH13_business_functions.png")


def case_study_flow():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Case-study method — scenario to reviewed outcome (generic)", font("xbold", 46))
    boxes = [(50, "SCENARIO", "vehicle, customer, symptom"),
             (490, "EVIDENCE", "measurements + records"),
             (930, "ANALYSIS", "families, tests, eliminating"),
             (1370, "DECISION", "repair / refer / defer"),
             (1810, "OUTCOME + REVIEW", "verified result, lessons")]
    for x, t1, t2 in boxes:
        _box(d, x, 360, 400, 210, t1, t2, tsize=29, ssize=25)
    for x in (450, 890, 1330, 1770):
        arrow(d, (x, 465), (x + 40, 465), GOLD_D, 6)
    _dash(d, (2010, 575), (2010, 780), GREY, 6)
    _dash(d, (2010, 780), (250, 780), GREY, 6)
    _dash(d, (250, 780), (250, 580), GREY, 6)
    arrow(d, (250, 625), (250, 580), GREY, 5)
    centre(d, (1200, 825), "review lessons enter the next case — and the training record", font("bold", 34), GREY)
    centre(d, (1200, 1030), "A case study is evidence organized for learning — not an anecdote.", font("bold", 36))
    centre(d, (1200, 1200), "Generic method — case content, data and outcomes are simulated or anonymized teaching material.", font("reg", 33), GREY)
    save(img, "CH14_case_study_flow.png")


def cpd_cycle():
    W, H = 2400, 1400
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    centre(d, (W // 2, 36), "Continuing professional development cycle (generic)", font("xbold", 50))
    boxes = [(50, "IDENTIFY GAP", "skills audit vs current work"),
             (490, "PLAN LEARNING", "goals, resources, timeline"),
             (930, "LEARN + PRACTISE", "courses, supervised practice"),
             (1370, "APPLY AT WORK", "real tasks, measured outcomes"),
             (1810, "REFLECT + RECORD", "evidence filed, next gap")]
    for x, t1, t2 in boxes:
        _box(d, x, 360, 400, 210, t1, t2, tsize=29, ssize=25)
    for x in (450, 890, 1330, 1770):
        arrow(d, (x, 465), (x + 40, 465), GOLD_D, 6)
    _dash(d, (2010, 575), (2010, 780), GREY, 6)
    _dash(d, (2010, 780), (250, 780), GREY, 6)
    _dash(d, (250, 780), (250, 580), GREY, 6)
    arrow(d, (250, 625), (250, 580), GREY, 5)
    centre(d, (1200, 825), "repeat — competence is maintained, never achieved once and for all", font("bold", 34), GREY)
    d.rounded_rectangle([340, 950, 2060, 1110], 36, fill=GL, outline=NAVY, width=7)
    centre(d, (1200, 985), "EVIDENCE MAKES DEVELOPMENT AUDITABLE", font("bold", 36))
    centre(d, (1200, 1045), "Certificates, work samples, assessments and reflections — filed, not remembered.", font("reg", 30), GREY)
    centre(d, (1200, 1245), "Generic cycle — schemes, requirements and records follow professional-body and employer rules.", font("reg", 33), GREY)
    save(img, "CH14_cpd_cycle.png")


if __name__ == "__main__":
    vehicle_layouts(); vin_structure(); four_stroke(); lubrication()
    circuit_ohms(); wiring_symbols(); diagnostic_workflow(); scanner_screen()
    fuel_system(); injector_pulse(); gearbox_schematic(); gear_ratios()
    brake_system(); strut_suspension(); powertrain_topology(); ev_energy_flow()
    sensor_ecu_loop(); can_network(); adas_sensors(); digital_workflow()
    workshop_zones(); energy_isolation(); service_workflow(); job_card_estimate()
    break_even_chart(); business_functions(); case_study_flow(); cpd_cycle()
