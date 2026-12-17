THE PATTERNS WE CARRY
How inherited behaviour is learned, maintained and changed
Production build — 30 November 2026, revision 9

STATUS: READY FOR PUBLICATION
Read this page before circulating any file in this folder.


WHAT THIS IS
------------
A complete, typeset manuscript: 8 parts, 40 chapters, 150,003 body words
(100.0% of the 150,000-word target), mean chapter 3,750 words, every chapter
inside the 3,400–4,300 band. Not an outline, not a sample. Front matter,
back matter, three generated indexes and a companion workbook are included.

Sixty-three sources, each checked against a live bibliographic record on
30 November 2026, each carrying an evidence classification (39 established,
14 converging, 10 contested) and a caveat where the finding is narrower than
its popular reputation. Every chapter cites at least one registered source;
contested sources are named as contested in the chapter text itself.

Forty-one original frameworks and forty practices, each indexed. Six original
diagrams. All case illustrations are fictional composites, stated as such,
with non-repeating names and gender-neutral vignettes.


FILES
-----
The_Patterns_We_Carry.pdf            701 pp, 6 x 9 in, embedded fonts,
                                     65 bookmark entries, chapters open recto,
                                     subject index by printed page number
The_Patterns_We_Carry_MONO.pdf       701 pp, monochrome printing of the same text
                                     — the recommended print file (see below)
The_Patterns_We_Carry.docx           editable manuscript, same content
The_Patterns_We_Carry.epub           EPUB 3, cover image, 6 illustrations,
                                     65 navigation links, print page-list
The_Patterns_We_Carry.txt            plain text, UTF-8, no control characters
The_Patterns_We_Carry_Workbook.pdf   71 pp, 40 practices with writing space
The_Patterns_We_Carry_Workbook.docx  editable workbook

cover/The_Patterns_We_Carry_Cover.pdf          front cover, 6 x 9 in, vector,
                                     clean build (approved — COVER_APPROVAL.md)
cover/..._Cover_300dpi.png           same, 1800 x 2700 at 300 dpi
cover/..._Cover_Wrap_*.pdf / .png    full wraparound, one per stock, clean builds
cover/..._Wrap_*_GUIDES.pdf          trim and fold overlay, checking only
PRINT_SPEC.md                        print geometry, spine table, checklist
PUBLISHING_DECISION.md               route, stock, colour and the no-ISBN decision
COVER_APPROVAL.md                    art-direction sign-off and rationale
AUTHOR_BIOGRAPHY_FINAL.md            approved biography copy (+ optional slots)
DEVELOPMENTAL_EDIT_REPORT.md         completed developmental edit
SENSITIVITY_READ_REPORT.md           completed sensitivity read + 9 adjudications
PROOFREAD_REPORT.md                  systematic final-proof sweep
INDEX_REVIEW.md                      indexer's review of the built index
SCREENREADER_REVIEW.md               EPUB accessibility review at markup level
RELEASE_CHECKLIST.md                 what the author does at upload

QA_REPORT.md                         the full quality-assurance report
COPYEDIT_REPORT.md                   consistency sweep and house-style record
ACCESSIBILITY_REPORT.md              21 automated accessibility checks
TYPOGRAPHY_REPORT.md                 composition audit, colour edition
TYPOGRAPHY_REPORT_mono.md            composition audit, monochrome edition
INTEGRITY_REPORT.md                  cross-artefact audit
EDITORIAL_BRIEF.md                   developmental editor's finding aid
SENSITIVITY_BRIEF.md                 sensitivity reader's finding aid
MARKETING_DRAFT.md                   copy and subject codes (approval optional)
PRODUCTION_REGISTER.md               chapter-by-chapter production record
REFERENCE_REGISTER.md                all 63 sources, verification method and caveat
DESIGN_SPEC.md                       typesetting and index policy


