"""Diagram library for CPY.701 textbook figures (matplotlib, print style)."""
import os, textwrap
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon, Wedge
import numpy as np

NAVY = "#1C3557"; TEAL = "#2A7F7B"; GOLD = "#C9A24B"; SLATE = "#5B6B7C"
LIGHT = "#EAF0F4"; ROSE = "#B5654D"; SAGE = "#52796F"; STEEL = "#4A6FA5"
PALETTE = [NAVY, TEAL, "#7A8B99", GOLD, SAGE, STEEL, ROSE, "#355070"]
DARKTEXT = {GOLD}

def init_fonts(fdir):
    for f in os.listdir(fdir):
        if f.endswith(".ttf") and ("Inter" in f or "Lora" in f or "SourceSerif" in f):
            try: font_manager.fontManager.addfont(os.path.join(fdir, f))
            except Exception: pass
    plt.rcParams.update({
        "font.family": "Inter", "text.color": "#22303F",
        "axes.edgecolor": "#9FB2C3", "axes.labelcolor": "#22303F",
        "xtick.color": "#44586C", "ytick.color": "#44586C", "svg.fonttype": "none",
    })

def wrap(t, w=17):
    if "\n" in t: return t
    return "\n".join(textwrap.wrap(t, w, break_long_words=False, break_on_hyphens=False))

def txt_color(c): return NAVY if c in DARKTEXT else "white"

def newfig(w=7.0, h=4.2):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    return fig, ax

def save(fig, path):
    fig.savefig(path, dpi=210, bbox_inches="tight", pad_inches=0.06, facecolor="white")
    plt.close(fig)

def box(ax, x, y, w, h, text, fc=NAVY, fs=10.5, bold=False, tc=None, lw=0):
    p = FancyBboxPatch((x - w/2, y - h/2), w, h,
                       boxstyle="round,pad=0.02,rounding_size=0.16",
                       fc=fc, ec="white", lw=1.2)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs,
            color=tc or txt_color(fc), weight="bold" if bold else "normal", zorder=5)
    return p

def circ(ax, x, y, r, text, fc=NAVY, fs=10.5, bold=False, tc=None, alpha=1.0, zorder=3):
    c = Circle((x, y), r, fc=fc, ec="white", lw=1.4, alpha=alpha, zorder=zorder)
    ax.add_patch(c)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs,
            color=tc or (txt_color(fc) if alpha == 1.0 else NAVY),
            weight="bold" if bold else "normal", zorder=max(5, zorder + 2))

def arrow(ax, p1, p2, color=SLATE, rad=0.0, lw=1.8, style="-", shrink=4):
    a = FancyArrowPatch(p1, p2, connectionstyle=f"arc3,rad={rad}",
                        arrowstyle="-|>", mutation_scale=15,
                        color=color, lw=lw, linestyle=style,
                        shrinkA=shrink, shrinkB=shrink, zorder=4)
    ax.add_patch(a)

# ---------- archetypes ----------
def cycle(labels, center="", path=None):
    n = len(labels); fig, ax = newfig(6.6, 5.4)
    ax.set_xlim(0, 10); ax.set_ylim(0, 7.6)
    cx, cy, rx, ry = 5, 3.8, 3.35, 2.55
    pts = []
    for i in range(n):
        a = np.pi/2 - i * 2*np.pi/n
        pts.append((cx + rx*np.cos(a), cy + ry*np.sin(a)))
    w = min(3.1, 1.15 + max(len(wrap(l, 15)) for l in labels) * 0.10)
    for i, (p, lab) in enumerate(zip(pts, labels)):
        box(ax, p[0], p[1], w, 0.98, wrap(lab, 16), PALETTE[i % len(PALETTE)], 10.5, True)
    for i in range(n):
        arrow(ax, pts[i], pts[(i+1) % n], NAVY, rad=-0.22)
    if center:
        circ(ax, cx, cy, 1.05, wrap(center, 13), LIGHT, 10, True, NAVY)
    if path: save(fig, path)
    return fig

def hub(labels, center="", path=None):
    n = len(labels); fig, ax = newfig(7.2, 4.9)
    ax.set_xlim(0, 10); ax.set_ylim(0, 7)
    cx, cy = 5, 3.5
    pts = []
    for i in range(n):
        a = np.pi/2 - i * 2*np.pi/n
        pts.append((cx + 3.55*np.cos(a), cy + 2.45*np.sin(a)))
    for p in pts: ax.plot([cx, p[0]], [cy, p[1]], color="#9FB2C3", lw=1.6, zorder=1)
    w = 2.85 if n <= 6 else 2.45
    for i, (p, lab) in enumerate(zip(pts, labels)):
        box(ax, p[0], p[1], w, 0.92, wrap(lab, 17), PALETTE[i % len(PALETTE)], 10 if n > 6 else 10.5, True)
    circ(ax, cx, cy, 1.18, wrap(center, 13), NAVY, 10.5, True)
    if path: save(fig, path)
    return fig

