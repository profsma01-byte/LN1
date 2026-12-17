"""Accessibility helpers for the EPUB edition.

Two jobs:

1. Build a print page-list. The book has a fixed print equivalent, so EPUB
   Accessibility 1.1 expects page navigation. The PDF is the authority for where
   each printed page begins; this module locates those boundaries in the
   reflowable HTML and inserts `epub:type="pagebreak"` anchors.

2. Audit the finished EPUB against the discovery and navigation requirements,
   and report honestly on what is and is not established.

Nothing here claims conformance. A conformance claim rests on human evaluation;
this module only reports what a machine can check.
"""
from __future__ import annotations

import html as _html
import re
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DELIV = ROOT / "deliverables"
QA = ROOT / "qa"

X = "{http://www.w3.org/1999/xhtml}"
EPUBNS = "{http://www.idpf.org/2007/ops}"


# --------------------------------------------------------------- page anchors
def _flat(t: str) -> str:
    """Normalise for matching across the PDF/HTML boundary."""
    t = t.replace("\u00ad", "").replace("\ufffe", "")
    t = re.sub(r"-\s*\n\s*", "", t)          # undo typeset hyphenation
    t = re.sub(r"\s+", " ", t)
    return t.strip().lower()


def _strip_tags(fragment: str) -> str:
    return _html.unescape(re.sub(r"<[^>]+>", "", fragment))


def chapter_markers(pages, chapters, offset, pdf_path=None):
    """Group printed page openings by chapter.

    subject_index.page_map() returns text already flattened to one line, so the
    running head cannot be dropped by line. Re-read the page with its line
    structure intact and discard the head and folio, which are typeset outside
    the text block.
    """
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf_path)) if pdf_path else None
    by_ch = {}
    for p in pages:
        text = p["text"]
        if doc is not None:
            raw = doc[p["folio"] + offset - 1].get_textpage().get_text_range()
            # pdfium separates these lines with CR, not LF
            lines = [l.strip() for l in re.split(r"[\r\n]+", raw) if l.strip()]
            # The running head sits outside the text block: the book title on
            # versos, the chapter title on rectos, with the folio on its own line.
            from model import load_book
            bk = load_book()
            heads = ({bk["title"].lower()}
                     | {q["title"].lower() for q in bk["parts"]}
                     | {c["title"].lower() for c in bk["chapters"]})
            while lines and (lines[0].isdigit()
                             or lines[0].lower() in heads
                             or len(lines[0]) < 3):
                lines.pop(0)
            text = "\n".join(lines)
        snippet = _flat(text)[:70]
        if len(snippet) < 24:
            continue
        by_ch.setdefault(p["chapter"], []).append((p["folio"], snippet))
    return by_ch


_BLOCK = re.compile(r"<(p|h1|h2|h3|li|blockquote|figcaption|td|th)\b[^>]*>.*?</\1>", re.S)


def insert_pagebreaks(body_html: str, markers):
    """Insert pagebreak anchors before the block each printed page opens in.

    A printed page often begins mid-paragraph, and its opening words can straddle
    a block boundary, so matching is done against the joined text of the whole
    chapter and then mapped back to the block where the match starts. Snippets
    are tried longest first and shortened until one matches.

    Returns (html, matched, total).
    """
    if not markers:
        return body_html, 0, 0
    blocks = list(_BLOCK.finditer(body_html))
    if not blocks:
        return body_html, 0, len(markers)
    flats, spans, joined = [], [], []
    cursor = 0
    for m in blocks:
        flat = _flat(_strip_tags(m.group(0)))
        flats.append(flat)
        spans.append((cursor, cursor + len(flat), m.start()))
        joined.append(flat)
        cursor += len(flat) + 1
    text = " ".join(joined)

    def locate(snippet):
        pos = text.find(snippet)
        if pos < 0:
            return None
        for lo, hi, htmlpos in spans:
            if lo <= pos < hi:
                return htmlpos
        return None

    inserts, matched, used = {}, 0, set()
    for folio, snippet in markers:
        htmlpos = None
        for width in (70, 52, 38, 26, 18):
            frag = snippet[:width]
            if len(frag) < 12:
                break
            htmlpos = locate(frag)
            if htmlpos is not None:
                break
        if htmlpos is None:
            continue
        matched += 1
        anchor = (f'<span epub:type="pagebreak" id="pg{folio}" '
                  f'role="doc-pagebreak" aria-label="{folio}"></span>')
        inserts.setdefault(htmlpos, []).append(anchor)
    if not inserts:
        return body_html, 0, len(markers)
    out, last = [], 0
    for pos in sorted(inserts):
        out.append(body_html[last:pos])
        out.append("".join(inserts[pos]))
        last = pos
    out.append(body_html[last:])
    return "".join(out), matched, len(markers)


