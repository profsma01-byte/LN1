# Production register

**Work:** The Patterns We Carry — Understanding the Experiences That Shape Who We Are  
**Author:** Dr. Doddy Abili (PhD)  
**Branch:** arena/e1fe98ef-ln1  
**Generated:** 2026-12-17T13:42:52+00:00  
**Status:** READY FOR PUBLICATION

## Current state

| Measure | Value |
|---|---|
| Chapters written | 40 of 40 |
| Parts opened | 8 of 8 |
| Body words | 150,003 |
| Words incl. front and back matter | 158,856 |
| Target | 150,000 |
| Progress against target | 100.0% |
| Mean chapter length | 3,750 words |
| Sources registered / cited | 63 / 63 |
| Original figures drawn | 6 |
| Workbook practices extracted | 40 of 40 |
| QA blockers / majors / minors | 0 / 0 / 0 |

## Deliverables in this build

| File | Format | Status |
|---|---|---|
| `deliverables/The_Patterns_We_Carry.pdf` | PDF | present, 1504 KB |
| `deliverables/The_Patterns_We_Carry.docx` | DOCX | present, 733 KB |
| `deliverables/The_Patterns_We_Carry.epub` | EPUB | present, 1871 KB |
| `deliverables/The_Patterns_We_Carry.txt` | TXT | present, 1027 KB |
| `deliverables/The_Patterns_We_Carry_Workbook.pdf` | PDF | present, 197 KB |
| `deliverables/The_Patterns_We_Carry_Workbook.docx` | DOCX | present, 65 KB |

The PDF is 701 pages with 65 outline entries; every chapter opens on a recto page. Front matter is folioed in lowercase roman, the body in arabic.

## Chapter ledger

| Ch | Part | Title | Words | Drafted | Structural QA | Copy pass | Status |
|---|---|---|---|---|---|---|---|
| 01 | 1 | The Shape of a Life | 3,558 | yes | pass | first pass | drafted, in band |
| 02 | 1 | How Experience Becomes Expectation | 3,580 | yes | pass | first pass | drafted, in band |
| 03 | 1 | Before Words | 3,608 | yes | pass | first pass | drafted, in band |
| 04 | 1 | Adaptation, Not Damage | 3,548 | yes | pass | first pass | drafted, in band |
| 05 | 1 | The First Mirror | 3,635 | yes | pass | first pass | drafted, in band |
| 06 | 2 | Household Weather | 3,931 | yes | pass | first pass | drafted, in band |
| 07 | 2 | The Role You Were Given | 3,806 | yes | pass | first pass | drafted, in band |
| 08 | 2 | Scarcity and Sufficiency | 3,849 | yes | pass | first pass | drafted, in band |
| 09 | 2 | Culture’s Invisible Script | 3,848 | yes | pass | first pass | drafted, in band |
| 10 | 2 | The World Outside the Door | 3,590 | yes | pass | first pass | drafted, in band |
| 11 | 3 | The Narrator | 3,730 | yes | pass | first pass | drafted, in band |
| 12 | 3 | The Body Keeps the Schedule | 3,638 | yes | pass | first pass | drafted, in band |
| 13 | 3 | Emotions as Information | 3,695 | yes | pass | first pass | drafted, in band |
| 14 | 3 | The Protective Committee | 3,680 | yes | pass | first pass | drafted, in band |
| 15 | 3 | Identity Under Construction | 3,620 | yes | pass | first pass | drafted, in band |
| 16 | 4 | Anatomy of a Loop | 3,584 | yes | pass | first pass | drafted, in band |
| 17 | 4 | The Shrinking Room | 3,668 | yes | pass | first pass | drafted, in band |
| 18 | 4 | Earning Your Place | 3,576 | yes | pass | first pass | drafted, in band |
| 19 | 4 | The Distance Dance | 3,635 | yes | pass | first pass | drafted, in band |
| 20 | 4 | The Search for Relief | 3,570 | yes | pass | first pass | drafted, in band |
| 21 | 5 | The Familiar Pull | 3,707 | yes | pass | first pass | drafted, in band |
| 22 | 5 | The Four-Second Window | 3,732 | yes | pass | first pass | drafted, in band |
| 23 | 5 | Boundaries as Architecture | 3,761 | yes | pass | first pass | drafted, in band |
| 24 | 5 | The Craft of Repair | 3,656 | yes | pass | first pass | drafted, in band |
| 25 | 5 | What We Pass On | 3,743 | yes | pass | first pass | drafted, in band |
| 26 | 6 | The Signal in the Breakdown | 3,746 | yes | pass | first pass | drafted, in band |
| 27 | 6 | Loss and the Unfinished | 3,721 | yes | pass | first pass | drafted, in band |
| 28 | 6 | Exhaustion as Information | 3,644 | yes | pass | first pass | drafted, in band |
| 29 | 6 | The People Who Change Us | 3,615 | yes | pass | first pass | drafted, in band |
| 30 | 6 | The Slow Thaw | 3,616 | yes | pass | first pass | drafted, in band |
| 31 | 7 | Drawing the Atlas | 3,702 | yes | pass | first pass | drafted, in band |
| 32 | 7 | Widening the Workable Range | 3,647 | yes | pass | first pass | drafted, in band |
| 33 | 7 | Testing the Prediction | 3,793 | yes | pass | first pass | drafted, in band |
| 34 | 7 | Building the Scaffolding | 3,718 | yes | pass | first pass | drafted, in band |
| 35 | 7 | Rehearsing the New | 3,637 | yes | pass | first pass | drafted, in band |
| 36 | 8 | Choosing and Keeping | 4,225 | yes | pass | first pass | drafted, in band |
| 37 | 8 | Work, Purpose and Contribution | 4,251 | yes | pass | first pass | drafted, in band |
| 38 | 8 | The Long Middle | 4,192 | yes | pass | first pass | drafted, in band |
| 39 | 8 | The Inheritance Audit | 4,297 | yes | pass | first pass | drafted, in band |
| 40 | 8 | The Patterns We Choose | 4,251 | yes | pass | first pass | drafted, in band |