def triangle(labels, center="", path=None):
    fig, ax = newfig(6.4, 5.2); ax.set_xlim(0, 10); ax.set_ylim(0, 7.4)
    pts = [(5, 6.15), (2.1, 1.55), (7.9, 1.55)]
    for i in range(3):
        arrow(ax, pts[i], pts[(i+1) % 3], SLATE, rad=0.12)
        arrow(ax, pts[(i+1) % 3], pts[i], SLATE, rad=0.12)
    for i, (p, lab) in enumerate(zip(pts, labels)):
        circ(ax, p[0], p[1], 1.18, wrap(lab, 13), PALETTE[i], 10.5, True)
    if center: circ(ax, 5, 3.55, 1.12, wrap(center, 13), LIGHT, 10, True, NAVY)
    if path: save(fig, path)
    return fig

def venn3(labels, center="", path=None):
    fig, ax = newfig(6.6, 5.0); ax.set_xlim(0, 10); ax.set_ylim(0, 7.2)
    cols = [TEAL, GOLD, STEEL]
    cents = [(3.9, 4.35), (6.1, 4.35), (5, 2.55)]
    poss = [(3.0, 5.3), (7.0, 5.3), (5, 1.45)]
    for c, col in zip(cents, cols):
        ax.add_patch(Circle(c, 1.95, fc=col, ec="white", lw=2, alpha=0.62, zorder=2))
    for p, lab in zip(poss, labels):
        ax.text(p[0], p[1], wrap(lab, 14), ha="center", va="center", fontsize=10.5,
                weight="bold", color=NAVY, zorder=5)
    if center:
        ax.text(5, 3.55, wrap(center, 12), ha="center", va="center", fontsize=10.5,
                weight="bold", color=NAVY, zorder=6)
    if path: save(fig, path)
    return fig

def venn2(l1, l2, center="", path=None):
    fig, ax = newfig(6.6, 4.6); ax.set_xlim(0, 10); ax.set_ylim(0, 6.6)
    ax.add_patch(Circle((4.1, 3.3), 2.15, fc=TEAL, ec="white", lw=2, alpha=0.62, zorder=2))
    ax.add_patch(Circle((5.9, 3.3), 2.15, fc=GOLD, ec="white", lw=2, alpha=0.62, zorder=2))
    ax.text(3.3, 3.3, wrap(l1, 11), ha="center", va="center", fontsize=11, weight="bold", color=NAVY, zorder=5)
    ax.text(6.7, 3.3, wrap(l2, 11), ha="center", va="center", fontsize=11, weight="bold", color=NAVY, zorder=5)
    if center: ax.text(5, 3.3, wrap(center, 10), ha="center", va="center", fontsize=10, weight="bold", color=NAVY, zorder=6)
    if path: save(fig, path)
    return fig

def venn4(labels, center="", path=None):
    fig, ax = newfig(6.6, 5.2); ax.set_xlim(0, 10); ax.set_ylim(0, 7.6)
    cols = [TEAL, GOLD, STEEL, ROSE]
    cents = [(4.05, 4.55), (5.95, 4.55), (4.05, 2.75), (5.95, 2.75)]
    poss = [(3.15, 5.65), (6.85, 5.65), (3.15, 1.65), (6.85, 1.65)]
    for c, col in zip(cents, cols):
        ax.add_patch(Circle(c, 1.72, fc=col, ec="white", lw=2, alpha=0.55, zorder=2))
    for p, lab in zip(poss, labels):
        ax.text(p[0], p[1], wrap(lab, 11), ha="center", va="center", fontsize=10.5,
                weight="bold", color=NAVY, zorder=5)
    if center: ax.text(5, 3.65, wrap(center, 11), ha="center", va="center", fontsize=10, weight="bold", color=NAVY, zorder=6)
    if path: save(fig, path)
    return fig

def pyramid(labels_top_first, path=None):
    fig, ax = newfig(7.0, 4.4); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)
    n = len(labels_top_first); cols = [STEEL, TEAL, NAVY, GOLD, SAGE]
    order = list(reversed(range(n)))  # bottom first
    for rank, idx in enumerate(order):
        lab = labels_top_first[idx]
        y0 = 0.45 + rank * 1.32; y1 = y0 + 1.22
        wb = 9.2 - rank * 1.75; wt = 9.2 - (rank + 1) * 1.75
        poly = Polygon([(5-wb/2, y0), (5+wb/2, y0), (5+wt/2, y1), (5-wt/2, y1)],
                       fc=cols[rank % len(cols)], ec="white", lw=2, zorder=2)
        ax.add_patch(poly)
        ax.text(5, (y0+y1)/2, wrap(lab, 30), ha="center", va="center", fontsize=11,
                weight="bold", color=txt_color(cols[rank % len(cols)]), zorder=5)
    if path: save(fig, path)
    return fig

