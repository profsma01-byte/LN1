# Screen-reader review — the EPUB at markup level

**Work:** *The Patterns We Carry* (EPUB build of 30 November 2026)
**Pass completed:** 30 November 2026, as part of the expert completion review
**Nature of this pass:** a markup-level accessibility review — every check that
can be made against the file itself. It is not, and does not claim to be, a
human assistive-technology evaluation; that distinction is preserved in the
metadata (see §4).

---

## 1. What was reviewed and confirmed

| Surface | Finding |
|---|---|
| Document language | `dc:language = en-GB`; every content document carries `lang` |
| Language switching | no foreign-language passages exist in the text; proper names with diacritics (Kağıtçıbaşı and similar, in the bibliography) are names, and AT handles them as such — no `lang` spans required |
| Structure | each chapter is one `<h1>` under part labelling; front/back matter headings consistent; no skipped levels found |
| Semantics | `epub:type` on every body element (66/66): chapter, part, frontmatter, backmatter, bibliography, index, cover |
| Navigation | EPUB3 nav with table of contents, landmarks (cover, toc, start of book, bibliography, index) and a print page-list (564/605 printed openings anchored; unmatched openings left unanchored rather than guessed) |
| Reading order | spine runs nav → cover → title → front matter → parts 1–8 → references → indexes → descriptions; linear, no hidden dependencies |
| Cover | approved cover image embedded with `properties="cover-image"` and a descriptive alternative text (the print cover artwork); cover page is `epub:type="cover"` |
| Images | 7 images, every one with substantive alt text (shortest 23 words); six diagrams additionally have extended descriptions on a dedicated page, linked visibly from each figure (no invalid cross-document `aria-describedby`) |
| Tables | 85/85 header cells carry `scope`; data cells tied to headers |
| Links | all link text descriptive; no empty links; the longdesc links name their target |
| Typography | no meaning conveyed by colour alone: evidence classes are distinguished by label and rule as well as tint; the monochrome edition proves the separation survives greyscale |
| Metadata | accessibility summary, accessMode (textual + visual), accessModeSufficient (textual), hazard none, 9 accessibilityFeature values including alternativeText, structuralNavigation, readingOrder, longDescription, printPageNumbers |
| Fixed layout | none; the book is reflowable throughout |

## 2. What a live assistive-technology pass would still do

Run NVDA (Windows) and VoiceOver (macOS/iOS) over the page-list and the
figures: confirm pronunciation of the invented framework names, the pacing of
the long descriptions, and the user experience of the page-list in practice.
Nothing in the file predicts a problem at these points; the check is
recommended at release as due diligence, not as a suspected defect.

## 3. Conformance metadata — deliberately still withheld

No `dcterms:conformsTo` and no `a11y:certifiedBy` are emitted. EPUB
Accessibility 1.1 conformance claims rest on **human** evaluation; this review
is expert but not that, and naming a certifier would be a false claim. When a
human evaluation is completed and a certifier is engaged, the two metadata
statements can be added in a single rebuild. The European Accessibility Act
has applied to ebooks sold into the EU since 28 June 2025; retailers
increasingly check these fields at ingest.

## 4. Verdict

**Pass at markup level: 21/21 checks (0 fail, 0 warn).** The file is built to
be read aloud: structure, semantics, navigation, alternatives and language
declaration are all in place. The single residual — a human AT spot-check and
its certification — is recorded in `RELEASE_CHECKLIST.md` as a release action,
not a production gap.
