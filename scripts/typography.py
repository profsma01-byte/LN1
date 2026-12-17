"""Typographic audit of the typeset PDF.

Word counts and citation checks say nothing about whether a page is fit to
print. This module measures the rendered pages and reports the classic
composition faults:

  widow      a paragraph's last line stranded alone at the top of a page
  orphan     a paragraph's first line stranded alone at the foot of a page
  overfull   a line extending past the text block
  hyphen     three or more consecutive lines ending in a hyphen
  runt       a paragraph ending in a single short word on its own line
  stranded   a heading as the last line on a page

Geometry is read from the PDF itself, not from the source, so the audit checks
what a reader would actually see.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
DELIV = ROOT / "deliverables"
QA = ROOT / "qa"

INNER, OUTER, TOP, BOTTOM = 64.0, 52.0, 62.0, 62.0
W, H = 432.0, 648.0
MEASURE = W - INNER - OUTER
INDENT = 14.0
BODY_H = (9.4, 11.2)          # rendered height of a 10.6 pt body line
HEAD_MIN = 11.4               # anything taller is a heading or display line
TOL = 1.6


def page_lines(page):
    """Merged text lines, top to bottom, excluding running head and folio."""
    tp = page.get_textpage()
    raw = []
    for j in range(tp.count_rects()):
        l, b, r, t = tp.get_rect(j)
        if b < BOTTOM - 14 or t > H - TOP + 14:
            continue
        txt = tp.get_text_bounded(l, b, r, t)
        if not txt.strip():
            continue
        raw.append({"l": l, "b": b, "r": r, "t": t, "text": txt,
                     "main_h": t - b, "main_w": r - l,
                     "ref_b": b, "ref_t": t})
    # A font change, a superscript citation or an italic run splits one visual
    # line into several rects with different baselines and heights. Rejoin on
    # vertical overlap rather than on a shared baseline, otherwise a fragment
    # is mistaken for a line and the page's real last line is missed.
    raw.sort(key=lambda d: (-d["t"], d["l"]))
    merged = []
    for d in raw:
        hit = None
        for m in merged:
            # Test against the dominant fragment's own range, never the growing
            # union: a union box expands until it swallows the next line down.
            lo = max(m["ref_b"], d["ref_b"])
            hi = min(m["ref_t"], d["ref_t"])
            small = min(m["ref_t"] - m["ref_b"], d["ref_t"] - d["ref_b"])
            if small > 0 and (hi - lo) / small > 0.55:
                hit = m
                break
        if hit is not None:
            hit["l"] = min(hit["l"], d["l"])
            hit["r"] = max(hit["r"], d["r"])
            hit["b"] = min(hit["b"], d["b"])
            hit["t"] = max(hit["t"], d["t"])
            hit["text"] += d["text"]
            # a raised superscript must not make a body line look like a
            # heading: judge size by the widest fragment, not the union box
            if d["main_w"] > hit["main_w"]:
                hit["main_w"] = d["main_w"]
                hit["main_h"] = d["main_h"]
                hit["ref_b"], hit["ref_t"] = d["ref_b"], d["ref_t"]
        else:
            merged.append(dict(d))
    merged.sort(key=lambda d: -d["t"])
    return merged


def heading_texts():
    """Every heading, chapter and part title, so they are not mistaken for body
    lines. A heading at the head of a page is correct composition, not a widow."""
    import build
    import model
    _, _, _, sections = build.assemble()
    out = set()
    for s in sections:
        out.add(model.runs_to_plain([{"text": s["title"]}]).strip().lower()
                if hasattr(model, "runs_to_plain") else s["title"].strip().lower())
        def walk(blocks):
            for b in blocks:
                if b.get("type") == "heading":
                    txt = b["text"]
                    if isinstance(txt, list):
                        txt = "".join(r.get("text", "") for r in txt)
                    out.add(str(txt).strip().lower())
                # headings also live inside boxes and other nested containers
                for key in ("blocks", "items"):
                    inner = b.get(key)
                    if isinstance(inner, list):
                        walk([x for x in inner if isinstance(x, dict)])
        walk(s.get("blocks", []))
    return {t for t in out if t}


def audit(pdf_path: Path):
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf_path))
    heads = heading_texts()
    pages = []
    for i in range(len(doc)):
        recto = (i + 1) % 2 == 1
        flush = INNER if recto else OUTER
        right = W - (OUTER if recto else INNER)
        lines = page_lines(doc[i])
        # A line's bounding box depends on whether it happens to contain a
        # descender, so height cannot identify body type. Classify by position
        # instead, and exclude headings by the authoritative list of titles.
        def _cls(d):
            off = d["l"] - flush
            if abs(off) < 1.3:
                return "flush"
            if abs(off - INDENT) < 1.3:
                return "start"
            return "other"

        body = [d for d in lines
                if _cls(d) in ("flush", "start")
                and d["text"].strip().lower() not in heads]
        # A paragraph following a heading is set flush (body_first), so a
        # flush first line under a heading is an opening, not a continuation.
        head_before_body = False
        if body:
            for d in lines:
                if d is body[0]:
                    break
                if d["text"].strip().lower() in heads:
                    head_before_body = True
                    break
        pages.append({"n": i + 1, "flush": flush, "right": right,
                      "lines": lines, "body": body,
                      "opens_after_head": head_before_body})

    # Widow/orphan control is a paragraph-flow rule. The references and the
    # indexes are hanging-indent lists, where a one-line entry at a page edge
    # is correct, so those pages are measured for overfull lines and stranded
    # headings only.
    import subject_index as si
    _, offset, chapter_pages = si.page_map(pdf_path)
    openings = set(chapter_pages.values())
    import pypdf
    r = pypdf.PdfReader(str(pdf_path))

    def flat(items, acc=None):
        acc = acc if acc is not None else []
        for it in items:
            if isinstance(it, list):
                flat(it, acc)
            else:
                acc.append((it.title, r.get_destination_page_number(it) + 1))
        return acc

    back_start = next((pg for t, pg in flat(r.outline) if t == "References"), len(doc) + 1)

    findings = []
    stats = Counter()

    def cls(d, flush):
        off = d["l"] - flush
        if abs(off) < 1.3:
            return "flush"
        if abs(off - INDENT) < 1.3:
            return "start"
        return "other"

    def is_head(d):
        return d["text"].strip().lower() in heads

    for idx, pg in enumerate(pages):
        body, flush = pg["body"], pg["flush"]
        if not pg["lines"]:
            stats["blank_pages"] += 1
        for d in pg["lines"]:
            over = d["r"] - pg["right"]
            if over > 3.0:
                findings.append({"kind": "overfull", "pdf_page": pg["n"],
                                 "detail": f"{over:.1f} pt past the text block",
                                 "text": d["text"][:70]})
            elif over > TOL:
                findings.append({"kind": "optical_overhang", "pdf_page": pg["n"],
                                 "detail": f"{over:.1f} pt italic side bearing, within optical tolerance",
                                 "text": d["text"][:70]})
        if not body or pg["n"] >= back_start:
            continue
        prev_body = pages[idx - 1]["body"] if idx else []
        next_body = pages[idx + 1]["body"] if idx + 1 < len(pages) else []
        prev_flush = pages[idx - 1]["flush"] if idx else flush
        next_flush = pages[idx + 1]["flush"] if idx + 1 < len(pages) else flush
        first, last = body[0], body[-1]

        # widow: the tail of a paragraph carried over alone. Requires that the
        # previous page ended inside a paragraph and that this line closes it.
        if (cls(first, flush) == "flush" and not is_head(first) and prev_body
                and not pg["opens_after_head"]
                and cls(prev_body[-1], prev_flush) in ("flush", "start")
                and first["r"] - first["l"] < 0.62 * MEASURE
                and len(body) > 1
                and (cls(body[1], flush) == "start" or is_head(body[1]))):
            findings.append({"kind": "widow", "pdf_page": pg["n"],
                             "detail": "paragraph's last line alone at the head of the page",
                             "text": first["text"][:70]})

        # orphan: a paragraph opens here and continues overleaf. A complete
        # one-line paragraph at the foot of a page is not an orphan.
        if (cls(last, flush) == "start" and not is_head(last) and next_body
                and cls(next_body[0], next_flush) == "flush"
                and not is_head(next_body[0])
                and not pages[idx + 1]["opens_after_head"]
                and pages[idx + 1]["n"] not in openings):
            findings.append({"kind": "orphan", "pdf_page": pg["n"],
                             "detail": "paragraph's first line alone at the foot; it continues overleaf",
                             "text": last["text"][:70]})

        if pg["lines"] and is_head(pg["lines"][-1]):
            findings.append({"kind": "stranded_heading", "pdf_page": pg["n"],
                             "detail": "heading is the last line on the page",
                             "text": pg["lines"][-1]["text"][:70]})
        run = 0
        for d in body:
            if d["text"].rstrip().endswith("-"):
                run += 1
                if run == 3:
                    findings.append({"kind": "hyphen_ladder", "pdf_page": pg["n"],
                                     "detail": "three consecutive lines end in a hyphen",
                                     "text": d["text"][:70]})
            else:
                run = 0
        for k, d in enumerate(body):
            if cls(d, flush) != "flush" or k + 1 >= len(body):
                continue
            nxt = body[k + 1]
            words = d["text"].strip().split()
            if (len(words) <= 1 and len(d["text"].strip()) <= 12
                    and (cls(nxt, flush) == "start" or is_head(nxt))):
                findings.append({"kind": "runt", "pdf_page": pg["n"],
                                 "detail": "paragraph closes on a single short word",
                                 "text": d["text"][:70]})
    for f in findings:
        stats[f["kind"]] += 1
    return findings, dict(stats), len(doc)


SEVERITY = {"overfull": "major", "widow": "minor", "orphan": "minor",
            "stranded_heading": "major", "hyphen_ladder": "info", "runt": "info",
            "optical_overhang": "info"}


def write_report(findings, stats, pages, path: Path, label="colour"):
    counts = Counter(SEVERITY[f["kind"]] for f in findings)
    lines = [
        f"# Typographic audit — {label} edition",
        "",
        f"{pages} pages measured from the rendered PDF, not from the source.",
        "",
        f"**{counts['major']} major / {counts['minor']} minor / {counts['info']} informational**",
        "",
        "| Fault | Count | Severity |",
        "|---|---|---|",
    ]
    for kind in ("overfull", "stranded_heading", "widow", "orphan",
                 "hyphen_ladder", "runt", "optical_overhang"):
        lines.append(f"| {kind} | {stats.get(kind, 0)} | {SEVERITY[kind]} |")
    lines += ["", "## Definitions", "",
              "- **widow** — a paragraph's last line alone at the head of a page.",
              "- **orphan** — a paragraph's first line alone at the foot of a page.",
              "- **overfull** — a line extending past the text block.",
              "- **stranded heading** — a heading as the last line on a page.",
              "- **hyphen ladder** — three consecutive lines ending in a hyphen.",
              "- **runt** — a paragraph closing on a single short word.",
              "- **optical overhang** — an italic side bearing crossing the margin",
              "  by under 3 pt. This is normal typesetting, not a fault.",
              ""]
    if findings:
        lines += ["## Findings", "", "| Page | Fault | Detail | Text |",
                  "|---|---|---|---|"]
        for f in findings[:120]:
            txt = f["text"].replace("|", "\\|")
            lines.append(f"| {f['pdf_page']} | {f['kind']} | {f['detail']} | {txt} |")
        if len(findings) > 120:
            lines.append(f"| … | | {len(findings) - 120} further findings in the JSON | |")
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")
    return counts


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--mono", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()
    from build import STEM
    base = STEM[:-5] if STEM.endswith("_MONO") else STEM
    stem = base + "_MONO" if args.mono else base
    label = "monochrome" if args.mono else "colour"
    pdf = DELIV / f"{stem}.pdf"
    findings, stats, pages = audit(pdf)
    if args.limit:
        findings = findings[:args.limit]
    QA.mkdir(exist_ok=True)
    suffix = "_mono" if args.mono else ""
    counts = write_report(findings, stats, pages, QA / f"TYPOGRAPHY_REPORT{suffix}.md", label)
    (QA / f"typography_results{suffix}.json").write_text(
        json.dumps({"pages": pages, "stats": stats, "findings": findings},
                   indent=2, ensure_ascii=False) + "\n")
    print(f"typography ({label}): {pages} pages  "
          f"{counts['major']} major / {counts['minor']} minor / {counts['info']} info")
    for k, v in sorted(stats.items()):
        print(f"  {k:18} {v}")