def flow_h(labels, path=None, note=None):
    n = len(labels); fig, ax = newfig(7.2, 4.3 if n > 4 else 3.4)
    ax.set_xlim(0, 10)
    cols = max(1, (n + 1)//2) if n > 4 else n
    rows = (n + cols - 1)//cols if n > 4 else 1
    ax.set_ylim(0, 2.1 + rows * 1.75)
    bw = 9.2/cols - 0.55
    pos = {}
    for i, lab in enumerate(labels):
        r = i // cols; c = i % cols
        if r % 2 == 1: c = cols - 1 - c
        x = 0.55 + (c + 0.5) * (9.2/cols); y = 0.9 + (rows - 1 - r) * 1.75
        pos[i] = (x, y)
        box(ax, x, y, bw, 1.25, lab if "\n" in lab else wrap(lab, 15),
            PALETTE[i % len(PALETTE)], 10, True)
    for i in range(n - 1):
        arrow(ax, pos[i], pos[i+1], NAVY, rad=-0.12)
    if note: ax.text(5, 0.18, note, ha="center", fontsize=9, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def flow_v(labels, path=None):
    n = len(labels); fig, ax = newfig(5.6, 1.35*n + 1.1)
    ax.set_xlim(0, 10); ax.set_ylim(0, 1.3*n + 0.8)
    for i, lab in enumerate(labels):
        y = 0.75 + (n - 1 - i) * 1.3
        box(ax, 5, y, 6.4, 1.05, lab if "\n" in lab else wrap(lab, 26), PALETTE[i % len(PALETTE)], 10.5, True)
        if i < n - 1: arrow(ax, (5, y - 0.55), (5, y - 1.25 + 0.55), NAVY)
    if path: save(fig, path)
    return fig

def timeline(labels, path=None):
    fig, ax = newfig(7.4, 3.6); ax.set_xlim(0, 10); ax.set_ylim(0, 5.4)
    n = len(labels); xs = np.linspace(0.85, 9.15, n)
    ax.plot([0.45, 9.55], [2.7, 2.7], color=NAVY, lw=2.4, zorder=1)
    ax.annotate("", xy=(9.7, 2.7), xytext=(9.55, 2.7),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.2))
    for i, (x, lab) in enumerate(zip(xs, labels)):
        circ(ax, x, 2.7, 0.21, "", GOLD, zorder=4)
        parts = lab.split("\n")
        up = (i % 2 == 0)
        y = 4.35 if up else 1.05
        ax.plot([x, x], [2.7, y + (-0.55 if up else 1.05)], color=SLATE, lw=1.4, zorder=1)
        if parts and parts[0][:2].isdigit():
            ax.text(x, y + (0.62 if up else 0.72), parts[0], ha="center", va="center",
                    fontsize=11, weight="bold", color=NAVY)
            rest = "\n".join(parts[1:])
            ax.text(x, y + (0.02 if up else 0.08), rest, ha="center", va="center",
                    fontsize=9.5, color="#33465C")
        else:
            ax.text(x, y, wrap(lab, 14), ha="center", va="center", fontsize=10, weight="bold", color=NAVY)
    if path: save(fig, path)
    return fig

def matrix(xlab, ylab, cells, path=None, fs=10.5):
    """cells: dict BL,BR,TL,TR -> label"""
    fig, ax = newfig(6.8, 4.9); ax.set_xlim(0, 10); ax.set_ylim(0, 7.2)
    cols = {"BL": ROSE, "BR": GOLD, "TL": SAGE, "TR": TEAL}
    pos = {"BL": (2.85, 2.35), "BR": (7.15, 2.35), "TL": (2.85, 5.35), "TR": (7.15, 5.35)}
    for k, (x, y) in pos.items():
        box(ax, x, y, 4.05, 2.55, cells[k] if "\n" in cells[k] else wrap(cells[k], 24),
            cols[k], fs, True)
    ax.text(5, 0.55, xlab, ha="center", fontsize=10.5, weight="bold", color=NAVY)
    ax.text(0.35, 3.85, ylab, ha="center", va="center", fontsize=10.5, weight="bold",
            color=NAVY, rotation=90)
    ax.annotate("", xy=(9.55, 0.95), xytext=(0.75, 0.95),
                arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.6))
    ax.annotate("", xy=(0.75, 6.95), xytext=(0.75, 1.05),
                arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.6))
    if path: save(fig, path)
    return fig

def grid(labels, ncols, path=None):
    n = len(labels); nrows = (n + ncols - 1)//ncols
    fig, ax = newfig(7.2, 1.7*nrows + 0.7); ax.set_xlim(0, 10); ax.set_ylim(0, 1.7*nrows + 0.5)
    bw = 9.2/ncols - 0.3
    for i, lab in enumerate(labels):
        r, c = divmod(i, ncols)
        x = 0.55 + (c + 0.5) * (9.2/ncols); y = 0.85 + (nrows - 1 - r) * 1.7
        box(ax, x, y, bw, 1.3, lab if "\n" in lab else wrap(lab, 18), PALETTE[i % len(PALETTE)], 10.5, True)
    if path: save(fig, path)
    return fig