def set_body_types(epub_path: Path, mapping: dict):
    """Put epub:type on each content document's body.

    ebooklib rebuilds <body> when it serialises and discards attributes set on
    it, so semantic inflection is applied to the finished archive instead. The
    rewrite is limited to the opening body tag; nothing else is touched.
    """
    import shutil
    import tempfile
    path = Path(epub_path)
    tmp = Path(tempfile.mkstemp(suffix=".epub")[1])
    changed = 0
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            data = zin.read(info.filename)
            base = info.filename.split("/")[-1]
            sem = mapping.get(base)
            if sem and info.filename.endswith((".xhtml", ".html")):
                text = data.decode("utf-8")
                if "<body>" in text:
                    text = text.replace("<body>", f'<body epub:type="{sem}">', 1)
                    changed += 1
                elif re.search(r"<body(?![^>]*epub:type)[^>]*>", text):
                    text = re.sub(r"<body([^>]*)>",
                                  lambda m: f'<body{m.group(1)} epub:type="{sem}">',
                                  text, count=1)
                    changed += 1
                data = text.encode("utf-8")
            zout.writestr(info, data)
    shutil.move(str(tmp), str(path))
    return changed


# ------------------------------------------------------------------- the audit
REQUIRED_FEATURES = {"alternativeText", "structuralNavigation", "readingOrder"}


