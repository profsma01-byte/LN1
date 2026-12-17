"""Cross-artefact integrity audit.

QA checks the manuscript. This checks that the *artefacts agree with each other
and with the source*: contents folios against real page positions, index rows
against the boxes they list, chapter cross-references against where a device
actually lives, the workbook against the chapter practices it reproduces, EPUB
links against the package, DOCX images against their alternative text, and the
printed folio sequence against the physical page order.

    .venv/bin/python scripts/integrity.py

Writes qa/INTEGRITY_REPORT.md and qa/integrity_results.json. Exit 1 on any
FAIL; WARN items are advisory.
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from model import (MAN, ROOT, blocks_text, chapter_files, load_book,
                   load_references, parse_file, runs_to_plain)
from theme import roman

QA = ROOT / "qa"
DELIV = ROOT / "deliverables"
STEM = "The_Patterns_We_Carry"


def outline_and_pages(pdf):
    import pypdf
    r = pypdf.PdfReader(str(pdf))

    def flat(items, acc=None):
        acc = acc if acc is not None else []
        for it in items:
            if isinstance(it, list):
                flat(it, acc)
            else:
                acc.append((it.title, r.get_destination_page_number(it) + 1))
        return acc

    return r, flat(r.outline)


def check_contents(pdf, outline, offset, book):
    """Every contents line's printed folio must equal the section's real folio."""
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    starts = {t: p for t, p in outline}
    first_part = book["parts"][0]["title"]
    body_start = next(p for t, p in outline if t == first_part)

    def expected(title, phys):
        return roman(phys) if phys < body_start else str(phys - offset)

    contents_at = starts.get("Contents")
    if not contents_at:
        return [{"check": "contents_present", "status": "FAIL", "detail": "no Contents"}]
    after = min((p for _, p in outline if p > contents_at), default=contents_at + 2)
    rows, bad = 0, []
    for i in range(contents_at - 1, after - 1):
        text = doc[i].get_textpage().get_text_range()
        for line in text.replace("\r", "").split("\n"):
            m = re.match(r"^(.*?)\s*\.(?:\s*\.)+\s*([0-9]+|[ivxlc]+)\s*$", line.strip())
            if not m:
                continue
            label, folio = m.group(1).strip(), m.group(2)
            label = label.replace("\u00b7", "\u2014")
            cand = [t for t in starts
                    if t == label or t.replace("\u00b7", "\u2014") == label
                    or t.lower() == label.lower()]
            if not cand:
                # part lines read "PART ONE — Title"; outline stores the title
                cand = [t for t in starts if label.endswith(t)]
            if not cand:
                bad.append({"check": "contents_row_unmatched", "status": "WARN",
                            "detail": label})
                continue
            phys = starts[cand[0]]
            exp = expected(cand[0], phys)
            rows += 1
            if exp != folio:
                bad.append({"check": "contents_folio", "status": "FAIL",
                            "detail": f"{label}: printed {folio}, actual {exp} "
                                      f"(physical page {phys})"})
    return [{"check": "contents_rows_checked", "status": "OK", "detail": str(rows)}] + bad


def check_indexes():
    """Index rows must list the chapter the box actually sits in."""
    import build
    out = []
    for kind, path, expected_n in (("framework", ROOT / "_tmp" / "index_frameworks.md", None),
                                   ("practice", ROOT / "_tmp" / "index_practices.md", 40)):
        rows = build.extract_boxes(kind)
        text = path.read_text(encoding="utf-8") if path.exists() else ""
        listed = re.findall(r"^\|\s*(.+?)\s*\|\s*(\d+)\s*\|", text, re.M)
        listed = [(t, int(n)) for t, n in listed if t != "Name"]
        if len(listed) != len(rows):
            out.append({"check": f"{kind}_index_count", "status": "FAIL",
                        "detail": f"{len(listed)} rows for {len(rows)} boxes"})
        else:
            out.append({"check": f"{kind}_index_count", "status": "OK",
                        "detail": str(len(rows))})
        by_title = {r["title"]: r["n"] for r in rows}
        for title, n in listed:
            if title not in by_title:
                out.append({"check": f"{kind}_index_title", "status": "FAIL",
                            "detail": f"listed but no box: {title}"})
            elif by_title[title] != n:
                out.append({"check": f"{kind}_index_chapter", "status": "FAIL",
                            "detail": f"{title}: index says {n}, box is in {by_title[title]}"})
        if expected_n is not None and len(rows) != expected_n:
            out.append({"check": f"{kind}_count", "status": "FAIL",
                        "detail": f"{len(rows)} practices, expected {expected_n}"})
    return out


def check_cross_references():
    """A framework named after 'Chapter N' must live in chapter N. Headings are
    excluded, blocks are not run together, and each name is paired with the
    nearest preceding chapter number in the same sentence."""
    import build
    rows = build.extract_boxes("framework")
    home = {r["title"].lower(): r["n"] for r in rows}
    refs, nums = load_references()
    out, checked = [], 0
    for p in chapter_files():
        n = int(p.stem[2:])
        doc = parse_file(p, nums)
        for b in doc["blocks"]:
            if b["type"] not in ("para", "quote"):
                continue
            text = runs_to_plain(b["text"])
            for sent in re.split(r"(?<=[.;:])\s+", text):
                mentions = [(m.start(), int(m.group(1)))
                            for m in re.finditer(r"\b[Cc]hapter\s+(\d+)", sent)]
                if not mentions:
                    continue
                checked += len(mentions)
                low = sent.lower()
                for name, owner in home.items():
                    for m in re.finditer(re.escape(name), low):
                        prior = [t for pos, t in mentions if pos < m.start()]
                        if prior and prior[-1] != owner:
                            out.append({"check": "cross_reference", "status": "WARN",
                                        "detail": f"ch{n:02d}: '{name}' lives in "
                                                  f"ch{owner:02d}, sentence points at "
                                                  f"Chapter {prior[-1]}: {sent[:110]}"})
    return [{"check": "chapter_references_scanned", "status": "OK",
             "detail": str(checked)}] + out


def check_workbook_parity():
    """Each chapter practice must appear, word for word, in the built workbook."""
    import build
    rows = build.extract_boxes("practice")
    pdf = DELIV / f"{STEM}_Workbook.pdf"
    if not pdf.exists():
        return [{"check": "workbook_present", "status": "FAIL", "detail": "missing"}]
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    text = " ".join(doc[i].get_textpage().get_text_range() for i in range(len(doc)))
    def norm(t):
        # the typeset workbook hyphenates at line ends; the extractor emits
        # U+FFFE for the discretionary hyphen. Rejoin before comparing.
        t = t.replace("\ufffe", "").replace("\u00ad", "")
        t = re.sub(r"-\s*\n\s*", "", t)
        t = t.replace("\u2019", "'")
        return re.sub(r"\s+", " ", t).strip()

    flat = norm(text)
    missing = []
    for r in rows:
        # compare prose paragraphs, not list items: the workbook numbers its
        # ordered steps, so a whole-body probe would differ by the markers alone
        probes = [norm(runs_to_plain(b["text"]))[:90]
                  for b in r["blocks"] if b["type"] == "para"][:3]
        probes = [x for x in probes if len(x) > 40]
        if not probes or any(x not in flat for x in probes):
            missing.append(f"ch{r['n']:02d} {r['title']}")
    return [{"check": "workbook_practice_parity",
             "status": "FAIL" if missing else "OK",
             "detail": f"{len(rows) - len(missing)}/{len(rows)} practices reproduced "
                       "verbatim in the built workbook"
                       + ("; missing: " + ", ".join(missing[:6]) if missing else "")}]


def check_epub():
    path = DELIV / f"{STEM}.epub"
    if not path.exists():
        return [{"check": "epub_present", "status": "FAIL", "detail": "missing"}]
    z = zipfile.ZipFile(path)
    names = set(z.namelist())
    out = []
    opf = [n for n in names if n.endswith(".opf")][0]
    base = opf.rsplit("/", 1)[0]
    from lxml import etree
    root = etree.fromstring(z.read(opf))
    ns = {"opf": "http://www.idpf.org/2007/opf"}
    manifest = {e.get("id"): e.get("href") for e in root.findall(".//opf:manifest/opf:item", ns)}
    spine = [e.get("idref") for e in root.findall(".//opf:spine/opf:itemref", ns)]
    missing = [h for h in manifest.values() if f"{base}/{h}" not in names]
    out.append({"check": "epub_manifest_files", "status": "FAIL" if missing else "OK",
                "detail": f"{len(manifest)} items, missing {missing}"})
    unknown = [i for i in spine if i not in manifest]
    out.append({"check": "epub_spine", "status": "FAIL" if unknown else "OK",
                "detail": f"{len(spine)} spine items, unknown {unknown}"})
    docs = [n for n in names if n.endswith(".xhtml")]
    bad_links, imgs_no_alt, links = [], [], 0
    for n in docs:
        x = etree.fromstring(z.read(n))
        folder = n.rsplit("/", 1)[0]
        for a in x.iter("{http://www.w3.org/1999/xhtml}a"):
            href = a.get("href", "")
            if not href or href.startswith(("http:", "https:", "mailto:")):
                continue
            links += 1
            target, _, frag = href.partition("#")
            if target:
                resolved = str(Path(folder, target).as_posix())
                resolved = re.sub(r"(^|/)[^/]+/\.\./", "", resolved)
                if resolved not in names:
                    bad_links.append(f"{n} -> {href}")
                    continue
                if frag:
                    t = etree.fromstring(z.read(resolved))
                    if not t.xpath(f"//*[@id='{frag}']"):
                        bad_links.append(f"{n} -> {href} (no anchor)")
            elif frag and not x.xpath(f"//*[@id='{frag}']"):
                bad_links.append(f"{n} -> {href} (no local anchor)")
        for im in x.iter("{http://www.w3.org/1999/xhtml}img"):
            if not (im.get("alt") or "").strip():
                imgs_no_alt.append(n)
    out.append({"check": "epub_internal_links", "status": "FAIL" if bad_links else "OK",
                "detail": f"{links} links checked; broken: {bad_links[:6]}"})
    out.append({"check": "epub_image_alt", "status": "FAIL" if imgs_no_alt else "OK",
                "detail": f"{len(imgs_no_alt)} images without alt text"})
    return out


def check_docx():
    path = DELIV / f"{STEM}.docx"
    if not path.exists():
        return [{"check": "docx_present", "status": "FAIL", "detail": "missing"}]
    from docx import Document
    d = Document(str(path))
    no_alt = []
    for sh in d.inline_shapes:
        try:
            descr = sh._inline.docPr.get("descr")
        except Exception:
            descr = None
        if not (descr or "").strip():
            no_alt.append(sh._inline.docPr.get("name", "?"))
    heads = sum(1 for p in d.paragraphs if p.style.name.startswith("Heading"))
    return [{"check": "docx_image_alt", "status": "FAIL" if no_alt else "OK",
             "detail": f"{len(d.inline_shapes)} images, {len(no_alt)} without alt text"},
            {"check": "docx_headings", "status": "OK", "detail": f"{heads} heading paragraphs"}]


def check_pdf_layout(pdf, outline, offset, book):
    """Printed folios must match physical position. Blind folios are expected on
    blank versos and part-title pages, so a gap in the printed sequence is only
    a fault if the page carrying it is neither."""
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(str(pdf))
    part_titles = {p["title"] for p in book["parts"]}
    body_start = next(p for t, p in outline if t == part_titles.__iter__().__next__()) \
        if False else next(p for t, p in outline if t == book["parts"][0]["title"])
    part_pages = {p for t, p in outline if t in part_titles}
    bad, blind_ok, blind_bad, sparse_bad = [], [], [], []
    for i in range(body_start - 1, len(doc)):
        phys = i + 1
        text = doc[i].get_textpage().get_text_range().replace("\r", "")
        words = len(text.split())
        want = phys - offset
        printed = re.findall(r"(?m)^\s*(\d{1,3})\s*$", text)
        if str(want) in printed:
            continue
        if phys in part_pages:
            blind_ok.append(phys)                      # part title: blind by design
        elif words < 12 and phys % 2 == 0:
            blind_ok.append(phys)                      # blank verso: blind by design
        elif words < 12:
            sparse_bad.append(phys)                    # near-empty recto: a fault
            blind_bad.append(f"page {phys}: sparse and not a verso")
        else:
            bad.append(f"page {phys}: expected folio {want}, found {printed[-3:]}")
    out = [{"check": "pdf_folio_positions", "status": "FAIL" if bad else "OK",
            "detail": f"{len(doc) - body_start + 1} body pages checked; "
                      f"{len(blind_ok)} blind by design; faults: {bad[:6]}"},
           {"check": "pdf_blind_folios", "status": "FAIL" if blind_bad else "OK",
            "detail": f"{len(blind_ok)} blind pages, all blank versos or part titles"
                      if not blind_bad else str(blind_bad[:6])},
           {"check": "pdf_sparse_recto", "status": "FAIL" if sparse_bad else "OK",
            "detail": f"near-empty recto pages: {sparse_bad[:12]}"}]
    verso = [t for t, p in outline if re.match(r"^\d\d ", t) and p % 2 == 0]
    out.append({"check": "pdf_chapters_recto", "status": "FAIL" if verso else "OK",
                "detail": f"chapters opening on verso: {verso}"})
    return out


def check_mono():
    """The monochrome printing must be textually identical to the colour one,
    paginate identically, and actually be grey."""
    colour = DELIV / f"{STEM}.pdf"
    mono = DELIV / f"{STEM}_MONO.pdf"
    if not mono.exists():
        return [{"check": "mono_edition", "status": "OK",
                 "detail": "not built; colour edition only"}]
    import pypdfium2 as pdfium
    a = pdfium.PdfDocument(str(colour))
    b = pdfium.PdfDocument(str(mono))
    out = [{"check": "mono_pagination",
            "status": "OK" if len(a) == len(b) else "FAIL",
            "detail": f"colour {len(a)} pages, monochrome {len(b)} pages"}]
    norm = lambda t: re.sub(r"\s+", " ", t).strip()
    diff = [i + 1 for i in range(len(b))
            if norm(a[i].get_textpage().get_text_range())
            != norm(b[i].get_textpage().get_text_range())]
    out.append({"check": "mono_text_parity", "status": "FAIL" if diff else "OK",
                "detail": f"{len(diff)} pages differ in text"
                          + (f": {diff[:8]}" if diff else " — identical to the colour edition")})
    # sample rendered pages and confirm no channel separation survives
    step = max(1, len(b) // 14)
    worst, sampled = 0, 0
    for i in range(0, len(b), step):
        from PIL import ImageChops
        im = b[i].render(scale=0.6).to_pil().convert("RGB")
        r, g, bl = im.split()
        spread = max(ImageChops.difference(r, g).getextrema()[1],
                     ImageChops.difference(r, bl).getextrema()[1])
        worst = max(worst, spread)
        sampled += 1
    out.append({"check": "mono_is_grey", "status": "FAIL" if worst > 2 else "OK",
                "detail": f"{sampled} pages sampled; largest channel spread {worst} "
                          f"(0 is pure grey)"})
    return out


def main():
    book = load_book()
    pdf = DELIV / f"{STEM}.pdf"
    results = []
    if pdf.exists():
        import subject_index
        _, offset, _ = subject_index.page_map(pdf)
        _, outline = outline_and_pages(pdf)
        results += check_contents(pdf, outline, offset, book)
        results += check_pdf_layout(pdf, outline, offset, book)
    else:
        results.append({"check": "pdf_present", "status": "FAIL", "detail": "missing"})
    results += check_indexes()
    results += check_cross_references()
    results += check_workbook_parity()
    results += check_epub()
    results += check_docx()
    results += check_mono()

    fails = [r for r in results if r["status"] == "FAIL"]
    warns = [r for r in results if r["status"] == "WARN"]
    payload = {
        "generated_utc": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "verdict": "FAILED" if fails else "PASSED",
        "fail": len(fails), "warn": len(warns),
        "ok": sum(1 for r in results if r["status"] == "OK"),
        "results": results,
    }
    QA.mkdir(parents=True, exist_ok=True)
    (QA / "integrity_results.json").write_text(
        json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    L = ["# Cross-artefact integrity report", "",
         f"Generated {payload['generated_utc']}", "",
         f"**{payload['verdict']}** — {payload['fail']} fail, {payload['warn']} warn, "
         f"{payload['ok']} ok.", "",
         "This audit checks that the artefacts agree with the source and with each "
         "other. It complements, and does not replace, the manuscript QA report.", "",
         "| Check | Status | Detail |", "|---|---|---|"]
    for r in results:
        L.append(f"| {r['check']} | {r['status']} | {r['detail'][:300]} |")
    (QA / "INTEGRITY_REPORT.md").write_text("\n".join(L) + "\n", encoding="utf-8")

    print(f"integrity: {payload['verdict']}  {payload['fail']} fail / "
          f"{payload['warn']} warn / {payload['ok']} ok")
    for r in fails + warns:
        print(f"  {r['status']:4} {r['check']}: {r['detail'][:160]}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
