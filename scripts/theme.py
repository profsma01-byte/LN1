"""Design tokens: palette, typography, container styles, page geometry."""
from __future__ import annotations

from pathlib import Path

from model import ROOT, load_book

BOOK = load_book()
P = dict(BOOK["palette"])
P.setdefault("neutral_tint", "#F2EFE5")

# ---------------------------------------------------------------- monochrome
# A black-and-white printing of this book cannot be a straight conversion: the
# three box tints sit within two greyscale levels of each other and vanish.
# TPWC_MONO=1 selects a deliberate monochrome palette in which box kinds are
# separated by fill value AND by the weight of the left rule, and every box
# still carries its kind in words. Set the variable before the process starts;
# every renderer reads these constants at import.
import os

MONO = os.environ.get("TPWC_MONO") == "1"
_ORIGINAL_P = dict(P)          # lookup keys stay the published colour values

MONO_OVERRIDES = {
    "ivory": "#FFFFFF", "forest": "#111111", "amber": "#2B2B2B",
    "gold": "#5A5A5A", "charcoal": "#000000", "ink_soft": "#3F3F3F",
    "forest_tint": "#E0E0E0", "amber_tint": "#F2F2F2", "gold_tint": "#FFFFFF",
    "neutral_tint": "#F7F7F7", "rule": "#B4B4B4",
}


def _grey(value: str) -> str:
    h = value.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    y = round(0.299 * r + 0.587 * g + 0.114 * b)
    return f"#{y:02X}{y:02X}{y:02X}"


def mono_hex(value: str) -> str:
    """Map any palette or figure colour into the monochrome scheme."""
    if not MONO or not isinstance(value, str) or not value.startswith("#"):
        return value
    key = value.upper()
    for name, hexv in _ORIGINAL_P.items():
        if isinstance(hexv, str) and hexv.upper() == key and name in MONO_OVERRIDES:
            return MONO_OVERRIDES[name]
    return _grey(value)


if MONO:
    P = {k: MONO_OVERRIDES.get(k, _grey(v) if isinstance(v, str) and v.startswith("#") else v)
         for k, v in P.items()}

IVORY = P["ivory"]
FOREST = P["forest"]
AMBER = P["amber"]
GOLD = P["gold"]
CHARCOAL = P["charcoal"]
INK_SOFT = P["ink_soft"]
FOREST_TINT = P["forest_tint"]
AMBER_TINT = P["amber_tint"]
GOLD_TINT = P["gold_tint"]
NEUTRAL_TINT = P["neutral_tint"]
RULE = P["rule"]

FONT_DIR = ROOT / "assets" / "fonts"

FONT_FILES = {
    "SourceSerif4-Regular": "SourceSerif4-Regular.ttf",
    "SourceSerif4-Semibold": "SourceSerif4-Semibold.ttf",
    "SourceSerif4-Bold": "SourceSerif4-Bold.ttf",
    "SourceSerif4-It": "SourceSerif4-It.ttf",
    "SourceSerif4-SemiboldIt": "SourceSerif4-SemiboldIt.ttf",
    "SourceSerif4-BoldIt": "SourceSerif4-BoldIt.ttf",
    "SourceSerif4-Light": "SourceSerif4-Light.ttf",
    "SourceSerif4-LightIt": "SourceSerif4-LightIt.ttf",
    "SourceSerif4Display-Regular": "SourceSerif4Display-Regular.ttf",
    "SourceSerif4Display-Light": "SourceSerif4Display-Light.ttf",
    "SourceSerif4Display-Semibold": "SourceSerif4Display-Semibold.ttf",
    "SourceSans3-Regular": "SourceSans3-Regular.ttf",
    "SourceSans3-Semibold": "SourceSans3-Semibold.ttf",
    "SourceSans3-Bold": "SourceSans3-Bold.ttf",
    "SourceSans3-It": "SourceSans3-It.ttf",
    "SourceSans3-Light": "SourceSans3-Light.ttf",
}

BODY = "SourceSerif4-Regular"
BODY_B = "SourceSerif4-Semibold"
BODY_I = "SourceSerif4-It"
BODY_BI = "SourceSerif4-SemiboldIt"
DISPLAY = "SourceSerif4Display-Regular"
DISPLAY_L = "SourceSerif4Display-Light"
SANS = "SourceSans3-Regular"
SANS_B = "SourceSans3-Semibold"

# name, size, leading
TYPE = {
    "body": (BODY, 10.6, 15.5),
    "chap_title": (DISPLAY, 23.0, 26.5),
    "chap_num": (DISPLAY_L, 42.0, 44.0),
    "deck": (BODY_I, 11.4, 15.0),
    "h2": (BODY_B, 12.6, 15.5),
    "h3": (SANS_B, 9.0, 12.0),
    "box_body": (BODY, 10.0, 14.2),
    "caption": (SANS, 8.2, 11.4),
    "head": (BODY_I, 8.2, 10.0),
    "folio": (SANS, 8.6, 10.0),
    "part_title": (DISPLAY, 29.0, 33.0),
    "label": (SANS_B, 7.6, 10.0),
}

# kind -> (label, accent, background)
BOX_STYLE = {
    "case": ("Case illustration", AMBER, AMBER_TINT),
    "framework": ("Framework \u00b7 original", FOREST, FOREST_TINT),
    "practice": ("Practice", GOLD, GOLD_TINT),
    "reflect": ("Reflection", FOREST, NEUTRAL_TINT),
    "evidence": ("Evidence note", CHARCOAL, NEUTRAL_TINT),
    "care": ("A note on care", AMBER, AMBER_TINT),
    "note": ("Note", INK_SOFT, GOLD_TINT),
}

# In monochrome the left rule carries the distinction the colour carried.
BOX_WEIGHT = ({"case": 1.6, "framework": 3.2, "practice": 2.4, "reflect": 1.0,
               "evidence": 4.2, "care": 4.2, "note": 1.0} if MONO else {})

if MONO:
    BOX_STYLE = {
        "case": ("Case illustration", "#2B2B2B", "#F2F2F2"),
        "framework": ("Framework \u00b7 original", "#000000", "#E0E0E0"),
        "practice": ("Practice", "#000000", "#FFFFFF"),
        "reflect": ("Reflection", "#5A5A5A", "#F7F7F7"),
        "evidence": ("Evidence note", "#000000", "#CCCCCC"),
        "care": ("A note on care", "#000000", "#F2F2F2"),
        "note": ("Note", "#5A5A5A", "#FFFFFF"),
    }

ROMAN_PARTS = {
    1: "One", 2: "Two", 3: "Three", 4: "Four",
    5: "Five", 6: "Six", 7: "Seven", 8: "Eight",
}


def roman(n: int) -> str:
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"), (100, "c"),
            (90, "xc"), (50, "l"), (40, "xl"), (10, "x"), (9, "ix"),
            (5, "v"), (4, "iv"), (1, "i")]
    out = []
    for v, s in vals:
        while n >= v:
            out.append(s)
            n -= v
    return "".join(out)


def font_path(name: str) -> Path:
    return FONT_DIR / FONT_FILES[name]


def part_of(n: int) -> dict:
    for p in BOOK["parts"]:
        if n in p["chapters"]:
            return p
    raise KeyError(f"chapter {n} is not assigned to a part")


def chapter_spec(n: int) -> dict:
    for c in BOOK["chapters"]:
        if c["n"] == n:
            return c
    raise KeyError(f"chapter {n} is not declared in data/book.json")