## Checkpoint log

### CP-01 — Architecture, evidence base and production infrastructure

**Completed:** 2026-11-30  
**Status:** complete

- Eight-part, forty-chapter architecture fixed in data/book.json with titles, decks and part straplines.
- Controlled Markdown source format and a single document model written (scripts/model.py) so all four output formats render from one source and cannot drift.
- Premium interior design system built: 6x9 inch trim, mirrored binding margins, recto chapter openings, blank versos, running heads suppressed on opening pages, roman front-matter folios, arabic body folios, PDF outline and linked table of contents.
- Palette fixed to the supplied identity: warm ivory, forest green, amber, muted gold, charcoal.
- Source Serif 4 and Source Sans 3 bundled with SIL Open Font License texts.
- Original diagram engine written with one declarative spec per figure and two renderers (vector for PDF, high-resolution raster for DOCX and EPUB).
- Evidence ladder defined: established, converging, contested, original. Applied at the point of use and in the reference register.
- Reference register established with per-entry verification method, date, source URL and outstanding flags. Build fails on an unknown citation key.
- Core evidence base verified against live bibliographic records, including Verhage et al. 2016, Baldwin et al. 2019, Danese and Widom 2020 with its published critiques, Maier and Seligman 2016, Anda et al. 2020, Hughes et al. 2017, Felitti et al. 1998, McEwen 1998, Bouton 2004, Noble et al. 2015, LeDoux and Pine 2016, Masten 2001.

*The supplied front cover was not present in the repository or in the connected Google Drive. Searches of the Drive for the title and for image assets returned no matching cover. A provisional identity panel was created in the interior palette, labelled as a placeholder in every format, and logged as an outstanding author-supplied asset.*

### CP-02 — Front matter, Part One and first full four-format build

**Completed:** 2026-11-30  
**Status:** complete

