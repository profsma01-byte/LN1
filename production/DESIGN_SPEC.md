# Interior design specification

**Work:** *The Patterns We Carry — Understanding the Experiences That Shape Who We Are*
**Author:** Dr. Doddy Abili (PhD)
**Status:** production build specification, version 1
**Applies to:** PDF (typeset), DOCX (reflowable), EPUB 3 (reflowable), TXT (plain)

---

## 1. Identity

The interior is built to sit alongside the supplied front cover's palette. The cover asset itself was not present in the production workspace or the connected Drive at build time; a provisional identity panel is used in its place and is labelled as a placeholder in every format. No cover has been invented and presented as the author's.

### Palette

| Role | Name | Hex | Use |
|---|---|---|---|
| Page | Warm ivory | `#FAF6EC` | Page background in all screen formats |
| Primary | Forest green | `#1F3D2E` | Part pages, chapter titles, section heads, table headers, folios |
| Accent 1 | Amber | `#C2761C` | Sub-heads, case-illustration rule, over-activation band |
| Accent 2 | Muted gold | `#B4975A` | Chapter numerals, rules, citation markers, practice rule, tracked labels |
| Text | Charcoal | `#2B2B29` | Body text |
| Secondary text | Soft ink | `#56564F` | Decks, captions, running heads |
| Tint — forest | | `#E9EFE9` | Framework and reflection boxes |
| Tint — amber | | `#F7EEDF` | Case and care boxes |
| Tint — gold | | `#F3EDDF` | Practice boxes, alternate table rows |
| Tint — neutral | | `#F2EFE5` | Evidence boxes |
| Rule | | `#D9CDAE` | Hairlines, running-head rule, workbook writing lines |

**Contrast.** Charcoal on ivory and ivory on forest both exceed WCAG AA for body text. Gold is used only for large numerals, rules and non-essential markers, never for body copy, because gold on ivory does not meet AA at small sizes.

### Typography

| Role | Face | Weight | Size / leading (PDF) |
|---|---|---|---|
| Body | Source Serif 4 | Regular | 10.6 / 15.5 pt |
| Body emphasis | Source Serif 4 | Semibold, Italic | inline |
| Chapter title | Source Serif 4 Display | Regular | 23 / 26.5 pt |
| Chapter numeral | Source Serif 4 Display | Light | 42 / 44 pt |
| Chapter deck | Source Serif 4 | Italic | 11.4 / 15 pt |
| Section head | Source Serif 4 | Semibold | 12.6 / 15.5 pt |
| Sub-head | Source Sans 3 | Semibold | 9.0 / 12 pt |
| Tracked labels | Source Sans 3 | Semibold | 7.4–9.5 pt, 1.15–2.0 pt tracking |
| Box body | Source Serif 4 | Regular | 10.0 / 14.2 pt |
| Caption | Source Sans 3 | Regular | 8.2 / 11.4 pt |
| Running head | Source Serif 4 | Italic | 8.2 pt |
| Folio | Source Sans 3 | Regular | 8.6 pt |
| Part title | Source Serif 4 Display | Regular | 29 / 33 pt |

Both faces are Adobe open-source families released under the SIL Open Font License 1.1. Licence texts are bundled at `assets/fonts/LICENSE-SourceSerif4.md` and `assets/fonts/LICENSE-SourceSans3.md`. Embedding and redistribution in the PDF, DOCX and EPUB are permitted by that licence.

True letter-spacing is applied by drawing tracked labels on the canvas with character spacing; the paragraph engine has no character-spacing control, and inserting thin spaces was rejected because the glyph is not reliably present.

---

## 2. Page geometry (PDF)