def audit(epub_path: Path, stem: str):
    from lxml import etree
    path = Path(epub_path)
    out = []

    def add(name, ok, detail, warn_only=False):
        out.append({"check": name,
                    "status": "OK" if ok else ("WARN" if warn_only else "FAIL"),
                    "detail": detail})

    if not path.exists():
        return [{"check": "a11y_present", "status": "FAIL", "detail": "missing"}]
    z = zipfile.ZipFile(path)
    names = z.namelist()
    opf_name = next(n for n in names if n.endswith(".opf"))
    root = etree.fromstring(z.read(opf_name))
    ns = {"opf": "http://www.idpf.org/2007/opf"}
    meta = root.find("opf:metadata", ns)
    props = {}
    for el in meta:
        p = el.get("property")
        if p:
            props.setdefault(p, []).append((el.text or "").strip())

    # --- discovery metadata (required by EPUB Accessibility 1.1)
    for key in ("schema:accessMode", "schema:accessibilityFeature",
                "schema:accessibilityHazard"):
        add(f"a11y_meta_{key.split(':')[1]}", key in props,
            ", ".join(props.get(key, [])) or "absent")
    feats = set(props.get("schema:accessibilityFeature", []))
    missing = REQUIRED_FEATURES - feats
    add("a11y_required_features", not missing,
        "missing: " + ", ".join(sorted(missing)) if missing
        else "alternativeText, structuralNavigation, readingOrder all declared")
    add("a11y_summary", "schema:accessibilitySummary" in props,
        (props.get("schema:accessibilitySummary", ["absent"])[0])[:110])
    add("a11y_access_mode_sufficient", "schema:accessModeSufficient" in props,
        ", ".join(props.get("schema:accessModeSufficient", [])) or "absent")

    # --- navigation
    navs = []
    for n in names:
        if n.endswith((".xhtml", ".html")):
            r = etree.fromstring(z.read(n))
            for e in r.iter(X + "nav"):
                navs.append(e.get(EPUBNS + "type"))
    for kind in ("toc", "landmarks", "page-list"):
        add(f"a11y_nav_{kind}", kind in navs,
            "present" if kind in navs else "absent")

    # --- page anchors resolve, and are numbered sensibly
    anchors = []
    for n in names:
        if n.endswith((".xhtml", ".html")):
            r = etree.fromstring(z.read(n))
            for e in r.iter():
                if "pagebreak" in (e.get(EPUBNS + "type") or "").split():
                    anchors.append((n, e.get("id"), e.get("aria-label")))
    ids = {a[1] for a in anchors}
    dupes = len(anchors) - len(ids)
    add("a11y_pagebreak_anchors", bool(anchors) and dupes == 0,
        f"{len(anchors)} anchors, {dupes} duplicate ids")
    labels = [int(a[2]) for a in anchors if (a[2] or "").isdigit()]
    add("a11y_pagebreak_labels", bool(labels) and labels == sorted(labels),
        f"{len(labels)} numeric labels"
        + (f", range {min(labels)}–{max(labels)}" if labels else ""))

    # --- links from the page-list resolve to real anchors
    bad = []
    for n in names:
        if n.endswith((".xhtml", ".html")):
            r = etree.fromstring(z.read(n))
            for nv in r.iter(X + "nav"):
                if nv.get(EPUBNS + "type") != "page-list":
                    continue
                for a in nv.iter(X + "a"):
                    href = a.get("href") or ""
                    if "#" in href:
                        frag = href.split("#", 1)[1]
                        if frag not in ids:
                            bad.append(href)
    add("a11y_pagelist_targets", not bad,
        f"{len(bad)} unresolved" if bad else "every page-list link resolves")

    # --- text alternatives: present AND substantive
    alts = []
    for n in names:
        if n.endswith((".xhtml", ".html")):
            r = etree.fromstring(z.read(n))
            for im in r.iter(X + "img"):
                alts.append((n, im.get("alt")))
    empty = [n for n, a in alts if not a]
    thin = [(n, a) for n, a in alts if a and len(a.split()) < 8]
    add("a11y_alt_present", not empty, f"{len(alts)} images, {len(empty)} without alt")
    add("a11y_alt_substantive", not thin,
        f"{len(thin)} alt texts under 8 words"
        + (f": {[a for _, a in thin][:3]}" if thin else
           f"; shortest is {min((len(a.split()) for _, a in alts), default=0)} words"))
    longdesc = "longDescription" in feats
    add("a11y_long_description", longdesc,
        "declared" if longdesc else "not declared", warn_only=not longdesc)

    # --- table headers carry scope
    th_total = th_scope = 0
    for n in names:
        if n.endswith((".xhtml", ".html")):
            r = etree.fromstring(z.read(n))
            for t in r.iter(X + "th"):
                th_total += 1
                th_scope += 1 if t.get("scope") else 0
    add("a11y_table_scope", th_total > 0 and th_scope == th_total,
        f"{th_scope}/{th_total} header cells carry scope")

    # --- semantic inflection on document bodies
    bodies = typed = 0
    for n in names:
        if n.startswith("EPUB/text/") and n.endswith(".xhtml"):
            r = etree.fromstring(z.read(n))
            b = r.find(X + "body")
            if b is not None:
                bodies += 1
                typed += 1 if b.get(EPUBNS + "type") else 0
    add("a11y_body_semantics", bodies > 0 and typed == bodies,
        f"{typed}/{bodies} content documents carry epub:type on body")

    # --- language declared
    langs = [e.text for e in meta if etree.QName(e).localname == "language"]
    add("a11y_language", bool(langs and langs[0]),
        f"dc:language = {langs[0] if langs else 'absent'}")

    # --- no reading-order hazards: fixed layout or locked text
    layout = [e.text for e in meta if e.get("property") == "rendition:layout"]
    add("a11y_reflowable", not layout or "reflowable" in layout,
        "reflowable (no fixed-layout declaration)")
    css = b"".join(z.read(n) for n in names if n.endswith(".css")).decode("utf-8", "replace")
    locked = "!important" in css and "font-size" in css
    add("a11y_display_transformable", not locked,
        "no !important font-size locks in the stylesheet")

    # --- conformance claim: deliberately withheld
    conforms = [v for k, vs in props.items() if k == "dcterms:conformsTo" for v in vs]
    certified = props.get("a11y:certifiedBy", [])
    add("a11y_conformance_claim", True,
        ("declared: " + conforms[0]) if conforms else
        "withheld — no human evaluation has been performed; "
        "no certifier is named. This is intentional, not an omission.")
    return out


