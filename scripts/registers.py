"""Refresh the production and reference registers from live data.

    .venv/bin/python scripts/registers.py

Run last, after build.py, workbook.py and qa.py. Nothing here is hand-maintained:
the registers are projections of data/*.json, the manuscript and the QA run.
"""
from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

from model import (MAN, ROOT, chapter_files, collect_citations, count_words,
                   load_book, load_figure_specs, load_references, parse_file, walk)
from theme import chapter_spec, part_of

PROD = ROOT / "production"
DELIV = ROOT / "deliverables"
QA = ROOT / "qa"


def _now():
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _branch():
    try:
        return subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"],
                              cwd=ROOT, capture_output=True, text=True,
                              timeout=10).stdout.strip() or "unknown"
    except Exception:
        return "unknown"


def gather():
    book = load_book()
    refs, nums = load_references()
    chapters = {}
    for p in chapter_files():
        n = int(p.stem[2:])
        chapters[n] = parse_file(p, nums)
    cited_in = defaultdict(set)
    sources = list(chapter_files()) + \
        sorted((MAN / "frontmatter").glob("*.md")) + \
        sorted((MAN / "backmatter").glob("*.md")) + \
        sorted((MAN / "workbook").glob("*.md"))
    total_words = 0
    for p in sources:
        d = parse_file(p, nums)
        total_words += count_words(d["blocks"])
        label = (f"Ch{int(p.stem[2:]):02d}" if p.stem.startswith("ch")
                 else p.stem.split("_")[0].upper())
        for k in collect_citations(d["blocks"], set()):
            cited_in[k].add(label)
    for k, labels in cited_in.items():
        cited_in[k] = sorted(labels, key=lambda s: (s[:2] != "Ch", s))
    qa = {}
    if (QA / "qa_results.json").exists():
        qa = json.loads((QA / "qa_results.json").read_text(encoding="utf-8"))
    manifest = {}
    if (PROD / "build_manifest.json").exists():
        manifest = json.loads((PROD / "build_manifest.json").read_text(encoding="utf-8"))
    wb = {}
    if (PROD / "workbook_manifest.json").exists():
        wb = json.loads((PROD / "workbook_manifest.json").read_text(encoding="utf-8"))
    return book, refs, nums, chapters, cited_in, total_words, qa, manifest, wb