| Parameter | Value |
|---|---|
| Trim | 6 × 9 in (432 × 648 pt) |
| Inner (binding) margin | 64 pt / 0.89 in |
| Outer margin | 52 pt / 0.72 in |
| Top margin | 62 pt |
| Bottom margin | 62 pt |
| Text block | 316 × 524 pt |
| Measure | ≈ 62–66 characters at body size |
| Justification | Justified, hyphenated (`en_GB`, minimum word length 6) |
| Paragraph indent | 14 pt; suppressed after headings, boxes, lists, figures and at chapter openings |
| Widows / orphans | Widows allowed, orphans disallowed |

**Mirrored margins.** The binding margin follows page parity: inner-left on recto, inner-right on verso. This is applied by adjusting frame geometry at page start, so it holds for automatically flowed pages as well as explicit breaks.

**Chapter openings.** Every chapter opens on a recto page. Where the previous chapter ends on a recto, the following verso is left blank and carries no running head and no folio.

**Running heads.** Verso carries the book title; recto carries the current chapter title. Both are suppressed on chapter-opening pages and on blank pages. A 0.4 pt gold-tint hairline sits beneath the head.

**Folios.** Front matter uses lowercase roman numerals, centred at the foot, beginning after the title page. Body uses arabic numerals at the outer foot. Part pages and blank pages carry no folio but are counted in the sequence. The title page and the copyright page are blind folios.

**Workbook folios.** The companion volume follows the same rule with a shorter front section: the opening leaves are roman, and every working section from Observation onward is arabic, because a seventy-page workbook is navigated by page number rather than read straight through.

**Container pagination.** A box never begins with fewer than 84 pt of space remaining, so a label is never stranded at the foot of a page; boxes taller than the text frame split inside the row, keeping the accent bar and tint on both pages. Data tables repeat their header row on continuation pages.

**Navigation.** The PDF carries a bookmark outline (parts at level 0, chapters at level 1, front and back matter at level 0) and a linked table of contents with dot leaders and live page numbers resolved by a multi-pass build.

---

## 3. Structural devices

### Part openings
Full-page forest background. Gold tracked part label, ivory display title, gold italic strapline, a 46 pt gold rule, an ivory blurb, and the part's chapter list in sans. Two short gold rules mark the head and foot of the page.

### Chapter openings
Tracked gold part-and-chapter label; large light-gold numeral; forest display title; italic soft-ink deck; 44 pt gold rule; body begins with a four-word semibold small-cap lead-in set flush left.

### Containers
Seven container types, each with a tracked uppercase label, a 2.4 pt left rule in its accent colour, a tinted background, and 12 pt internal padding. Containers may split across pages.

| Container | Label | Accent | Background |
|---|---|---|---|
| `case` | Case illustration | Amber | Amber tint |
| `framework` | Framework · original | Forest | Forest tint |
| `practice` | Practice | Gold | Gold tint |
| `reflect` | Reflection | Forest | Neutral tint |
| `evidence` | Evidence note | Charcoal | Neutral tint |
| `care` | A note on care | Amber | Amber tint |
| `note` | Note | Soft ink | Gold tint |

### Lists and tables
Lists use an en-dash bullet in gold, or arabic numerals in Source Sans Semibold. Tables carry a forest header row with ivory sans text, a gold rule beneath the header, 0.3 pt interior grid lines in the rule colour, and alternating gold-tint rows. Header rows repeat on continuation pages.

### Section breaks
A centred gold diamond flanked by two hairlines.

### Citations
Superscript numerals in muted gold at 7 pt, keyed to the alphabetical reference list. Numbers are resolved at build time from `data/references.json`; an unknown key fails the build rather than silently producing a broken marker.

---

## 4. Illustrations

All figures are original drawings made for this book. Each is declared once in `data/figures.json` as a geometry specification in a 100-unit virtual space, and rendered twice:

- **PDF:** vector paths and embedded text, resolution-independent.
- **DOCX / EPUB:** rasterised at 14 px per unit (≈ 1,400 px wide), which is above 300 dpi at the placed size.