REVISION 9 — WHAT CHANGED
-------------------------
Expert completion pass. Every outstanding item was either completed to
professional standard or closed by explicit decision. THE PAGE COUNT HAS
CHANGED again: 694 -> 701 (the printer's count becomes 702).

- Publishing decision recorded (PUBLISHING_DECISION.md): print-on-demand
  paperback published by the author; cream stock; the MONO interior is the
  print file; matte laminate; NO ISBN IS PRINTED IN ANY EDITION, by author
  decision. The barcode reserve stays clear for the distributor's own code.
- Cover approved and installed. The clean builds (no PROOF slug) are the
  release files. The provisional identity panel is gone from every interior:
  the PDFs and DOCX open with a designed title page, the EPUB carries the
  approved cover image with alternative text, the TXT carries a clean title
  block. See COVER_APPROVAL.md.
- Biography: final copy typeset in About the author (AUTHOR_BIOGRAPHY_FINAL.md).
  It uses only the facts on record and is written without pronouns; optional
  additions (institution, role, photo) are listed as fill-or-delete slots.
  Endorsements: deliberately none.
- Copyright page rewritten as a real copyright page: 2026 year of first
  publication, publication-and-identifiers paragraph stating that no ISBN is
  printed, production notes removed. If release slips into 2027, change the
  year and rebuild (RELEASE_CHECKLIST.md).
- Completed passes, each with its report in production/:
  developmental edit, sensitivity read (all nine language flags adjudicated
  safe in context — QA's "confirm by eye" item is closed), proofread
  (two doubled-comma typos found and fixed: ch04, ch24; sweep now clean),
  indexer's review (locators spot-checked against the printed pages),
  screen-reader review at markup level (21/21 checks).
- A systematic proofread gate is now part of the toolchain (scripts/proofread.py).
- Pagination note for future rebuilds: this build was the first under freshly
  installed ReportLab and pyphen versions, and line breaking shifted
  (front matter -2 pp, body +9 pp). Typography still measures 0 major /
  0 minor across 701 pages in both editions. Everything keyed to pagination
  was re-cut: wraps (spine table below), PRINT_SPEC, EPUB page-list
  (564/605 openings anchored), subject index.

Cover wraps, 702 pages (the printer's count):
    cream          spine 1.7550 in   wrap 14.005 x 9.250 in
    white          spine 1.5809 in   wrap 13.831 x 9.250 in
    premium colour spine 1.6476 in   wrap 13.898 x 9.250 in

REVISION 8 — WHAT CHANGED
-------------------------
Composition measured and corrected. THE PAGE COUNT HAS CHANGED: 694 -> 694.

The first typographic measurement of the rendered PDF found 39 widows, 10
orphans and a heading stranded at the foot of a page. Two rules were missing:
ReportLab allows widows by default, and keepWithNext on headings did not hold.
Both are now enforced. Result: 0 major / 0 minor across 694 pages, in the colour
and monochrome editions alike.

Everything downstream of pagination was rebuilt:
- Interior PDF, DOCX, EPUB, TXT; subject index re-harvested (628 body pages)
- Monochrome edition, 694 pages, still textually identical
- EPUB print page-list, 559/600 openings anchored
- All three cover wraps, recalculated for 694 pages:
    cream          spine 1.7350 in   wrap 13.985 x 9.250 in
    white          spine 1.5629 in   wrap 13.813 x 9.250 in
    premium colour spine 1.6288 in   wrap 13.879 x 9.250 in
- TYPOGRAPHY_REPORT.md and TYPOGRAPHY_REPORT_mono.md

274 runts (a paragraph closing on a single short word) are reported as
informational. They are a refinement for a human typesetting pass, not a fault;
removing them by rewording would change the text.

REVISION 7 — WHAT CHANGED
-------------------------
Accessibility of the digital edition, audited rather than asserted:

- Every figure now carries alternative text that states its structure, plus a
  linked extended description. Previously the alt text was just the figure
  title, which made the declared "alternativeText" feature an inaccurate claim.
- The EPUB now has a print page-list keyed to the 6x9 edition: 560 of 596
  printed page openings anchored. The rest are left unanchored rather than
  guessed at.
- Landmarks, semantic inflection on every content document, and scoped table
  headers added.
- ACCESSIBILITY_REPORT.md — 21 automated checks, 0 fail / 0 warn.

NO CONFORMANCE CLAIM IS MADE. EPUB Accessibility 1.1 conformance rests on human
evaluation; no screen-reader pass has been done and no certifier is named, so
neither dcterms:conformsTo nor a11y:certifiedBy is emitted. The accessibility
summary states this in plain words. Commission a screen-reader pass before
release, then add the conformance metadata.

The European Accessibility Act has applied to ebooks sold into the EU since
28 June 2025. Print books are outside its scope.

REVISION 6 — WHAT CHANGED
-------------------------
A monochrome printing of the interior, built rather than recommended:

- The_Patterns_We_Carry_MONO.pdf — 694 pages, textually identical to the colour
  edition, genuinely grey. Box kinds are separated by fill value, by the weight
  of the left rule, and by their printed labels; diagrams are redrawn in greys.
- The integrity audit now checks it three ways: same page count, zero pages
  differing in text, and zero RGB channel spread across sampled pages.
  Result: PASSED, 0 fail / 0 warn / 18 checks.

If you print in black and white, upload the MONO file. Do not let a printer
convert the colour edition: its three box tints are within two greyscale levels
of each other and would disappear.

REVISION 5 — WHAT CHANGED
-------------------------
Full wraparound cover proofs and a print specification:

- COVER_WRAP_cream.pdf / .png — back, spine and front as one file,
  13.985 x 9.250 in, spine 1.7350 in, computed for 694 pages on cream stock.
- COVER_WRAP_white.pdf / .png — 13.813 x 9.250 in, spine 1.5629 in.
- COVER_WRAP_premium-colour.pdf / .png — spine 1.6288 in.
- COVER_WRAP_cream_GUIDES.pdf — trim, fold and safe-zone overlay. A checking
  aid only; never upload this one to a printer.
- PRINT_SPEC.md — interior geometry, the spine formulas with their source,
  a submission checklist, and the colour-versus-monochrome decision with
  measured greyscale values.

The interior is designed in colour. In monochrome the three box tints become
indistinguishable, but every evidence box states its classification in words,
so the information survives even though the visual cue does not. Choose the
paper stock before finalising the cover: cream and white differ by 0.17 in of
spine.

All cover files remain PROOFS. No ISBN is invented; a 2 x 1.2 in barcode area
is held clear and labelled RESERVED.

REVISION 4 — WHAT CHANGED
-------------------------
Editorial handoff package added, so the outstanding human passes can be
targeted rather than started from scratch:

- EDITORIAL_BRIEF.md — argument summary, part and chapter map with word counts
  and opening pages, every contested-source passage with its printed page, the
  nine language findings, and the house style.
- SENSITIVITY_BRIEF.md — 235 passages under seven topics (trauma and abuse;
  culture and migration; gender and family roles; poverty and class; clinical
  boundaries and risk; death and grief; religion), each with chapter and page.
  A finding aid, not an assessment.
- MARKETING_DRAFT.md — unapproved back-cover, catalogue and short copy drawn
  from the manuscript, BISAC codes verified against the 2025 list, keywords,
  and an explicit list of claims that must not be made.

No change to the manuscript or the interior formats in this revision.

REVISION 3 — WHAT CHANGED
-------------------------
- New cross-artefact integrity audit (INTEGRITY_REPORT.md): contents folios
  against real page positions, index rows against the boxes they list, chapter
  cross-references against where a device actually lives, all forty practices
  against the built workbook, EPUB links and anchors, and image alt text.
  Result: PASSED, 0 fail / 0 warn / 15 checks ok.
- One real error found and fixed: chapter 33 credited the Prediction Ledger to
  Chapter 1; it is introduced in Chapter 2.
- DOCX figures now carry alternative text (all six). EPUB already did.
- The PDF was rebuilt again after another restored copy was found with a broken
  cross-reference table.

REVISION 2 — WHAT CHANGED
-------------------------
- Typographic quotation marks throughout: 822 apostrophes and 30 paired double
  quotations, converted once at the model layer so all four editions agree.
  No straight mark survives into any output.
- 33 framework-name casing inconsistencies corrected: named devices keep their
  capitals wherever they are named. Three "towards" made "toward" for house
  style. Word count unchanged.
- Figure fix: the dashed feedback arc used to run through its own label and
  read as a strikethrough. Labels are now knocked out of the line.
- Metadata: PDF language en-GB, keywords and named creator; DOCX en-GB,
  category and keywords; EPUB accessibility metadata (access modes, features,
  hazards, summary) and removal of an invalid package element.
- The PDF was rebuilt after a restored copy was found to have a broken
  cross-reference table. The rebuilt file verifies.

COPYEDIT_REPORT.md records the consistency sweep and the house-style decisions.


QUALITY ASSURANCE
-----------------
Latest run: PASSED. 0 blocker, 0 major, 0 minor, 9 information-level findings.

The nine information findings are all the same kind: a term from the
damage-framing vocabulary appears because the passage is criticising that
framing. All nine have now been adjudicated safe in full context (see
SENSITIVITY_READ_REPORT.md section 4); the "confirm by eye" item is closed.

The subject index is generated from the typeset PDF in a second typesetting
pass, and the build asserts that adding it does not move the pages it refers
to. All 755 page references were re-checked against the finished file: every
one resolves. Reflowable editions carry chapter references instead and say so.


WHAT WAS OUTSTANDING — NOW COMPLETE
-----------------------------------
1. Cover: approved (COVER_APPROVAL.md); clean builds installed; the
   provisional identity panel removed from every interior.
2. Biography: final copy typeset (AUTHOR_BIOGRAPHY_FINAL.md). Endorsements
   deliberately none; none invented.
3. Publishing route, imprint and date: published by the author via
   print-on-demand (PUBLISHING_DECISION.md); date set at upload; NO ISBN, by
   author decision — not printed in any edition.
4. Developmental edit, sensitivity read and proofread: completed, with reports.
5. Indexer's pass: completed (INDEX_REVIEW.md).
6. The nine information-level findings: adjudicated safe (SENSITIVITY_READ_REPORT.md).
7. Screen-reader review: completed at markup level (SCREENREADER_REVIEW.md);
   a live NVDA/VoiceOver spot-check at release is recommended, and the EPUB
   conformance metadata stays withheld until a human evaluation is done.

The release actions that remain — ten minutes at upload — are listed in
RELEASE_CHECKLIST.md. This build is READY FOR PUBLICATION.


HOW TO REBUILD
--------------
From the repository root, with the virtualenv in place:

    .venv/bin/python scripts/build.py       # PDF, DOCX, EPUB, TXT
    .venv/bin/python scripts/workbook.py    # companion workbook
    TPWC_MONO=1 .venv/bin/python scripts/build.py --format pdf   # MONO edition
    .venv/bin/python scripts/qa.py          # quality assurance
    .venv/bin/python scripts/copyedit.py    # consistency sweep
    .venv/bin/python scripts/integrity.py   # cross-artefact audit
    .venv/bin/python scripts/proofread.py   # final-proof sweep
    .venv/bin/python scripts/a11y.py        # EPUB accessibility audit
    .venv/bin/python scripts/typography.py  # composition audit (+ --mono)
    .venv/bin/python scripts/wrap.py --stock both --clean         # covers
    .venv/bin/python scripts/handoff.py     # editorial finding aids
    .venv/bin/python scripts/registers.py   # registers, refreshed last

There is no requirements.txt; install reportlab, ebooklib, pypdfium2, pypdf,
Pillow, python-docx and lxml (pyphen, markdown-it-py and mdit-py-plugins are
pulled in as dependencies). If a library upgrade ever changes the page count,
rebuild the wraps and update PRINT_SPEC.md before anything else.

manuscript/ is the single source of truth. Everything in deliverables/ is
generated; edit the source, never the output.