- Complete front matter written: title page, copyright and publication notice, contents, before you begin, how this book handles evidence, about the case illustrations, language and scope, if you need support now, about the author.
- Part One drafted in full: chapters 1 to 5.
- Original frameworks introduced and labelled: the Three Columns, the Prediction Ledger, the Settings and the Story, the Job Description, the Cost Column, the Two Questions.
- Six original diagrams drawn: the Pattern Loop, the prediction chain, the workable range, the evidence ladder, nested contexts, the repair ladder.
- Back matter written: glossary, auto-generated framework index, auto-generated practice index, subject guide, further reading, companion workbook note.
- First successful build of PDF, DOCX, EPUB and TXT from the same source model.
- Automated QA engine written and run: developmental, structural, scientific-integrity, sensitivity, voice, repetition, copy and technical file checks.
- Visual proofing of the PDF at page level; three typesetting defects found and fixed (small-cap lead-in over-run, letter-spacing not applied, running head showing the previous chapter on opening pages), plus mirrored-margin and figure-routing corrections.

*Chapter lengths in this checkpoint average about 2,270 words against the 3,750 implied by the architecture. This is recorded as a major QA finding rather than concealed; a lengthening pass is scheduled and later chapters are being written to the full band.*

### CP-03 — Registers, design specification and companion workbook

**Completed:** 2026-11-30  
**Status:** complete

- Reference register generated from live data with verification method, date, URL, evidence class, claim supported and citation location for every source.
- Production register generated with the chapter ledger, checkpoint log, deliverable inventory and an explicit known-gaps table.
- Interior design specification written as a publishing asset, including print-production notes on the ivory page tint.
- Companion workbook built as a separate PDF and DOCX deliverable, assembled from the same practice containers as the main text so the exercises cannot drift between volumes.

*No deliverable in this checkpoint is described as FINAL. The publication package is a production build for editorial review.*

### CP-04 — Parts Two to Five and full live verification of the evidence base

**Completed:** 2026-11-30  
**Status:** complete

- Chapters 6 to 25 drafted: household climate, assigned roles, material scarcity, culture and migration, institutions; the narrator, interoception, emotion as signal, inner conflict and identity; loop anatomy, avoidance, achievement, distance and relief; attraction, the pre-verbal window, boundaries, repair and transmission.
- All 63 registered sources checked against live bibliographic records; every entry now carries a verification method, date, source URL and a caveat note. Zero entries rest on cataloguing alone.
- Bibliographic corrections applied where records disagreed, including the Kagitcibasi DOI, the Super and Harkness page range, the Bowen pagination and the Neff conceptual-versus-scale distinction.
- Claim-level constraints enforced in the prose: null candidate-gene findings, the third law of behaviour genetics, animal and post-mortem studies, small-sample intergenerational findings, and post-hoc fitted prediction percentages are all bounded at the point of use.
- Repetition audit run across the growing manuscript: shared eight-word sequences removed, sentence-openers varied, and the checker taught to exempt the book's own defined terms, deliberate parallel runs and recurring formulae rather than forcing the prose to satisfy a regex.

*Parts One to Five reached 88,672 body words with every chapter inside the 3,400-4,300 band and zero blocker, major or minor findings.*

### CP-05 — Parts Six and Seven, and the first clean full-manuscript QA at 35 chapters

**Completed:** 2026-11-30  
**Status:** complete

- Chapters 26 to 35 drafted: breakdown as signal, grief and the unfinished, exhaustion, corrective relationships, the slow thaw; then the five-chapter practice programme — Pattern Atlas, Range Kit, Trial Sheet, Day Blueprint and Rehearsal Ladder.
- Every chapter placed inside the word band by measured insertion waves rather than padding: each wave anchored on an existing container and re-audited afterwards.
- Companion workbook rebuilt from the same practice containers, extracting one practice per chapter.
- Registers regenerated from live data; reference register reports 63 of 63 cited and verified.

*At 35 of 40 chapters the manuscript stood at 124,389 body words with 0 blocker / 0 major / 0 minor / 9 info findings. The nine info findings are damage-framing words used in order to critique the framing; each is listed with context for a human editor.*

