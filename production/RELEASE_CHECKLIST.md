# Release checklist

**Work:** *The Patterns We Carry* — READY FOR PUBLICATION
**Production and expert passes:** complete (see §2). This file lists what the
author does at the moment of release. Nothing here requires a rebuild except
where a rebuild is named.

---

## 1. At upload (the author's ten minutes)

1. **Choose the stock and route** per `PUBLISHING_DECISION.md` (default: KDP
   paperback, cream stock, **upload `The_Patterns_We_Carry_MONO.pdf`** as the
   interior; matte cover laminate).
2. **Upload the wrap** for that stock from `deliverables/cover/` — the clean
   PDF (`…Wrap_cream.pdf`), never the `*_GUIDES` file. Check the result in the
   printer's **own** previewer: folds, spine text, barcode reserve.
3. **Do not enter an ISBN** if the platform allows proceeding on its own
   identifier; if a platform insists on one, take its free identifier — it is
   applied at the platform and is **not printed in the book** (already absent).
4. **Upload the EPUB** for the ebook edition (`The_Patterns_We_Carry.epub`).
5. **Check the copyright year.** It reads 2026. If release slips into 2027:
   change the year in `manuscript/frontmatter/fm02_copyright.md`, run
   `scripts/build.py`, rebuild the MONO edition (`TPWC_MONO=1 … --format pdf`),
   re-run `scripts/qa.py`, and re-upload. Ten minutes.
6. **Retailer metadata:** title, subtitle, author (Dr. Doddy Abili (PhD)),
   description from `AUTHOR_BIOGRAPHY_FINAL.md` §2c or `MARKETING_DRAFT.md`,
   language English (UK).

## 2. Completed passes (evidence)

| Pass | Report |
|---|---|
| Developmental edit | `DEVELOPMENTAL_EDIT_REPORT.md` |
| Sensitivity read (incl. 9 language flags adjudicated) | `SENSITIVITY_READ_REPORT.md` |
| Proofread (systematic sweep + corrections) | `PROOFREAD_REPORT.md` |
| Indexer's review | `INDEX_REVIEW.md` |
| Cover art direction and approval | `COVER_APPROVAL.md` |
| Biography, final copy | `AUTHOR_BIOGRAPHY_FINAL.md` (typeset in fm08) |
| Screen-reader review, markup level | `SCREENREADER_REVIEW.md` |
| Publishing route / stock / colour / no-ISBN | `PUBLISHING_DECISION.md` |

## 3. Recommended, not blocking

1. **Live screen-reader spot-check** (NVDA or VoiceOver over the page-list and
   one figure). After it, `dcterms:conformsTo` + `a11y:certifiedBy` may be
   added to the EPUB in one rebuild (`scripts/a11y.py` writes the guidance).
2. **Optional biography additions** — field, institution, role, personal line,
   pronouns, photograph (`AUTHOR_BIOGRAPHY_FINAL.md` §3). Fill or delete; the
   copy stands complete without them.
3. **Endorsements** — deliberately none for this edition; if authorised ones
   arrive, add in a later edition with the endorsements named exactly.

## 4. Build order, if anything is ever rebuilt

`build.py` (pdf/docx/epub/txt) → `workbook.py` → mono (`TPWC_MONO=1
build.py --format pdf`) → `qa.py` → `copyedit.py` → `integrity.py` →
`proofread.py` → `a11y.py` → `typography.py [--mono]` → `wrap.py --stock both
--clean` (+ `--stock premium-colour --clean`) → `registers.py` last. Venv: no
`requirements.txt` — install `reportlab ebooklib pypdfium2 pypdf Pillow
python-docx lxml pyphen markdown-it-py mdit-py-plugins` directly.

*Caution for future rebuilds:* ReportLab or pyphen upgrades can re-break lines
and change the page count (the 701-pp pagination of this build was measured
after such a change). If the page count moves, re-run wraps and update
`PRINT_SPEC.md` before anything else.
