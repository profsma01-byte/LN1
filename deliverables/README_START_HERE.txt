THE PATTERNS WE CARRY
How inherited behaviour is learned, maintained and changed
Production build — 30 November 2026, revision 8

STATUS: IN PRODUCTION — NOT FINAL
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
The_Patterns_We_Carry.pdf            694 pp, 6 x 9 in, embedded fonts,
                                     65 bookmark entries, chapters open recto,
                                     subject index by printed page number
The_Patterns_We_Carry_MONO.pdf       694 pp, monochrome printing of the same text
The_Patterns_We_Carry.docx           editable manuscript, same content
The_Patterns_We_Carry.epub           EPUB 3, 6 illustrations, 65 navigation links
The_Patterns_We_Carry.txt            plain text, UTF-8, no control characters
The_Patterns_We_Carry_Workbook.pdf   70 pp, 40 practices with writing space
The_Patterns_We_Carry_Workbook.docx  editable workbook

COVER_PROOF_The_Patterns_We_Carry.pdf  front-cover PROOF, 6 x 9 in, vector
COVER_PROOF_300dpi.png               same proof, 1800 x 2700 at 300 dpi
COVER_WRAP_*.pdf / .png              full wraparound proofs, one per stock
COVER_WRAP_cream_GUIDES.pdf          trim and fold overlay, checking only
PRINT_SPEC.md                        print geometry and submission checklist
AUTHOR_BIOGRAPHY_DRAFT.md            unapproved biography scaffold, with slots

(In the repository the two cover files live in deliverables/cover/.)

QA_REPORT.md                         the full quality-assurance report
COPYEDIT_REPORT.md                   consistency sweep and house-style record
ACCESSIBILITY_REPORT.md              21 automated accessibility checks
TYPOGRAPHY_REPORT.md                 composition audit, colour edition
TYPOGRAPHY_REPORT_mono.md            composition audit, monochrome edition
INTEGRITY_REPORT.md                  cross-artefact audit
EDITORIAL_BRIEF.md                   developmental editor's finding aid
SENSITIVITY_BRIEF.md                 sensitivity reader's finding aid
MARKETING_DRAFT.md                   unapproved copy and subject codes
PRODUCTION_REGISTER.md               chapter-by-chapter production record
REFERENCE_REGISTER.md                all 63 sources, verification method and caveat
DESIGN_SPEC.md                       typesetting and index policy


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
framing. Each is quoted with its context in QA_REPORT.md for a human reader to
confirm. No mechanical check is outstanding.

The subject index is generated from the typeset PDF in a second typesetting
pass, and the build asserts that adding it does not move the pages it refers
to. All 755 page references were re-checked against the finished file: every
one resolves. Reflowable editions carry chapter references instead and say so.


WHAT IS STILL OUTSTANDING — WHY THIS IS NOT FINAL
-------------------------------------------------
1. Front cover approval. No artwork was supplied, so a cover has been typeset
   in the book's own fonts and palette: see the COVER_PROOF files. Vector, at exact
   6 x 9 trim, and carries a PROOF slug. It is not yet approved, so every
   interior format still opens with the labelled provisional identity panel.
   A wraparound with spine and back needs the printer's paper stock to compute
   the spine width; that has not been guessed.
2. Author biography and any authorised endorsements. None supplied; none
   invented. AUTHOR_BIOGRAPHY_DRAFT.md holds the structure and the exact facts
   needed; it is unapproved and is not typeset into any edition.
3. Publisher, imprint, publication date and ISBN. None assigned; none invented.
4. A human developmental edit, sensitivity read and proofread of the whole
   manuscript.
5. A professional indexer's pass over the generated subject index. The
   automatic index locates discussion; it does not make an indexer's decisions
   about sub-entries and cross-references.
6. Human confirmation of the nine information-level findings above.

Until every item is cleared, no file here may be described as a final edition.
Passing the mechanical checks is necessary for that designation, not sufficient.


HOW TO REBUILD
--------------
From the repository root, with the virtualenv in place:

    .venv/bin/python scripts/build.py       # PDF, DOCX, EPUB, TXT
    .venv/bin/python scripts/workbook.py    # companion workbook
    .venv/bin/python scripts/qa.py          # quality assurance
    .venv/bin/python scripts/copyedit.py    # consistency sweep
    .venv/bin/python scripts/integrity.py   # cross-artefact audit
    .venv/bin/python scripts/handoff.py     # editorial finding aids
    .venv/bin/python scripts/registers.py   # registers, refreshed last

manuscript/ is the single source of truth. Everything in deliverables/ is
generated; edit the source, never the output.