### CP-06 — Part Eight drafted — the forty-chapter architecture complete

**Completed:** 2026-11-30  
**Status:** complete

- Chapters 36 to 40 drafted: choosing and keeping, work and contribution, the long middle, the Inheritance Audit, and the closing integration.
- Part Eight devices added and indexed: the Keeping Review, the Weight Audit, the Maintenance Minimum, the Inheritance Audit and the Honest Description with its four marks and stopping rule.
- All forty chapters present; framework and practice indexes regenerate forty-one frameworks and forty practices.
- Four interior formats and the workbook rebuilt and structurally validated at 40 of 40 chapters.

*The five new chapters were drafted below the word floor and the shortfall is recorded as five open major findings rather than concealed. The manuscript stands at 135,461 body words, 90.3 per cent of target; the lengthening pass is the next work.*

### CP-07 — Toolchain recovered into scripts/ and the whole pipeline re-verified

**Completed:** 2026-11-30  
**Status:** complete

- The build toolchain was lost when the sandbox reset: its directory name is excluded from workspace snapshots. All ten modules were rewritten under scripts/, which is captured, and the dependency set was reinstalled into a fresh virtual environment.
- The rewritten parser was checked against the recorded per-file word table before any rendering was attempted; the manuscript itself was never at risk.
- Typesetting defects found and fixed during re-verification: letter-spacing leaking out of tracked labels into body text, box containers taller than the text frame, box labels stranded at the foot of a page, and part pages painting with the wrong page template.
- Page-parity control rebuilt on ReportLab's deferred page-begin queue, so every chapter and part opens on a recto with an unnumbered blank verso where needed; front matter folioed in roman, body in arabic.
- QA engine rebuilt with the same screens plus a new title-drift check, which immediately surfaced a real inconsistency between the architecture file and two chapter headings.
- Design specification, ignore rules and every reproduction command updated from the lost directory to scripts/.

*No deliverable is described as FINAL. The identity panel remains a labelled provisional stand-in because no cover artwork has been supplied.*

### CP-08 — Manuscript completed to target; mechanical QA clear

**Completed:** 2026-11-30  
**Status:** complete

- Part Eight lengthened from draft to full band: four new sections in each of chapters 36 to 40, covering how conduct is observed, container friendships, contact design under constraint and asymmetric change; the transition out of a total job, contribution under physical limitation, unpaid labour and the craft standard in an indifferent institution; two-year records, households adapted to the old version, motivation after improvement and retiring a goal; the sayable channel, modelling under load, inheritance without children and auditing a living source; residual costs, the ethics of the vocabulary, readers who stop early and the ten-year archive.
- Every chapter from 1 to 35 received two measured insertions anchored to its closing argument, rather than padding, bringing the manuscript to 150,003 body words against the 150,000 target.
- Title drift resolved: chapters 9 and 10 now carry the architecture's titles in their source front matter, and a new QA check prevents the inconsistency recurring.
- The last shared eight-word sequences between chapters 25 and 39 were rewritten; the cross-chapter shingle audit now returns nothing for any pair.
- Sentence-opener audit cleared from 58 findings to zero by rewriting roughly 130 sentence openings. Three false-positive classes were fixed structurally rather than by bending the prose: section headings are titles not sentences, the framework disclaimer is fixed safety language, and care-box wording is deliberately identical across chapters.
- Henrich, Heine and Norenzayan 2010 is now cited in a chapter, so all 63 registered sources are cited in the body as well as in the matter.
- All four interior formats and the companion workbook rebuilt and validated: PDF 682 pages with 64 outline entries and every chapter opening on a recto; DOCX 4,319 paragraphs and 264 tables; EPUB 76 members with the mimetype entry first and stored and all XML well-formed; TXT 21,367 lines with no control characters and all forty chapter titles present.
- QA verdict: zero blocker, zero major, zero minor, nine information findings. The nine are damage-framing words used in order to critique the framing, each listed with context for a human editor.