Because both renderers read the same specification, the artwork cannot differ between formats. Every figure carries a written caption that also serves as alt text in EPUB, so the meaning of each diagram is available without sight of it.

Figures in this build: the Pattern Loop, the prediction chain, the workable range, the evidence ladder, nested contexts, the repair ladder.

---

## 5. Reflowable editions

### EPUB 3
Reflowable XHTML with a single stylesheet, a navigation document and an NCX for legacy readers. `epub:type="sidebar"` marks containers. Language is declared as `en`. Images carry alt text taken from the figure caption. The `mimetype` entry is first and stored uncompressed; this is checked automatically.

### DOCX
Named paragraph styles (`BookBodyFirst`, `BookH2`, `BookChapTitle`, `BookBoxBody`, …) rather than direct formatting, so an editor or typesetter can restyle globally. Containers are single-cell shaded tables with a left border. Page size and margins match the PDF. Odd/even footers carry page fields. Figures are placed as inline images at 4.4 in.

### TXT
UTF-8, 78-column wrap, explicit rules between sections, container labels in square brackets, figures marked with their identifier and full caption, and writing lines rendered as underscores. No content is dropped: the plain edition contains the same prose, containers, tables and captions as the typeset edition.

---

## 6. Print production notes

1. **The ivory page tint is a stock specification, not an ink layer.** For offset or digital printing, specify a warm ivory uncoated stock and remove the background fill; printing a full-bleed tint on every page is expensive and unnecessary. The screen editions retain the tint. A print variant should be produced by setting the page background to white before export.
2. **Rich black is not used.** Body text is a single charcoal separation to keep small text crisp.
3. **Bleed.** Part pages are full-bleed forest; a print file needs 3 mm bleed added to the trim on those pages.
4. **Binding.** Inner margin of 0.89 in suits perfect binding up to roughly 600 pages. Beyond that, increase to 1.0 in.
5. **Fonts** are embedded and subsetted in the PDF.
6. **ISBN, barcode and imprint** are not present because none has been assigned. They must not be fabricated.

---

## 7. Accessibility

- Body contrast exceeds WCAG AA; gold is never used for body copy.
- PDF has a bookmark outline and tagged reading order follows the source order.
- EPUB has a nav document, declared language, semantic `section` and `figure` elements, and alt text on every image.
- DOCX uses named styles and real heading levels, so screen readers and the navigation pane work.
- Containers are identified by a text label, not by colour alone.
- Every figure's meaning is restated in its caption.
- **Outstanding:** full PDF/UA tagging is not implemented in this build and is listed in the production register.

---

## 7b. Typography and house style

The controlled sources are typed with straight quotation marks. `model.smart_quotes()`
converts them once, at the model layer, so PDF, DOCX, EPUB and TXT cannot drift
apart: apostrophes become right single quotes, and double marks are paired by
position, looking through emphasis markup. No source uses a single mark as a
quotation mark; `scripts/copyedit.py` checks that this stays true, and checks the
built TXT for any straight mark that survived. Zero survive.

House style, recorded so a copy-editor can hold the line:

- **toward**, not towards (majority usage in the manuscript, 32 to 3).
- **licence** as the noun, **license** as the verb. Both appear, correctly.
- **programme** for a plan, regimen or broadcast; **program** only in the
  technical sense the emotion literature uses ("universal programs").
- Named frameworks are proper names and keep Title Case wherever they are named,
  including inside practice titles. Practice titles themselves are instructions
  and stay in sentence case.
- Spaced em dashes; en dashes for numeric ranges.
- British spelling throughout, except in cited titles, which keep the spelling
  they were published with.

Edge labels in figures are knocked out of the line behind them: on a curved
edge the arc otherwise runs through the words and reads as a strikethrough.
Both the vector and raster renderers do this.