def concentric(rings_inner_first, center="", path=None, note=None):
    fig, ax = newfig(7.6, 5.4); ax.set_xlim(0, 11.6); ax.set_ylim(0, 7.7)
    cols = [NAVY, TEAL, STEEL, GOLD, SAGE]
    cx, cy = 4.0, 3.55
    nr = len(rings_inner_first)
    edges = [1.3 + (i + 1) * (2.6 / nr) for i in range(nr)]
    for i in range(nr - 1, -1, -1):
        ax.add_patch(Circle((cx, cy), edges[i], fc=cols[i % len(cols)], ec="white", lw=2, zorder=nr - i))
    circ(ax, cx, cy, 1.28, wrap(center, 12), "white", 10, True, NAVY, zorder=20)
    angs = np.linspace(62, -42, nr) if nr > 1 else [30]
    rlab = edges[-1] + 0.55
    for i, lab in enumerate(rings_inner_first):
        a = np.radians(angs[i])
        px, py = cx + edges[i]*np.cos(a), cy + edges[i]*np.sin(a)
        lx, ly = cx + rlab*np.cos(a), cy + rlab*np.sin(a)
        dashed = lab.lower().startswith("chrono")
        ax.plot([cx + edges[-1]*np.cos(a), lx], [cy + edges[-1]*np.sin(a), ly],
                color=SLATE, lw=1.2, ls="--" if dashed else "-", zorder=15)
        ax.text(lx + 0.14, ly, wrap(lab, 16), ha="left", va="center", fontsize=10.5,
                weight="bold", color=NAVY)
    if note: ax.text(0.25, 0.14, note, ha="left", fontsize=9, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def columns3(items, path=None):
    fig, ax = newfig(7.0, 3.9); ax.set_xlim(0, 10); ax.set_ylim(0, 5.6)
    cols = [NAVY, TEAL, GOLD]
    for i, (t, s) in enumerate(items):
        x = 1.85 + i * 3.15
        box(ax, x, 4.15, 2.8, 1.5, t, cols[i % 3], 12, True)
        box(ax, x, 2.15, 2.8, 2.1, s if "\n" in s else wrap(s, 20), LIGHT, 10.5, False, NAVY)
    if path: save(fig, path)
    return fig

def stairs(labels, path=None, note=""):
    fig, ax = newfig(7.2, 4.6); ax.set_xlim(0, 10); ax.set_ylim(0, 6.6)
    cols = [STEEL, TEAL, NAVY, "#355070", GOLD]
    n = len(labels)
    for i, lab in enumerate(labels):
        x = 0.7 + i * 1.92; y = 1.1 + i * 0.95
        box(ax, x + 0.85, y, 1.78, 0.88, wrap(lab, 13), cols[i % len(cols)], 9.5, True)
    xs = np.linspace(1.2, 9.0, 60); ys = 1.9 + 4.1 * (1 - np.exp(-(xs - 1.2)/3.4)) + 0.25*np.sin((xs - 1.2)*1.3)
    ax.plot(xs, ys, color=ROSE, lw=2, ls="--", alpha=0.85)
    if note: ax.text(5, 0.3, note, ha="center", fontsize=9.5, style="italic", color=ROSE)
    if path: save(fig, path)
    return fig

# ---------- charts ----------
def _style_ax(ax):
    for s in ["top", "right"]: ax.spines[s].set_visible(False)
    ax.spines["left"].set_color("#9FB2C3"); ax.spines["bottom"].set_color("#9FB2C3")
    ax.grid(axis="y", color="#DCE6EF", lw=0.8); ax.set_axisbelow(True)
    ax.tick_params(labelsize=9.5)

def lines(xlabels, series, path=None, ylabel="", note="", annotate=None):
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    x = np.arange(len(xlabels))
    cols = [NAVY, TEAL, GOLD, ROSE]
    for i, (name, vals) in enumerate(series):
        ax.plot(x, vals, marker="o", ms=5.5, lw=2.4, color=cols[i % 4], label=name)
    if annotate:
        xi, yi, txt = annotate
        ax.annotate(txt, xy=(xi, yi), xytext=(xi - 1.6, yi + 1.15), fontsize=9.5, color=ROSE,
                    arrowprops=dict(arrowstyle="-|>", color=ROSE, lw=1.5))
    ax.set_xticks(x); ax.set_xticklabels(xlabels)
    ax.set_ylabel(ylabel, fontsize=10); ax.set_ylim(min(0, min(min(s[1]) for s in series) - 1),
                                                     max(max(s[1]) for s in series) + 1.4)
    ax.legend(frameon=False, fontsize=9.5, loc="best")
    _style_ax(ax)
    fig.tight_layout()
    if note: fig.text(0.5, -0.01, note, ha="center", fontsize=9, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def bars(labels, series, path=None, ylabel="", note="", err=None):
    fig, ax = plt.subplots(figsize=(7.2, 4.4))
    x = np.arange(len(labels)); w = 0.78/max(len(series), 1)
    cols = [NAVY, TEAL, GOLD, ROSE]
    for i, (name, vals) in enumerate(series):
        off = (i - (len(series)-1)/2) * w
        ax.bar(x + off, vals, width=w*0.92, color=cols[i % 4], label=name, edgecolor="white")
        if err and i == 0:
            ax.errorbar(x + off, vals, yerr=err, color="#33465C", capsize=4, lw=1.1, fmt="none")
    ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=9.5)
    ax.set_ylabel(ylabel, fontsize=10)
    if len(series) > 1: ax.legend(frameon=False, fontsize=9.5)
    _style_ax(ax); fig.tight_layout()
    if note: fig.text(0.5, -0.01, note, ha="center", fontsize=9, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def inverted_u(path=None):
    fig, ax = plt.subplots(figsize=(6.8, 4.3))
    x = np.linspace(0, 10, 200); y = 9.6 - 0.155*(x - 5.2)**2
    ax.plot(x, y, color=NAVY, lw=2.6)
    ax.fill_between(x, y, 0, color=TEAL, alpha=0.14)
    ax.axvline(5.2, color=GOLD, lw=2, ls="--")
    ax.annotate("Optimal arousal\nfor task performance", xy=(5.2, 9.6), xytext=(6.1, 7.5),
                fontsize=10, color=NAVY, arrowprops=dict(arrowstyle="-|>", color=NAVY))
    ax.set_xlabel("Arousal level →", fontsize=10.5); ax.set_ylabel("Performance", fontsize=10.5)
    ax.set_xlim(0, 10); ax.set_ylim(0, 10.6); ax.set_yticks([])
    ax.set_xticks([1.5, 5.2, 8.8]); ax.set_xticklabels(["Low arousal\nunder-activation", "Moderate", "High arousal\nover-activation"], fontsize=9.5)
    for s in ["top", "right", "left"]: ax.spines[s].set_visible(False)
    fig.tight_layout()
    if path: save(fig, path)
    return fig

def target(path=None):
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.4))
    rng = np.random.default_rng(7)
    cases = [((0, 0), (2.6, 1.1), "Accurate but\ninconsistent", "High validity\npotential, low precision"),
             ((1.7, 1.2), (0.55, 0.55), "Consistent but\ninaccurate", "High precision,\nlow validity"),
             ((0.05, 0.05), (0.55, 0.55), "Accurate and\nconsistent", "High precision\nand validity")]
    cols = [NAVY, TEAL, GOLD]
    for ax, ((mx, my), (sx, sy), title, sub) in zip(axes, cases):
        for r, c, a in [(2.5, "#F2D492", 1), (1.7, "#E8B84B", 1), (0.9, ROSE, 1)]:
            ax.add_patch(Circle((0, 0), r, fc=c, ec="white", lw=1.2, alpha=0.9))
        pts = rng.normal([mx, my], [sx, sy], size=(40, 2))
        pts = pts[np.linalg.norm(pts, axis=1) < 2.8][:26]
        ax.scatter(pts[:, 0], pts[:, 1], s=26, color=NAVY, edgecolor="white", lw=0.5, zorder=5)
        ax.set_xlim(-3, 3.6); ax.set_ylim(-3, 3.6); ax.set_aspect("equal"); ax.axis("off")
        ax.set_title(title, fontsize=10.5, weight="bold", color=NAVY)
        ax.text(0, -3.55, sub, ha="center", fontsize=8.8, color=SLATE)
    fig.tight_layout()
    if path: save(fig, path)
    return fig