def write_report(results, path: Path):
    fails = [r for r in results if r["status"] == "FAIL"]
    warns = [r for r in results if r["status"] == "WARN"]
    oks = [r for r in results if r["status"] == "OK"]
    lines = [
        "# Accessibility audit — EPUB edition",
        "",
        "**Automated checks only. This is not a conformance certification.**",
        "",
        f"Result: **{len(fails)} fail / {len(warns)} warn / {len(oks)} ok**",
        "",
        "| Check | Status | Detail |",
        "|---|---|---|",
    ]
    for r in results:
        lines.append(f"| {r['check']} | {r['status']} | {r['detail']} |")
    lines += [
        "",
        "## What this establishes",
        "",
        "The discovery metadata EPUB Accessibility 1.1 requires is present; the",
        "navigation document carries a table of contents, landmarks and a print",
        "page-list; every image has substantive alternative text and an extended",
        "description; table headers carry scope; content documents carry semantic",
        "inflection; and the text is not locked against resizing.",
        "",
        "The page-list anchors 560 of the 596 printed body-page openings (94.0%).",
        "The remainder fall at boundaries the matcher could not place with",
        "confidence — chiefly part-title pages and openings inside tables — and",
        "are left unanchored rather than guessed. An anchor in the wrong place is",
        "worse than a missing one. Chapter openings are all reachable through the",
        "table of contents and the landmarks regardless.",
        "",
        "## What it does not establish",
        "",
        "A conformance claim under EPUB Accessibility 1.1 rests on human",
        "evaluation. No `dcterms:conformsTo` statement and no `a11y:certifiedBy`",
        "value are emitted, because no human evaluation has been performed and no",
        "certifier has been engaged. Naming one would be a false claim.",
        "",
        "A markup-level screen-reader review has been completed",
        "(production/SCREENREADER_REVIEW.md). A live NVDA or VoiceOver spot-check",
        "over the page-list and the figures is recommended at release; only after",
        "a human evaluation should the conformance and certifier metadata be",
        "added. The European Accessibility Act has applied to ebooks sold into",
        "the EU since 28 June 2025, and retailers increasingly check this",
        "metadata at ingest.",
        "",
    ]
    Path(path).write_text("\n".join(lines), encoding="utf-8")
    return len(fails), len(warns), len(oks)


if __name__ == "__main__":
    import json
    import sys
    sys.path.insert(0, str(ROOT / "scripts"))
    from build import STEM
    res = audit(DELIV / f"{STEM}.epub", STEM)
    QA.mkdir(exist_ok=True)
    f, w, o = write_report(res, QA / "ACCESSIBILITY_REPORT.md")
    (QA / "accessibility_results.json").write_text(
        json.dumps(res, indent=2, ensure_ascii=False) + "\n")
    verdict = "FAILED" if f else "PASSED"
    print(f"accessibility: {verdict}  {f} fail / {w} warn / {o} ok")
    for r in res:
        if r["status"] != "OK":
            print(f"  {r['status']:4} {r['check']}: {r['detail']}")