Metadata: the PDF catalogue carries `/Lang en-GB`, title, author, subject,
keywords and a named creator; DOCX core properties carry `en-GB` (a bare `en`
defaults to en-US in Word) plus category and keywords; the EPUB declares the
`schema:` prefix and carries accessMode, accessModeSufficient,
accessibilityFeature, accessibilityHazard and accessibilitySummary metadata.
An earlier build emitted an undefined `meta`-namespaced element in the EPUB
package; that is removed, and the production status now sits in the description.

## 7a. Index policy

Three indexes ship with the book, all generated at build time from the source:

- **Index of original frameworks** and **Index of practices** list every named
  device with its chapter, taken from the framework and practice boxes.
- **Subject index** is the last section of the back matter. In the PDF its
  references are printed folios of that edition; in DOCX, EPUB and TXT they are
  chapter numbers, and each edition states which basis it uses on the index's
  opening page.

Rules that keep the pagination honest:

1. The subject index is typeset twice. The first pass carries chapter
   references; `scripts/subject_index.py` then harvests the printed folios from
   the typeset PDF and the second pass carries page references. Because the
   index is the final section, filling it in cannot move the pages it points to;
   the build asserts that the part, chapter and body-page counts are identical
   between the two passes and fails if they are not.
2. A page is indexed only where the term occurs at least twice on it, and at
   most fourteen pages are listed per term, ranked by density of discussion.
   Consecutive pages collapse to an en-dashed range. The principal treatment is
   set in bold where the edition can show emphasis.
3. `scripts/qa.py` re-harvests the finished PDF and checks that every listed page
   actually carries its term. An unresolved reference is a MAJOR finding.
4. The index is automatic. It locates discussion; it does not exercise an
   indexer's judgement about sub-entries and cross-references, and it says so on
   the page. A professional indexer's pass stays on the pre-publication list.

## 7c. Cross-artefact integrity audit

`scripts/integrity.py` checks that the artefacts agree with the source and with
each other, which is a different question from whether the manuscript is sound:

- every contents line's printed folio against the section's real page position;
- every printed folio against its physical page, treating blind folios on blank
  versos and part-title pages as correct by design rather than as gaps;
- near-empty recto pages, and chapters opening on a verso;
- framework and practice index rows against the boxes they list, including the
  chapter number each row claims;
- every "Chapter N" cross-reference beside a named framework against the chapter
  that framework actually lives in, pairing each name with the nearest preceding
  chapter number in the same sentence and excluding headings;
- all forty chapter practices against the built workbook, word for word, after
  rejoining the extractor's discretionary hyphens and ignoring list markers;
- EPUB manifest, spine and every internal link and anchor, plus image alt text;
- DOCX image alternative text and heading structure.

This audit found and fixed a real error: chapter 33 credited the Prediction
Ledger to Chapter 1, where it is introduced in Chapter 2.

Build order, registers last:

```
build.py -> workbook.py -> qa.py -> copyedit.py -> integrity.py -> registers.py
```

Restored artefacts are never trusted. A snapshot restore has twice replaced a
deliverable PDF with a copy whose `startxref` pointed into stream data; the
toolchain rebuilds and verifies the cross-reference table instead.

## 7d. Editorial handoff

`scripts/handoff.py` generates the finding aids the outstanding human passes
need, from the manuscript and the typeset PDF, so they stay in step with the
build:

- **EDITORIAL_BRIEF.md** — the argument in one paragraph, the part and chapter
  map with word counts and opening folios, every contested-source passage with
  its printed page, the information-level language findings, and the house style.
- **SENSITIVITY_BRIEF.md** — 235 passages grouped under seven topics a
  sensitivity reader is asked to examine, each with its chapter and printed page.
  It locates material; it does not judge it.

`MARKETING_DRAFT.md` is written by hand, not generated: back-cover, catalogue and
short copy drawn from the manuscript, proposed BISAC codes verified against the
2025 list, keywords, and an explicit list of claims that must not be made. It is
unapproved and is not typeset into any edition.

## 7e. Print production