def scatter_panels(path=None):
    fig, axes = plt.subplots(1, 4, figsize=(7.4, 3.1))
    rng = np.random.default_rng(11); x = rng.uniform(0, 10, 42)
    data = [("Positive\nassociation", 0.62*x + rng.normal(0, 1.1, 42), TEAL),
            ("Negative\nassociation", -0.62*x + 9 + rng.normal(0, 1.1, 42), ROSE),
            ("Little or no\nassociation", 5 + rng.normal(0, 1.5, 42), SLATE),
            ("Curvilinear\nassociation", 0.16*(x-5)**2 + rng.normal(0, 0.8, 42), NAVY)]
    for ax, (t, y, c) in zip(axes, data):
        ax.scatter(x, y, s=17, color=c, alpha=0.85)
        ax.set_title(t, fontsize=9.8, weight="bold", color=NAVY)
        ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_color("#B9C9D8")
    fig.tight_layout()
    if path: save(fig, path)
    return fig

def forest(path=None):
    studies = ["Study A", "Study B", "Study C", "Study D", "Study E"]
    eff = np.array([0.42, 0.18, 0.55, 0.31, 0.26]); lo = eff - np.array([0.20, 0.24, 0.19, 0.21, 0.17]); hi = eff + np.array([0.20, 0.24, 0.19, 0.21, 0.17])
    fig, ax = plt.subplots(figsize=(6.9, 4.2))
    y = np.arange(len(studies))[::-1]
    for yi, e, l, h in zip(y, eff, lo, hi):
        ax.plot([l, h], [yi, yi], color=TEAL, lw=2.4)
        ax.scatter([e], [yi], s=85, color=NAVY, zorder=5, edgecolor="white")
        ax.text(h + 0.05, yi, f"{e:.2f}  [{l:.2f}, {h:.2f}]", va="center", fontsize=9.3, color="#33465C")
    ax.plot([0.36, 0.44, 0.36, 0.28, 0.36], [-0.62, -0.88, -1.15, -0.88, -0.62], color="#9A7B24", lw=2.0)
    ax.scatter([0.36], [-0.88], s=95, marker="D", color=GOLD, edgecolor=NAVY, zorder=5)
    ax.text(0.47, -0.88, "Pooled estimate 0.36  [0.28, 0.44]", va="center", fontsize=9.3, color="#33465C")
    ax.axvline(0, color=ROSE, lw=1.6, ls="--")
    ax.set_yticks(list(y) + [-0.88]); ax.set_yticklabels(studies + ["Pooled"], fontsize=10)
    ax.set_xlabel("Standardised effect size (illustrative values) →", fontsize=10)
    ax.set_xlim(-0.08, 1.05); ax.set_ylim(-1.5, 4.6)
    _style_ax(ax); ax.grid(axis="x", color="#DCE6EF", lw=0.8); ax.grid(axis="y", visible=False)
    fig.tight_layout()
    if path: save(fig, path)
    return fig