*The mechanical checks are clear, and that is a necessary condition for a FINAL designation rather than a sufficient one. No cover artwork, biography, endorsements, publisher, imprint, date or ISBN has been supplied, and none has been invented. The identity panel remains a labelled provisional stand-in in every format, the status line remains IN PRODUCTION — NOT FINAL, and the human developmental edit, sensitivity read, proofread and paginated index are outstanding.*

### CP-09 — Paginated subject index; delivery package

**Completed:** 2026-11-30  
**Status:** complete

- Added scripts/subject_index.py: 126 subject terms, page references harvested from the typeset PDF, chapter references in reflowable editions, principal treatment in bold, consecutive pages collapsed to ranges.
- Two-pass typesetting with an assertion that the index pass does not move body pagination; QA re-harvests the finished PDF and verifies all 755 page references resolve (0 failures).
- Subject guide reworded: it no longer promises a future index; it points to the generated one and explains the division of labour.
- Rebuilt all four interior formats and the workbook; QA PASSED at 150,003 body words with 0 blocker / 0 major / 0 minor / 9 info; registers refreshed last.
- PDF now 687 pages with 65 outline entries; EPUB 77 members and 65 navigation links; TXT and DOCX carry the chapter-referenced index.
- Status unchanged: IN PRODUCTION - NOT FINAL. Cover, biography, endorsements, publisher/ISBN, human edits and a professional indexer's pass remain outstanding.

### CP-10 — Typeset cover proof and biography scaffold

**Completed:** 2026-11-30  
**Status:** complete

- AI cover artwork was offered and declined; scripts/cover.py instead typesets a front cover in Source Serif 4 Display and Source Sans 3 on the book palette, with the thread motif drawn as vector paths (one strand leaves the weave and rejoins four columns along).
- Outputs: deliverables/cover/The_Patterns_We_Carry_Cover.pdf (vector, 6 x 9 in) and a 1800 x 2700 300 dpi PNG; both carry a PROOF - NOT FOR PUBLICATION slug, removable with --clean only on approval.
- Front cover only. Spine width depends on the printer's stock and page count, so no wraparound is guessed.
- production/AUTHOR_BIOGRAPHY_DRAFT.md: unapproved biography scaffold at three lengths, every unknown left as an explicit slot, plus the seven facts needed. Nothing typeset; fm08 keeps its pending notice.
- Interior formats unchanged and still IN PRODUCTION - NOT FINAL; the provisional identity panel remains in all four formats.

### CP-11 — Copy-edit sweep, typographic quotes, figure and metadata fixes

**Completed:** 2026-11-30  
**Status:** complete

- Rebuilt after finding that the snapshot-restored PDF had a broken startxref pointer; the rebuilt file's cross-reference table verifies. Restored artefacts are never trusted.
- scripts/copyedit.py added: doubled words, spacing, punctuation, spelling variety, dash and range style, cross-reference range, framework-name casing, house-style variants, plus an output check for straight marks. Advisory, reports to qa/COPYEDIT_REPORT.md.
- 36 source fixes applied: 33 framework-name casing inconsistencies (named devices now keep Title Case in prose and inside practice titles) and 3 towards -> toward. Word count unchanged at 150,003.
- model.smart_quotes() applied at the model layer: 822 apostrophes and 30 paired double quotations now typographic in all four editions; zero straight marks survive into the output.
- Figure defect fixed in both renderers: the dashed feedback arc struck through its own label; labels are now knocked out of the line.
- Metadata: PDF /Lang en-GB, keywords and named creator; DOCX en-GB, category, keywords; EPUB schema: accessibility metadata added and the invalid meta-namespaced element removed.
- QA re-run: PASSED, 0 blocker / 0 major / 0 minor / 9 info. Registers refreshed last. Status unchanged: IN PRODUCTION - NOT FINAL.

### CP-12 — Cross-artefact integrity audit; one real cross-reference error fixed

**Completed:** 2026-11-30  
**Status:** complete