`scripts/wrap.py` builds the full wraparound: back, spine and front as one PDF
with 0.125 in bleed on the outside edges only. The spine is computed from the
interior's page count and the printer's paper thickness, never chosen by eye;
KDP rounds an odd page count up to even; the interior is 694 pages, already even.
Cream gives a 1.7350 in spine and a 13.985 x 9.250 in wrap; white gives 1.5629 in
and 13.813 x 9.250 in; premium colour 1.6288 in and 13.879 x 9.250 in. Change the stock or the page count and the wrap
must be rebuilt.

The ground runs continuously across the folds so no hard colour edge sits where
the binding can drift. Spine lettering stays 0.125 in inside each fold. A
2 x 1.2 in barcode reserve is held clear at the foot of the back cover, and the
back-copy is fitted above it rather than allowed to collide with it.

`PRINT_SPEC.md` records the geometry, the submission checklist and the
colour-versus-monochrome decision with measured greyscale values: the three box
tints collapse to 237/239/237 in monochrome, but every evidence box states its
classification in words, so meaning survives the conversion even though the
visual cue does not.

Guide overlays are written to a separate `*_GUIDES.pdf` and must never be sent
to a printer.

## 7f. The monochrome edition

`TPWC_MONO=1` selects a monochrome scheme at import time, before any renderer
reads its constants, and writes to a separate stem so the colour edition is
never overwritten. It is a substitution, not a desaturation: the three box tints
that would collapse to 237/239/237 are replaced by fills spread across the grey
range, and the left rule of each box takes a weight per kind, so a box is
identified by fill, by rule weight and by its printed label — three redundant
cues instead of one colour.

Figure colours route through `theme.mono_hex()`, which maps the published palette
values to their monochrome counterparts and any other colour to its luminance
grey. Line styles are unchanged, so the dashed feedback arc still reads as
feedback.

The integrity audit checks the result three ways: identical page count (694), identical
text on every page, and zero RGB channel spread across sampled rendered pages.

## 7g. Accessibility of the digital edition

The European Accessibility Act has applied to ebooks sold into the EU since
28 June 2025, and retailers increasingly check accessibility metadata at ingest.
`scripts/a11y.py` audits the EPUB against the discovery and navigation
requirements of EPUB Accessibility 1.1 and writes `qa/ACCESSIBILITY_REPORT.md`.

What was wrong and is now fixed:

- **Alternative text was the figure title.** Declaring `alternativeText` on an
  image whose alt text is "The evidence ladder" is an inaccurate claim. Each of
  the six figures now carries alt text that states its structure, plus a linked
  extended description stating its layout and its argument. Both were written
  from the figure's own node and band data, not invented.
- **No print page navigation.** The book has a fixed print equivalent, so a
  page-list is expected. `a11y.chapter_markers()` re-reads the PDF, strips the
  running head and folio, and locates each printed page opening in the reflowable
  HTML. 560 of 596 openings are anchored; the rest are left unanchored rather
  than guessed.
- **No landmarks, no semantic inflection, no scoped table headers.** All three
  are now present. ebooklib discards attributes on `<body>` when it serialises,
  so `set_body_types()` applies the inflection to the finished archive.
- **A cross-document `aria-describedby`.** The first attempt pointed the image
  at a description in another file, which is invalid; the link carries it instead.

**No conformance claim is made.** EPUB Accessibility 1.1 conformance rests on
human evaluation. Neither `dcterms:conformsTo` nor `a11y:certifiedBy` is emitted,
because no screen-reader evaluation has been performed and no certifier engaged.
The accessibility summary says so in plain words. Adding those fields before the
evaluation would be a false claim, not a formality.

## 7h. Composition

`scripts/typography.py` measures the rendered PDF for the classic composition
faults: widows, orphans, overfull lines, stranded headings, hyphen ladders and
runts. It reads geometry from the PDF rather than the source, so it checks what a
reader would see.