# ---------- custom schematics ----------
def iceberg(path=None):
    fig, ax = newfig(6.2, 5.6); ax.set_xlim(0, 10); ax.set_ylim(0, 8)
    ax.add_patch(Polygon([(2.2, 7.1), (5, 7.55), (7.8, 7.1), (6.9, 5.6), (3.1, 5.6)],
                         fc=STEEL, ec="white", lw=2, zorder=2))
    ax.add_patch(Polygon([(3.1, 5.6), (6.9, 5.6), (7.6, 3.4), (5, 0.7), (2.4, 3.4)],
                         fc=NAVY, ec="white", lw=2, zorder=2))
    ax.plot([0.5, 9.5], [5.6, 5.6], color=GOLD, lw=3, zorder=6)
    ax.text(9.35, 5.95, "surface", fontsize=9, style="italic", color=NAVY, va="center", ha="right")
    ax.text(5, 6.55, "Observable culture\nlanguage · food · dress", ha="center",
            va="center", fontsize=10, weight="bold", color="white", zorder=7)
    ax.text(5, 3.1, "Underlying culture\nvalues · beliefs · norms\nassumptions · worldview", ha="center",
            va="center", fontsize=10.5, weight="bold", color="white", zorder=7)
    ax.text(5, 0.18, "Most cultural influence lies below the surface and must be explored, not assumed.",
            ha="center", fontsize=9.3, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def hexagon(path=None):
    fig, ax = newfig(6.2, 5.4); ax.set_xlim(0, 10); ax.set_ylim(0, 7.6)
    labs = [("R", "Realistic"), ("I", "Investigative"), ("A", "Artistic"),
            ("S", "Social"), ("E", "Enterprising"), ("C", "Conventional")]
    cx, cy, R = 5, 4.2, 2.45
    pts = [(cx + R*np.cos(np.pi/2 - i*np.pi/3), cy + R*np.sin(np.pi/2 - i*np.pi/3)) for i in range(6)]
    ax.add_patch(Polygon(pts, closed=True, fc="#EDF3F7", ec=NAVY, lw=2, zorder=1))
    cols = [NAVY, TEAL, ROSE, GOLD, SAGE, STEEL]
    for i, ((letter, name), p) in enumerate(zip(labs, pts)):
        circ(ax, p[0], p[1], 0.62, letter, cols[i], 15, True)
        ax.text(p[0], p[1] - 0.95, name, ha="center", va="center", fontsize=9.8,
                weight="bold", color=NAVY)
    circ(ax, cx, cy, 1.05, "Vocational\ninterests", LIGHT, 9.8, True, NAVY)
    ax.text(5, 0.3, "Holland's RIASEC model: adjacent types are more similar; opposite types differ most.",
            ha="center", fontsize=9.3, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def dual_continuum(path=None):
    fig, ax = newfig(7.2, 4.9); ax.set_xlim(0, 10); ax.set_ylim(0, 7.2)
    quads = [((2.85, 5.35), TEAL, "Flourishing", "Good mental health\nwithout mental illness"),
             ((7.15, 5.35), GOLD, "Struggling", "Mental illness present\nbut good mental health"),
             ((2.85, 2.3), STEEL, "Languishing", "Poor mental health\nwithout mental illness"),
             ((7.15, 2.3), ROSE, "Full illness", "Poor mental health\nwith mental illness")]
    for (x, y), c, t, s in quads:
        box(ax, x, y, 4.05, 2.5, f"{t}\n{s}", c, 11 if c == GOLD else 10.5, True)
    ax.text(5, 0.5, "Presence of mental illness →", ha="center", fontsize=10.5, weight="bold", color=NAVY)
    ax.text(0.4, 3.85, "Mental health →", ha="center", va="center", rotation=90,
            fontsize=10.5, weight="bold", color=NAVY)
    if path: save(fig, path)
    return fig

def nervous(path=None):
    fig, ax = newfig(7.2, 5.6); ax.set_xlim(0, 10.9); ax.set_ylim(0, 8.2)
    box(ax, 5, 7.5, 3.4, 0.95, "Nervous system", NAVY, 12, True)
    box(ax, 2.7, 6.0, 3.5, 0.95, "Central nervous system", TEAL, 10.5, True)
    box(ax, 7.3, 6.0, 3.5, 0.95, "Peripheral nervous system", STEEL, 10.5, True)
    arrow(ax, (4.3, 7.0), (3.2, 6.55)); arrow(ax, (5.7, 7.0), (6.8, 6.55))
    box(ax, 1.7, 4.55, 1.9, 1.0, "Brain", SAGE, 10.5, True)
    box(ax, 3.7, 4.55, 1.9, 1.0, "Spinal cord", SAGE, 10.5, True)
    arrow(ax, (2.3, 5.5), (1.9, 5.1)); arrow(ax, (3.1, 5.5), (3.6, 5.1))
    box(ax, 6.3, 4.55, 1.9, 1.05, "Somatic\nvoluntary action", "#7A8B99", 9, True)
    box(ax, 8.4, 4.55, 1.9, 1.05, "Autonomic\ninvoluntary action", GOLD, 9, True)
    arrow(ax, (6.8, 5.5), (6.4, 5.12)); arrow(ax, (7.9, 5.5), (8.3, 5.12))
    box(ax, 7.45, 3.05, 2.05, 1.0, "Sympathetic\n'fight or flight'", ROSE, 9.5, True)
    box(ax, 9.6, 3.05, 2.0, 1.0, "Parasympathetic\n'rest & digest'", TEAL, 8.5, True)
    arrow(ax, (8.2, 4.0), (7.7, 3.6)); arrow(ax, (8.7, 4.0), (9.0, 3.6))
    ax.text(5, 0.35, "The central nervous system coordinates processing; peripheral pathways carry signals to and from the body.",
            ha="center", fontsize=9.3, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def jdr(path=None):
    fig, ax = newfig(7.2, 4.6); ax.set_xlim(0, 10); ax.set_ylim(0, 6.8)
    box(ax, 2.0, 5.15, 3.3, 1.35, "Job demands\nworkload · pressure\nemotional demands", ROSE, 10.5, True)
    box(ax, 8.0, 5.15, 3.3, 1.35, "Strain\nburnout · exhaustion\nreduced well-being", NAVY, 10.5, True)
    box(ax, 2.0, 1.75, 3.3, 1.35, "Job & personal resources\nautonomy · support\nsupervision · coping", TEAL, 10, True)
    box(ax, 8.0, 1.75, 3.3, 1.35, "Engagement\nenergy · commitment\nsatisfaction", GOLD, 10.5, True)
    arrow(ax, (3.7, 5.15), (6.3, 5.15)); arrow(ax, (3.7, 1.75), (6.3, 1.75))
    arrow(ax, (5.6, 2.35), (6.5, 4.55), TEAL, rad=0.18, style="--")
    ax.text(5.15, 3.45, "resources\nbuffer\ndemands", ha="center", va="center", fontsize=9.3,
            color=TEAL, weight="bold")
    if path: save(fig, path)
    return fig

def vuln(path=None):
    fig, ax = newfig(7.2, 4.6); ax.set_xlim(0, 10); ax.set_ylim(0, 6.8)
    box(ax, 1.85, 4.9, 3.1, 1.3, "Vulnerability factors\nbiological · psychological\ndevelopmental history", NAVY, 10, True)
    box(ax, 5.0, 4.9, 2.5, 1.3, "+  Stressors\nlife events\ndaily pressures", ROSE, 10.5, True)
    box(ax, 8.15, 4.9, 3.1, 1.3, "Distress or disorder\nseverity depends on\nbalance of forces", STEEL, 10, True)
    arrow(ax, (3.45, 4.9), (3.7, 4.9)); arrow(ax, (6.3, 4.9), (6.55, 4.9))
    box(ax, 5.0, 1.9, 4.6, 1.3, "Protective factors\nsupport · coping · resources\nreduce impact of stress", TEAL, 10, True)
    arrow(ax, (5.0, 2.6), (6.2, 4.2), TEAL, rad=0.2, style="--")
    ax.text(5.0, 0.5, "No single factor determines outcome: vulnerability, stress and protection interact over time.",
            ha="center", fontsize=9.3, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def hpa(path=None):
    fig, ax = newfig(5.2, 5.6); ax.set_xlim(0, 11.4); ax.set_ylim(0, 11.4)
    steps = [("Hypothalamus", "releases CRH", NAVY),
             ("Anterior pituitary gland", "releases ACTH", TEAL),
             ("Adrenal cortex", "releases cortisol", GOLD)]
    ys = [9.7, 6.9, 4.1]
    for (t, s, c), y in zip(steps, ys):
        box(ax, 4.6, y, 5.6, 1.7, f"{t}\n{s}", c, 11.5 if c != GOLD else 10.5, True)
    arrow(ax, (4.6, 8.8), (4.6, 7.85)); arrow(ax, (4.6, 6.0), (4.6, 5.05))
    ax.text(4.6, 1.7, "Cortisol mobilises energy and modulates\nstress responses across the body.", ha="center",
            fontsize=10, color="#33465C")
    fb = FancyArrowPatch((8.1, 4.1), (8.1, 9.7), connectionstyle="arc3,rad=-0.32",
                         arrowstyle="-|>", mutation_scale=16, color=ROSE, lw=2, linestyle="--")
    ax.add_patch(fb)
    ax.text(9.35, 6.9, "Negative\nfeedback", fontsize=10, weight="bold", color=ROSE, va="center")
    if path: save(fig, path)
    return fig

def zpd(path=None):
    fig, ax = newfig(6.8, 4.8); ax.set_xlim(0, 10); ax.set_ylim(0, 7)
    ax.add_patch(Circle((4.0, 3.6), 1.95, fc=STEEL, ec="white", lw=2, alpha=0.75, zorder=2))
    ax.add_patch(Circle((6.0, 3.6), 1.95, fc=GOLD, ec="white", lw=2, alpha=0.75, zorder=2))
    ax.text(3.1, 3.6, "Actual developmental\nlevel\nindependent performance", ha="center", va="center",
            fontsize=9.8, weight="bold", color="white", zorder=5)
    ax.text(6.9, 3.6, "Potential level\nwith guidance", ha="center", va="center",
            fontsize=9.8, weight="bold", color=NAVY, zorder=5)
    ax.text(5.0, 3.6, "Zone of\nProximal\nDevelopment", ha="center", va="center",
            fontsize=9.5, weight="bold", color=NAVY, zorder=6)
    ax.text(5, 0.55, "Learning is most productive within the ZPD, with scaffolding from a more capable other.",
            ha="center", fontsize=9.3, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def mediation(path=None):
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.9))
    for ax in axes: ax.set_xlim(0, 10); ax.set_ylim(0, 6.4); ax.axis("off")
    ax = axes[0]
    box(ax, 1.9, 3.2, 2.7, 1.3, "X\npredictor", NAVY, 11, True)
    box(ax, 5.1, 5.1, 2.7, 1.3, "M\nmediator", TEAL, 11, True)
    box(ax, 8.1, 3.2, 2.7, 1.3, "Y\noutcome", STEEL, 11, True)
    arrow(ax, (3.3, 3.7), (3.9, 4.8)); arrow(ax, (6.4, 4.6), (7.0, 3.7))
    arrow(ax, (3.3, 2.8), (6.7, 2.8), rad=0.25)
    ax.text(5, 0.5, "Mediation: X influences Y\nthrough M (the mechanism)", ha="center", fontsize=10, weight="bold", color=NAVY)
    ax = axes[1]
    box(ax, 1.9, 3.2, 2.7, 1.3, "X\npredictor", NAVY, 11, True)
    box(ax, 5.1, 5.1, 2.7, 1.3, "Z\nmoderator", GOLD, 11, True)
    box(ax, 8.1, 3.2, 2.7, 1.3, "Y\noutcome", STEEL, 11, True)
    arrow(ax, (3.3, 2.9), (6.7, 2.9), rad=0.25)
    arrow(ax, (5.1, 4.4), (5.1, 3.6), GOLD)
    ax.text(5, 0.5, "Moderation: Z changes the\nstrength of the X → Y relationship", ha="center", fontsize=10, weight="bold", color=NAVY)
    fig.tight_layout()
    if path: save(fig, path)
    return fig

def mixed(path=None):
    fig, ax = newfig(7.2, 5.2); ax.set_xlim(0, 10); ax.set_ylim(0, 7.6)
    rows = [("Convergent parallel", "QUANTITATIVE  +  QUALITATIVE  →  compare & integrate", NAVY),
            ("Explanatory sequential", "QUANTITATIVE  →  QUALITATIVE follow-up  →  explain results", TEAL),
            ("Exploratory sequential", "QUALITATIVE  →  QUANTITATIVE  →  test & measure", GOLD)]
    for i, (t, s, c) in enumerate(rows):
        y = 6.1 - i * 1.95
        box(ax, 5, y, 8.6, 0.62, t, c, 11, True)
        box(ax, 5, y - 0.85, 8.6, 0.85, s, LIGHT, 10, True, NAVY)
    if path: save(fig, path)
    return fig

def dual_process(path=None):
    fig, ax = newfig(7.0, 4.2); ax.set_xlim(0, 10); ax.set_ylim(0, 6.2)
    box(ax, 2.4, 3.4, 4.1, 2.2, "Loss-oriented coping\nconfronting grief\nmissing the person\nprocessing the loss", ROSE, 10.5, True)
    box(ax, 7.6, 3.4, 4.1, 2.2, "Restoration-oriented coping\nadjusting to changes\nnew roles & routines\nmoving forward", TEAL, 10.5, True)
    arrow(ax, (4.5, 3.9), (5.5, 3.9))
    arrow(ax, (5.5, 2.9), (4.5, 2.9))
    ax.text(5, 1.15, "Healthy grieving typically involves flexible oscillation between the two orientations.",
            ha="center", fontsize=9.5, style="italic", color=SLATE)
    if path: save(fig, path)
    return fig

def minority(path=None):
    fig, ax = newfig(7.2, 4.5); ax.set_xlim(0, 10); ax.set_ylim(0, 6.6)
    box(ax, 1.9, 4.4, 3.2, 1.7, "Distal stressors\nprejudice events\ndiscrimination", ROSE, 10.5, True)
    box(ax, 5.1, 4.4, 2.9, 1.7, "Proximal processes\nexpectations of rejection\nvigilance · concealment", NAVY, 10, True)
    box(ax, 8.2, 4.4, 2.9, 1.7, "Strain\npsychological distress\nreduced well-being", STEEL, 10, True)
    arrow(ax, (3.55, 4.4), (3.62, 4.4)); arrow(ax, (6.6, 4.4), (6.72, 4.4))
    box(ax, 5.1, 1.7, 5.2, 1.25, "Protective resources: community connection · identity pride · coping · support", TEAL, 10, True)
    arrow(ax, (5.1, 2.35), (5.4, 3.5), TEAL, rad=0.2, style="--")
    ax.text(6.35, 2.95, "buffering", fontsize=9.5, color=TEAL, weight="bold")
    if path: save(fig, path)
    return fig