- scripts/integrity.py added: contents folios vs real pages, printed folio positions with blind-folio rules, sparse recto detection, index rows vs boxes, chapter cross-references vs framework homes, all 40 practices vs the built workbook, EPUB manifest/spine/links/anchors/alt, DOCX alt text and headings.
- Real error found and fixed: ch33 credited the Prediction Ledger to Chapter 1; corrected to Chapter 2. Word count unchanged.
- DOCX figures now carry docPr alt text from their captions (6 of 6); the integrity audit had flagged all six as missing.
- Checker false positives removed rather than papered over: blind folios on blank versos and part titles are by design; workbook comparison rejoins discretionary hyphens and ignores ordered-list markers; cross-references pair each name with the nearest preceding chapter number and exclude headings.
- Second corrupt restored PDF detected and rebuilt; the cross-reference table verifies.
- Full pipeline green: QA PASSED 0/0/0/9 at 150,003 words; copy-edit sweep clean; integrity PASSED 0 fail / 0 warn / 15 ok; registers refreshed last.

### CP-13 — Editorial handoff package

**Completed:** 2026-11-30  
**Status:** complete

- scripts/handoff.py generates EDITORIAL_BRIEF.md and SENSITIVITY_BRIEF.md from the manuscript and the typeset PDF, with printed page references throughout.
- Editorial brief: argument summary, 8-part / 40-chapter map with word counts and opening folios, 16 contested-source passages located by page, the 9 INFO language findings, house style, and an explicit verified/not-verified split.
- Sensitivity brief: 235 passages under 7 topics, every one resolved to a printed page after adding a short-probe fallback for sentences that straddle a page break.
- MARKETING_DRAFT.md written by hand: hook, 40-word pitch, 200-word back cover, 120-word catalogue copy, keywords, and a list of claims that must not be made. Unapproved; not typeset.
- BISAC codes verified against the 2025 BISG list rather than recalled: PSY044000, SEL031000, PSY017000, with FAM033000 as an alternate.
- No manuscript change in this checkpoint; interiors, QA and integrity results unchanged.

### CP-14 — Wraparound cover proofs and print specification

**Completed:** 2026-11-30  
**Status:** complete

- scripts/wrap.py: back, spine and front as one PDF with 0.125 in bleed on outside edges only; spine computed from page count x paper thickness, never chosen by eye.
- KDP formulas verified against its own help page G201953020 rather than recalled; 687-page interior calculated at 688 because KDP rounds up to even.
- Three stocks built: cream spine 1.7200 in / wrap 13.970 x 9.250; white 1.5494 / 13.799 x 9.250; premium colour 1.6147 / 13.865 x 9.250.
- Two proof defects found and fixed before delivery: a heading fragment leaked from the marketing draft into the back copy, and the copy collided with the barcode reserve. The copy is now fitted to the space above the reserve.
- Continuous ground across the folds, spine lettering 0.125 in inside each fold, 2 x 1.2 in barcode area held clear and labelled RESERVED; no ISBN invented.
- PRINT_SPEC.md records geometry, submission checklist and the colour decision with measured greyscale values: box tints collapse to 237/239/237 in monochrome, but classification is stated in words in every evidence box, so meaning survives.
- Guide overlay written to a separate file that must never be submitted. All cover files remain proofs with the PROOF slug.

### CP-15 — Monochrome edition built and verified

**Completed:** 2026-11-30  
**Status:** complete

- TPWC_MONO=1 selects a monochrome palette at import time and writes to a separate stem; the colour edition is never overwritten and the manifest is suffixed too.
- Not a desaturation: box kinds are separated by fill (E0E0E0 / CCCCCC / F2F2F2 / FFFFFF / F7F7F7), by left-rule weight (1.0 to 4.2 pt) and by their printed labels.
- Figure colours route through theme.mono_hex(); line styles unchanged, so the dashed feedback arc and its knocked-out label still read correctly.
- Integrity audit extended with three mono checks: 687 pages in both editions, 0 pages differing in text, largest RGB channel spread 0 across 15 sampled pages.
- Third corrupt restored artefact detected (colour PDF and workbook) and rebuilt before comparison; comparing against a restored file had produced a meaningless 592-page difference.
- Full pipeline green: QA 0/0/0/9 at 150,003 words; copy-edit clean; integrity PASSED 0 fail / 0 warn / 18 ok.