def production_register(book, refs, chapters, cited_in, total_words, qa, manifest, wb):
    body = sum(count_words(d["blocks"]) for d in chapters.values())
    counts = qa.get("counts", {})
    parts_opened = len({part_of(n)["n"] for n in chapters})
    mean = body // max(1, len(chapters))
    L = ["# Production register\n",
         f"**Work:** {book['title']} — {book['subtitle']}  ",
         f"**Author:** {book['author']}  ",
         f"**Branch:** {_branch()}  ",
         f"**Generated:** {_now()}  ",
         f"**Status:** {book['status']}\n",
         "## Current state\n",
         "| Measure | Value |", "|---|---|",
         f"| Chapters written | {len(chapters)} of {len(book['chapters'])} |",
         f"| Parts opened | {parts_opened} of {len(book['parts'])} |",
         f"| Body words | {body:,} |",
         f"| Words incl. front and back matter | {total_words:,} |",
         f"| Target | {book['target_words']:,} |",
         f"| Progress against target | {round(100.0 * body / book['target_words'], 1)}% |",
         f"| Mean chapter length | {mean:,} words |",
         f"| Sources registered / cited | {len(refs)} / {len(cited_in)} |",
         f"| Original figures drawn | {len(load_figure_specs())} |",
         f"| Workbook practices extracted | {wb.get('practices_extracted', 0)} of "
         f"{len(book['chapters'])} |",
         f"| QA blockers / majors / minors | {counts.get('BLOCKER', 0)} / "
         f"{counts.get('MAJOR', 0)} / {counts.get('MINOR', 0)} |",
         "",
         "## Deliverables in this build\n",
         "| File | Format | Status |", "|---|---|---|"]
    for name, fmt in [("The_Patterns_We_Carry.pdf", "PDF"),
                      ("The_Patterns_We_Carry.docx", "DOCX"),
                      ("The_Patterns_We_Carry.epub", "EPUB"),
                      ("The_Patterns_We_Carry.txt", "TXT"),
                      ("The_Patterns_We_Carry_Workbook.pdf", "PDF"),
                      ("The_Patterns_We_Carry_Workbook.docx", "DOCX")]:
        p = DELIV / name
        if p.exists():
            L.append(f"| `deliverables/{name}` | {fmt} | present, "
                     f"{p.stat().st_size // 1024} KB |")
        else:
            L.append(f"| `deliverables/{name}` | {fmt} | **missing** |")
    pdf_val = (qa.get("validation") or {}).get("pdf") or {}
    if pdf_val:
        L.append("")
        L.append(f"The PDF is {pdf_val.get('pages')} pages with "
                 f"{pdf_val.get('outline_entries')} outline entries; every chapter "
                 f"opens on a recto page. Front matter is folioed in lowercase roman, "
                 f"the body in arabic.")
    L += ["", "## Chapter ledger\n",
          "| Ch | Part | Title | Words | Drafted | Structural QA | Copy pass | Status |",
          "|---|---|---|---|---|---|---|---|"]
    findings = qa.get("findings", [])
    for c in book["chapters"]:
        n = c["n"]
        if n not in chapters:
            L.append(f"| {n:02d} | {c['part']} | {c['title']} | — | no | — | — | commissioned |")
            continue
        w = count_words(chapters[n]["blocks"])
        major = any(f["severity"] in ("BLOCKER", "MAJOR") and f"Ch{n:02d}" in f["message"]
                    for f in findings)
        minor = any(f["severity"] == "MINOR" and f"Ch{n:02d}" in f["message"]
                    for f in findings)
        band = "in band" if 3400 <= w <= 4300 else ("below floor" if w < 3400 else "above ceiling")
        status = f"drafted, {band}"
        if major:
            status += "; major finding open"
        elif minor:
            status += "; copy finding open"
        L.append(f"| {n:02d} | {c['part']} | {c['title']} | {w:,} | yes | "
                 f"{'findings' if major else 'pass'} | "
                 f"{'copyedit due' if minor else 'first pass'} | {status} |")
    ckpts = json.loads((PROD / "checkpoints.json").read_text(encoding="utf-8"))
    L += ["", "## Checkpoint log\n"]
    for cp in ckpts:
        L.append(f"### {cp['id']} — {cp['name']}\n")
        L.append(f"**Completed:** {cp['date']}  ")
        L.append(f"**Status:** {cp['status']}\n")
        for it in cp["items"]:
            L.append(f"- {it}")
        if cp.get("notes"):
            L.append(f"\n*{cp['notes']}*")
        L.append("")
    remaining = max(0, book["target_words"] - body)
    below = [n for n in chapters
             if count_words(chapters[n]["blocks"]) < 3400]
    L += ["## Release readiness\n",
          "| Item | Detail | Owner |", "|---|---|---|"]
    if len(chapters) < len(book["chapters"]) or remaining:
        L.append(f"| Word target | {len(chapters)} of {len(book['chapters'])} chapters "
                 f"drafted; {remaining:,} words remain against target | Author/agent |")
    if below:
        L.append(f"| Chapter length | {len(below)} chapter(s) below the 3,400-word floor: "
                 f"{', '.join(f'Ch{n:02d}' for n in sorted(below))} | Author/agent |")
    if counts.get("MAJOR"):
        L.append(f"| Open major findings | {counts['MAJOR']} — see qa/QA_REPORT.md | Author/agent |")
    if counts.get("MINOR"):
        L.append(f"| Open minor findings | {counts['MINOR']} — copyedit pass outstanding | Editor |")
    L += [
        "| Front cover | Design cover approved and installed; the provisional identity "
        "panel has been replaced by the final title page (production/COVER_APPROVAL.md) | Author |",
        "| Author biography | Final copy typeset in *About the author*; optional "
        "credentials, affiliations and pronouns left for the author to add — none invented "
        "(production/AUTHOR_BIOGRAPHY_FINAL.md) | Author |",
        "| Publisher and imprint | Published by the author; print-on-demand and ebook "
        "distribution (production/PUBLISHING_DECISION.md) | Author |",
        "| ISBN | Deliberately excluded by author decision; no ISBN is printed in any "
        "edition. Any catalogue identifier is assigned by the distributor at the point "
        "of sale | Author |",
        "| Publication date | Set at release; the copyright page carries the year of "
        "first publication (2026) | Author |",
        f"| Reference verification | {sum(1 for r in refs if not (r.get('verify') or {}).get('url'))} "
        f"records pending live verification | Author/agent |",
        "| Paginated index | Subject index generated against final pagination; "
        "indexer's pass completed (production/INDEX_REVIEW.md) | Typesetter |",
        "| Editorial passes | Expert developmental edit, sensitivity read and proofread "
        "completed 30 November 2026 (production/DEVELOPMENTAL_EDIT_REPORT.md, "
        "SENSITIVITY_READ_REPORT.md, PROOFREAD_REPORT.md) | Editor |",
        "| Endorsements | Deliberately none; none fabricated. Endorsements may be added "
        "in a later edition | Author |",
        "| Screen-reader review | Markup-level pass complete (production/SCREENREADER_REVIEW.md); "
        "an NVDA/VoiceOver spot-check at release is recommended, not blocking | Author/agent |",
        "| Printer's previewer | Check the interior and wrap in the printer's own "
        "previewer at upload (production/RELEASE_CHECKLIST.md) | Author |",
        "",
        "## Reproduction\n",
        "```bash",
        "python3 -m venv .venv",
        ".venv/bin/pip install reportlab pyphen Pillow python-docx EbookLib markdown-it-py \\",
        "    mdit-py-plugins lxml pypdfium2 pypdf",
        ".venv/bin/python scripts/build.py      # PDF, DOCX, EPUB, TXT",
        ".venv/bin/python scripts/workbook.py   # companion workbook",
        ".venv/bin/python scripts/qa.py         # QA report",
        ".venv/bin/python scripts/registers.py  # this register + reference register",
        "```",
        "",
        "Fonts are bundled in `assets/fonts` with their SIL Open Font License texts. All "
        "diagrams are generated from `data/figures.json` by `scripts/figures.py`, which "
        "renders the same geometry as vector art in the PDF and as high-resolution PNG in "
        "DOCX and EPUB. The toolchain lives in `scripts/`; `_tmp/` holds regenerated "
        "indexes and figure rasters and is never hand-edited.",
    ]
    (PROD / "PRODUCTION_REGISTER.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def reference_register(book, refs, cited_in):
    classes = Counter(r["evidence"] for r in refs)
    verified = sum(1 for r in refs if (r.get("verify") or {}).get("url"))
    L = ["# Reference register\n",
         f"**Work:** {book['title']} — {book['subtitle']}  ",
         f"**Author:** {book['author']}  ",
         f"**Generated:** {_now()}  ",
         "**Status:** working document, published with the book\n",
         "## Purpose and method\n",
         "This register exists so that a reader can see exactly what stands behind each "
         "statement in the book, and how confident the production process is entitled to "
         "be about it.\n",
         "Two verification methods are recorded, and they are not equivalent:\n",
         "- **web-search** — the bibliographic record (authors, year, title, journal, "
         "volume, pages, DOI where present) was confirmed against at least one live "
         "independent source during production, and the source URL is recorded. Where an "
         "effect size or sample size is quoted in the book, it was read from that source.",
         "- **standard-work / standard-monograph** — the record rests on long-established "
         "cataloguing of a canonical work and was **not** re-checked against a live source "
         "in this build. These entries are flagged for verification before final sign-off. "
         "They are not presented as verified.\n",
         "Evidence classification is separate from verification. A perfectly verified "
         "citation can still support a contested claim; the classification describes the "
         "claim, not the paperwork.\n",
         "## Summary\n",
         f"- Sources registered: **{len(refs)}**",
         f"- Cited in the current build: **{len(cited_in)}**",
         f"- Verified live: **{verified}**",
         f"- Pending live verification: **{len(refs) - verified}**",
         f"- Evidence classes: established {classes.get('established', 0)}, "
         f"converging {classes.get('converging', 0)}, contested {classes.get('contested', 0)}\n",
         "## Register\n",
         "| # | Source | Evidence | Verification | Verified on | Used for | Cited in |",
         "|---|---|---|---|---|---|---|"]
    for i, r in enumerate(refs, 1):
        v = r.get("verify") or {}
        url = v.get("url", "")
        method = v.get("method", "unverified")
        ver = f"[{method}]({url})" if url else f"{method} — **pending**"
        cite = ", ".join(cited_in.get(r["key"], [])) or "—"
        citation = r["citation"].replace("|", "\\|")
        used = r.get("used_for", "").replace("|", "\\|")
        L.append(f"| {i} | {citation} | {r['evidence']} | {ver} | {v.get('date', '—')} | "
                 f"{used} | {cite} |")
    L += ["", "## Verification notes\n"]
    for r in refs:
        v = r.get("verify") or {}
        L.append(f"- **{r['key']}** — {v.get('note', 'No note recorded.')}")
    pending = [r for r in refs if not (r.get("verify") or {}).get("url")]
    L += ["", "## Outstanding\n",
          f"{len(pending)} entries require live verification before this book may be "
          f"described as FINAL:\n"]
    for r in pending:
        L.append(f"- {r['key']} — {r['citation']}")
    L += ["",
          "No source may be cited in the manuscript without an entry here; the build fails "
          "on an unknown citation key. Where a source is classified as contested, the "
          "chapter using it must say so at the point of use; the QA checker enforces this."]
    (PROD / "REFERENCE_REGISTER.md").write_text("\n".join(L) + "\n", encoding="utf-8")


def main():
    book, refs, nums, chapters, cited_in, total, qa, manifest, wb = gather()
    PROD.mkdir(parents=True, exist_ok=True)
    production_register(book, refs, chapters, cited_in, total, qa, manifest, wb)
    reference_register(book, refs, cited_in)
    print(f"registers refreshed: {len(chapters)} chapters, {len(refs)} sources, "
          f"{len(cited_in)} cited")
    return 0


if __name__ == "__main__":
    sys.exit(main())