The first measurement found real defects: **39 widows, 10 orphans, 1 stranded
heading**. Two composition rules were missing:

- ReportLab allows widows by default. `allowWidows=0, allowOrphans=0` is now set
  on every paragraph style, so no paragraph leaves a single line stranded.
- `keepWithNext` on headings did not hold. Each heading now reserves room for
  itself plus three body lines through `CondPageBreak`, so a section never opens
  at the foot of a page.

Result: **0 major / 0 minor** across 694 pages in both editions. 274 runts
(a paragraph closing on a single short word) and one 1.8 pt italic overhang are
reported as informational; runts are a refinement for the human typesetting pass,
not a fault, and fixing them by rewording would alter the text.

Pagination moved from 687 to 694 pages as a consequence. The subject index, the
monochrome edition, the EPUB page-list and all three cover wraps were rebuilt.

Five detector bugs had to be fixed before the numbers meant anything, and each
one produced a plausible but false result: a line's bounding box depends on
whether it contains a descender, so height cannot identify body type; a raised
superscript inflates the union box; a growing union box swallows the next line
down; a paragraph after a heading is set flush and is not a continuation; and a
chapter opening is not a continuation either. Block keys are `type`, not `t`,
which silently reduced the heading list from 696 entries to 65.

## 7i. Completion pass (30 November 2026)

The expert completion pass closed every open item and moved the status line to
READY FOR PUBLICATION. Decisions taken and where they are recorded:

- **No ISBN, by author decision** — printed nowhere; the copyright page states
  it; the cover's barcode reserve stays clear (`PUBLISHING_DECISION.md`).
- **Route and stock** — print-on-demand, published by the author, cream stock,
  the monochrome interior as the print file (`PUBLISHING_DECISION.md`,
  `PRINT_SPEC.md` §4).
- **Cover approved and installed** — clean builds replace the proof slug; the
  provisional identity panel is gone: PDF/DOCX open with a designed title page
  (edition label and typesetting colophon replace the provisional labels), the
  EPUB embeds the approved cover image as `cover-image` with a descriptive
  alternative text and a `epub:type="cover"` page, the TXT carries a clean
  title block (`COVER_APPROVAL.md`).
- **Biography** — final copy typeset from verified facts only, pronoun-free,
  with fill-or-delete slots for anything the author may add later
  (`AUTHOR_BIOGRAPHY_FINAL.md`).
- **Passes completed** — developmental edit, sensitivity read (the nine
  language flags adjudicated safe in context), proofread (two doubled-comma
  typos fixed; `scripts/proofread.py` added as a standing gate), indexer's
  review, screen-reader review at markup level. Reports in `production/`.
- **Pagination re-measured: 694 → 701 pp** (printer's count 702). The first
  PDF build under freshly installed ReportLab/pyphen re-broke lines across the
  book. Composition remains 0 major / 0 minor in both editions; everything
  keyed to pagination was re-cut (wraps, PRINT_SPEC, EPUB page-list, index).
  If a future library upgrade moves the page count again, re-cut the same set.

## 8. File map

```
data/book.json            architecture, metadata, palette
data/references.json      sources with evidence class and verification record
data/figures.json         original diagram specifications
manuscript/               controlled Markdown source (single source of truth)
scripts/model.py          parser and document model
scripts/theme.py          design tokens
scripts/figures.py        dual diagram renderers
scripts/pdf_render.py     typeset PDF
scripts/docx_render.py    DOCX
scripts/epub_txt_render.py EPUB 3 and TXT
scripts/build.py          assembly and the four-format build
scripts/workbook.py       companion workbook
scripts/qa.py             quality assurance
scripts/registers.py      production and reference registers
_tmp/                     regenerated indexes, references and figure rasters
deliverables/             output files
production/               registers, specification, manifest, checkpoints
qa/                       QA report, results, page proofs
```