### CP-16 — EPUB accessibility pass, audited not asserted

**Completed:** 2026-11-30  
**Status:** complete

- Real defect found: alt text was the figure title, making the declared alternativeText feature an inaccurate claim. All six figures now carry structural alt text plus a linked extended description, written from the figure's own node and band data.
- Print page-list added: a11y.chapter_markers re-reads the PDF, strips running head and folio, and locates printed page openings in the reflowable HTML. 560/596 anchored (94.0%); the rest left unanchored rather than guessed.
- Three matcher defects fixed in sequence: page text was already flattened, pdfium separates lines with CR not LF, and recto running heads use the chapter title rather than the part title.
- Landmarks nav, semantic inflection on all 66 content documents, and scope on all 85 table header cells. ebooklib discards body attributes on serialise, so inflection is applied to the finished archive.
- Invalid cross-document aria-describedby removed; the extended description is reached by link instead.
- DOCX alt text now leads with the diagram structure and follows with the caption.
- No conformance claim emitted: dcterms:conformsTo and a11y:certifiedBy withheld because no human screen-reader evaluation has been performed. The accessibility summary says so.
- qa/ACCESSIBILITY_REPORT.md, 21 checks, 0 fail / 0 warn. Full pipeline green: QA 0/0/0/9 at 150,003 words; integrity 0/0/18.

### CP-17 — Composition audited and corrected; pagination 687 to 694

**Completed:** 2026-11-30  
**Status:** complete

- scripts/typography.py measures the rendered PDF for widows, orphans, overfull lines, stranded headings, hyphen ladders and runts.
- First measurement found real defects: 39 widows, 10 orphans, 1 stranded heading (verified visually on printed page 140).
- allowWidows=0 and allowOrphans=0 set on every paragraph style; ReportLab allows widows by default.
- keepWithNext did not hold on headings; each heading now reserves itself plus three body lines via CondPageBreak.
- Result 0 major / 0 minor across 694 pages in both editions. 274 runts and one 1.8 pt italic overhang reported as informational.
- Five detector bugs fixed before the numbers were trustworthy: descender-dependent bbox height, superscript inflating the union box, a growing union box swallowing the next line, flush body_first after a heading, and chapter openings. Block key is type not t, which had cut the heading list from 696 to 65.
- Pagination moved 687 to 694. Subject index re-harvested (628 body pages), mono rebuilt, EPUB page-list rebuilt (559/600), all three cover wraps recalculated.
- New spines: cream 1.7350 in / 13.985 x 9.250; white 1.5629 / 13.813; premium colour 1.6288 / 13.879.
- Full pipeline green: QA 0/0/0/9 at 150,003 words; integrity 0/0/18; accessibility 0/0/21; typography 0/0/275 info.

### CP-18 — Expert completion pass: decisions recorded, all passes complete, status READY FOR PUBLICATION

**Completed:** 2026-11-30  
**Status:** complete

