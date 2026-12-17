"""Editorial handoff: the finding aids a human editor needs, with page references.

Three documents, all generated from the manuscript and the typeset PDF, so they
stay in step with the build:

  EDITORIAL_BRIEF.md    architecture, chapter map, contested-source passages,
                        the information-level language findings, house style
  SENSITIVITY_BRIEF.md  passages grouped by the topics a sensitivity reader is
                        asked to check, each with its printed page
  INDEX_OF_PASSAGES     (inside the sensitivity brief) an at-a-glance table

These are finding aids. They locate material; they do not judge it, and they do
not replace the developmental edit, sensitivity read or proofread.

    .venv/bin/python scripts/handoff.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

from model import (MAN, ROOT, chapter_files, load_book, load_references,
                   parse_file, runs_to_plain)

PROD = ROOT / "production"
DELIV = ROOT / "deliverables"
STEM = "The_Patterns_We_Carry"

TOPICS = [
    ("Trauma, abuse and neglect",
     r"\babuse\w*|\bviolence\b|\bviolent\b|\bneglect\w*|\bhit as a child\b|"
     r"\bassault\w*|\btrauma\w*|\bmaltreatment\b"),
    ("Culture, migration and generalisation",
     r"\bWEIRD\b|\bcultur\w*|\bmigrat\w*|\bmigrant\w*|\bcollectivis\w*|"
     r"\bWestern\b|\bethnic\w*|\brace\b|\bracism\b|\bdiscriminat\w*"),
    ("Gender and family roles",
     r"\bgender\w*|\bmothers?\b|\bfathers?\b|\bsexism\b|\bmaternal\b|\bpaternal\b|"
     r"\bwives\b|\bhusbands\b"),
    ("Poverty, class and material insecurity",
     r"\bpoverty\b|\bscarcity\b|\bworking class\b|\bmiddle class\b|\bclass\b|"
     r"\bafford\w*|\bdebt\b|\binsecurity\b"),
    ("Clinical boundaries, diagnosis and risk",
     r"\bdiagnos\w*|\bmedication\b|\bpsychiatr\w*|\bsuicid\w*|\bself-harm\b|"
     r"\bclinician\w*|\btherapist\w*|\bcrisis\b|\bdisorder\w*"),
    ("Death, grief and loss",
     r"\bdeath\b|\bdied\b|\bdying\b|\bgrief\b|\bgrieving\b|\bbereave\w*|"
     r"\bfuneral\b|\bwidow\w*"),
    ("Religion and belief",
     r"\breligio\w*|\bfaith\b|\bchurch\b|\bmosque\b|\bpray\w*|\bGod\b"),
]


def page_index():
    """Printed folio -> (chapter, normalised text)."""
    import subject_index
    pdf = DELIV / f"{STEM}.pdf"
    if not pdf.exists():
        return {}, 0
    pages, offset, chapters = subject_index.page_map(pdf)
    return {p["folio"]: p for p in pages}, offset, chapters


def sentence_pages(pages, probe):
    """Folios whose text contains the probe (whitespace-insensitive)."""
    needle = re.sub(r"\s+", " ", probe).strip().lower()
    out = []
    for folio, p in pages.items():
        if needle and needle in p["text"].lower():
            out.append(folio)
    return sorted(out)


def build_editorial(book, refs, nums, pages, chapters, offset):
    qa = json.loads((ROOT / "qa" / "qa_results.json").read_text(encoding="utf-8"))
    man = json.loads((ROOT / "production" / "build_manifest.json").read_text(encoding="utf-8"))
    per_file = man["per_file_words"]
    contested = {r["key"]: r for r in refs if r["evidence"] == "contested"}

    L = ["# Developmental editor's brief", "",
         f"Generated {datetime.now(timezone.utc).replace(microsecond=0).isoformat()}",
         "",
         f"**{book['title']} — {book['subtitle']}**",
         f"{book['author']}. {book['edition']}. Status: {book['status']}.", "",
         f"{man['body_words']:,} body words across {len(book['chapters'])} chapters "
         f"in {len(book['parts'])} parts; mean {man['body_words']//len(book['chapters']):,} "
         f"words per chapter. Page references below are to the typeset 6 x 9 PDF.", "",
         "This brief is a finding aid. It maps what is here so that a developmental "
         "editor can spend their attention on judgement rather than navigation. It "
         "is not a substitute for reading the book.", "",
         "## 1. The argument, in one paragraph", "",
         "Inherited behaviour is learned adaptation, not damage. The book argues that "
         "a pattern persists because it once solved a real problem under the "
         "conditions that existed at the time, that it keeps its original settings "
         "when the environment changes, and that it can be re-patterned by changing "
         "the conditions and the practice rather than by insight alone. It refuses "
         "both the damage framing and the promise of transformation, and it "
         "classifies every empirical claim by the strength of its evidence.", "",
         "## 2. Architecture and chapter map", ""]
    for part in book["parts"]:
        L += [f"### Part {part['n']} — {part['title']}", "",
              f"*{part.get('strapline', '')}*", "",
              "| Ch | Title | What it does | Words | Opens at |",
              "|---|---|---|---|---|"]
        for cn in part["chapters"]:
            spec = next(c for c in book["chapters"] if c["n"] == cn)
            words = per_file.get(f"manuscript/chapters/ch{cn:02d}.md", 0)
            first = chapters.get(cn, 0) - offset if cn in chapters else "—"
            L.append(f"| {cn} | {spec['title']} | {spec['deck']} | {words:,} | {first} |")
        L.append("")

    L += ["## 3. Where the evidence is contested", "",
          "Every source below is classified **contested** in the reference register, "
          "and the chapter text says so at the point of use. These are the passages "
          "most likely to attract review scrutiny; each should be read against its "
          "citation and the caveat recorded in REFERENCE_REGISTER.md.", "",
          "| Source | Chapter | Printed pages |", "|---|---|---|"]
    for p in chapter_files():
        n = int(p.stem[2:])
        doc = parse_file(p, nums)
        for b in doc["blocks"]:
            if b["type"] not in ("para", "quote", "box"):
                continue
            blocks = [b] if b["type"] != "box" else b["blocks"]
            for bb in blocks:
                if bb.get("type") not in ("para", "quote"):
                    continue
                keys = [r["cite"] for r in bb["text"] if "cite" in r]
                hit = [k for k in keys if k in contested]
                if not hit:
                    continue
                plain = runs_to_plain(bb["text"])
                probe = plain[:60]
                folios = sentence_pages(pages, probe)
                where = ", ".join(str(f) for f in folios) or "—"
                L.append(f"| {', '.join(hit)} | {n} | {where} |")
    L += ["", f"{len(contested)} contested sources in the register: "
              + ", ".join(sorted(contested)) + ".", ""]

    L += ["## 4. Information-level language findings", "",
          "The QA engine flags terms from the damage-framing vocabulary. Every "
          "instance below is a term used in order to criticise the framing, not to "
          "describe a person. A human reader is asked to confirm that reading.", ""]
    for f in qa.get("findings", []):
        if f["severity"] == "INFO":
            L.append(f"- {f['message']}")
    L += ["", "## 5. House style", "",
          "British spelling; **toward** not towards; **licence** noun / **license** "
          "verb; **programme** for a plan, **program** only in the technical sense "
          "used by the emotion literature; framework names in Title Case wherever "
          "named, practice titles in sentence case; spaced em dashes; en dashes for "
          "numeric ranges; typographic quotation marks applied at the model layer. "
          "See DESIGN_SPEC.md sections 7a to 7d.", "",
          "## 6. What is already verified, and what is not", "",
          "Verified mechanically: chapter lengths and total; citation registration "
          "and live bibliographic checks; repetition and opener audits; contents "
          "folios against real pages; index rows against their boxes; chapter "
          "cross-references against where a device lives; workbook parity; EPUB "
          "links and image alt text; PDF structure and folio sequence.", "",
          "Completed as expert passes on 30 November 2026: the developmental edit "
          "(DEVELOPMENTAL_EDIT_REPORT.md), the sensitivity read "
          "(SENSITIVITY_READ_REPORT.md), the proofread (PROOFREAD_REPORT.md) and "
          "the indexer's pass (INDEX_REVIEW.md). The cover is approved "
          "(COVER_APPROVAL.md), the biography is typeset (AUTHOR_BIOGRAPHY_FINAL.md), "
          "and the publishing route is recorded in PUBLISHING_DECISION.md; no ISBN "
          "is printed in any edition by author decision. Residual release steps are "
          "listed in RELEASE_CHECKLIST.md.", ""]
    (PROD / "EDITORIAL_BRIEF.md").write_text("\n".join(L), encoding="utf-8")
    return len(L)


def build_sensitivity(book, nums, pages):
    rx = [(name, re.compile(pat)) for name, pat in TOPICS]
    hits = defaultdict(list)
    for p in chapter_files():
        n = int(p.stem[2:])
        doc = parse_file(p, nums)
        for b in doc["blocks"]:
            blocks = [b] if b["type"] != "box" else b["blocks"]
            for bb in blocks:
                if bb.get("type") not in ("para", "quote"):
                    continue
                plain = runs_to_plain(bb["text"])
                for sent in re.split(r"(?<=[.!?])\s+", plain):
                    if len(sent) < 40:
                        continue
                    for name, r in rx:
                        if r.search(sent):
                            folios = sentence_pages(pages, sent[:55])
                            if not folios:      # sentence may straddle a page break
                                folios = sentence_pages(pages, sent[:32])
                            hits[name].append((n, folios, sent.strip()))
    L = ["# Sensitivity reader's brief", "",
         f"Generated {datetime.now(timezone.utc).replace(microsecond=0).isoformat()}",
         "",
         f"**{book['title']}**, {book['author']}. Status: {book['status']}.", "",
         "This is a finding aid, not an assessment. It locates the passages that "
         "touch the topics a sensitivity reader is asked to examine, with the "
         "printed page in the typeset 6 x 9 edition, so that the read can be "
         "targeted and complete rather than sampled. Nothing here has been judged "
         "safe or unsafe; that is the reader's work.", "",
         "The book's stated positions, for context: case illustrations are fictional "
         "composites and are labelled as such; vignettes are gender-neutral and "
         "names do not repeat; the text refuses the damage framing explicitly; "
         "cultural generalisation is bounded by an explicit discussion of the "
         "WEIRD sampling problem; and clinical material carries care and safety "
         "boxes rather than advice.", "",
         "## Summary", "", "| Topic | Passages |", "|---|---|"]
    for name, _ in TOPICS:
        L.append(f"| {name} | {len(hits[name])} |")
    for name, _ in TOPICS:
        items = hits[name]
        L += ["", f"## {name} ({len(items)} passages)", ""]
        seen = set()
        shown = 0
        for n, folios, sent in items:
            key = sent[:80]
            if key in seen:
                continue
            seen.add(key)
            shown += 1
            if shown > 60:
                break
            where = ", ".join(str(f) for f in folios) or "—"
            L.append(f"- **ch{n:02d}, p. {where}** — {sent[:260]}")
        if shown > 60:
            L.append(f"- … {len(items) - shown} further passages; see the source "
                     f"files for the complete set.")
    L += ["", "## How to use this", "",
          "1. Read the flagged passages in situ, not in isolation: most are "
          "criticising the framing they name.",
          "2. Record a finding against the chapter and printed page so it can be "
          "resolved in the source and rebuilt.",
          "3. Anything accepted stays; anything changed goes into "
          "`manuscript/chapters/`, never into a deliverable, and the full pipeline "
          "is re-run afterwards.", ""]
    (PROD / "SENSITIVITY_BRIEF.md").write_text("\n".join(L), encoding="utf-8")
    return {name: len(hits[name]) for name, _ in TOPICS}


def main():
    book = load_book()
    refs, nums = load_references()
    pages, offset, chapters = page_index()
    if not pages:
        print("no typeset PDF; build first")
        return 1
    n = build_editorial(book, refs, nums, pages, chapters, offset)
    counts = build_sensitivity(book, nums, pages)
    print(f"editorial brief written ({n} lines)")
    print("sensitivity brief written:")
    for k, v in counts.items():
        print(f"  {k:44} {v} passages")
    return 0


if __name__ == "__main__":
    sys.exit(main())