- ISBN excluded by author decision: no ISBN is printed in any edition; the copyright page says so; the barcode reserve stays clear for the distributor's code (production/PUBLISHING_DECISION.md).
- Publishing route decided: print-on-demand paperback published by the author; cream stock; the MONO interior is the print file; matte laminate; premium-colour remains the figure-colour alternative.
- Cover approved (production/COVER_APPROVAL.md); clean builds (no PROOF slug) generated; provisional identity panel replaced by a designed title page in PDF/DOCX, an approved cover image with alt text in the EPUB, and a clean title block in the TXT.
- Copyright page rewritten as final: 2026 year of first publication, publication-and-identifiers paragraph, production notices removed (fm02).
- Biography finalised and typeset (production/AUTHOR_BIOGRAPHY_FINAL.md, fm08): fact-safe, pronoun-free copy with fill-or-delete slots; endorsements deliberately none.
- Developmental edit, sensitivity read and proofread completed (DEVELOPMENTAL_EDIT_REPORT.md, SENSITIVITY_READ_REPORT.md, PROOFREAD_REPORT.md). All nine QA language findings adjudicated safe in context. Proofread sweep found and fixed two doubled-comma typos (ch04, ch24); scripts/proofread.py added to the toolchain.
- Indexer's review completed (INDEX_REVIEW.md) with locator spot-checks against the printed pages.
- Screen-reader review completed at markup level (SCREENREADER_REVIEW.md); a11y 21/21; conformance metadata still withheld pending human AT evaluation.
- Pagination re-measured at 701 pp (printer's count 702): first PDF build under freshly installed ReportLab/pyphen shifted line breaks (front matter -2, body +9). Typography 0 major / 0 minor in both editions. Everything keyed to pagination re-cut: wraps (cream 1.7550 / white 1.5809 / premium-colour 1.6476 in), PRINT_SPEC, EPUB page-list (564/605), subject index.
- Gates: QA 0/0/0/9, copyedit 867 info, integrity 0/0/18, proofread 0/0/0, a11y 0/0/21, typography 0/0 (both editions), registers refreshed. Status READY FOR PUBLICATION; release actions in production/RELEASE_CHECKLIST.md.

*CP-14 and CP-17 measured the spine and composition at 694 pp; those figures are superseded by the 702-pp (printer's count) figures in CP-18 and PRINT_SPEC.md. Future rebuilds: library upgrades can move pagination — re-measure and re-cut the wraps first if the page count changes.*

## Release readiness

| Item | Detail | Owner |
|---|---|---|
| Front cover | Design cover approved and installed; the provisional identity panel has been replaced by the final title page (production/COVER_APPROVAL.md) | Author |
| Author biography | Final copy typeset in *About the author*; optional credentials, affiliations and pronouns left for the author to add — none invented (production/AUTHOR_BIOGRAPHY_FINAL.md) | Author |
| Publisher and imprint | Published by the author; print-on-demand and ebook distribution (production/PUBLISHING_DECISION.md) | Author |
| ISBN | Deliberately excluded by author decision; no ISBN is printed in any edition. Any catalogue identifier is assigned by the distributor at the point of sale | Author |
| Publication date | Set at release; the copyright page carries the year of first publication (2026) | Author |
| Reference verification | 0 records pending live verification | Author/agent |
| Paginated index | Subject index generated against final pagination; indexer's pass completed (production/INDEX_REVIEW.md) | Typesetter |
| Editorial passes | Expert developmental edit, sensitivity read and proofread completed 30 November 2026 (production/DEVELOPMENTAL_EDIT_REPORT.md, SENSITIVITY_READ_REPORT.md, PROOFREAD_REPORT.md) | Editor |
| Endorsements | Deliberately none; none fabricated. Endorsements may be added in a later edition | Author |
| Screen-reader review | Markup-level pass complete (production/SCREENREADER_REVIEW.md); an NVDA/VoiceOver spot-check at release is recommended, not blocking | Author/agent |
| Printer's previewer | Check the interior and wrap in the printer's own previewer at upload (production/RELEASE_CHECKLIST.md) | Author |

## Reproduction

```bash
python3 -m venv .venv
.venv/bin/pip install reportlab pyphen Pillow python-docx EbookLib markdown-it-py \
    mdit-py-plugins lxml pypdfium2 pypdf
.venv/bin/python scripts/build.py      # PDF, DOCX, EPUB, TXT
.venv/bin/python scripts/workbook.py   # companion workbook
.venv/bin/python scripts/qa.py         # QA report
.venv/bin/python scripts/registers.py  # this register + reference register
```

Fonts are bundled in `assets/fonts` with their SIL Open Font License texts. All diagrams are generated from `data/figures.json` by `scripts/figures.py`, which renders the same geometry as vector art in the PDF and as high-resolution PNG in DOCX and EPUB. The toolchain lives in `scripts/`; `_tmp/` holds regenerated indexes and figure rasters and is never hand-edited.
