---
title: Design System Specification
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: PRODUCTION MANAGEMENT — DOCUMENT BTS-PM-004
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: DRAFT v0.1 FOR INSTITUTIONAL REVIEW — 28 December 2026
short_title: BTS Design System Specification
---
# 1. Purpose and status

This specification implements Section 30 (universal visual design standards) and Section 31 (institutional author credits) of the master production prompt across every programme deliverable: documents, presentations, slide images, video graphics, wall charts, infographics, flyers, certificates and branded items. It is version 0.1: the document templates it describes are already implemented and rendering (see Section 9), while slide, chart and certificate templates will be implemented at their respective phases and must conform to this specification.

# 2. Brand character

Premium, technical, trustworthy and secular. The visual identity communicates engineering competence: deep navy fields, metallic silver structure, graphite text, restrained gold accents, and safety yellow or red reserved strictly for warnings and safety content. Imagery is documentary and photorealistic — real workshops, real components, diverse professional technicians — never decorative CGI, cartoon illustration or fantasy mechanics. The institution is credited by its exact name in text; **no institutional logo is used anywhere**.

# 3. Colour palette

| Name | Hex | Role | Usage rule |
|---|---|---|---|
| Midnight Navy | #14263F | Primary field, headings, covers, table headers | Dominant brand colour |
| Deep Navy | #0E1E33 | Cover bands, footers on dark fields | Same family as Midnight Navy |
| Metallic Silver | #C7CEDA | Secondary text on navy, rules, diagram structure | Never as body text on white at small sizes |
| Graphite | #333A45 | Body-adjacent headings, captions | Supporting neutral |
| Ink | #212B36 | Body text on white/ivory | Default text colour |
| Professional Gold | #C9A24B | Accent rules, highlights, certificate trim | Sparing; never for body text |
| Gold Dark | #9A7B24 | Small gold text on light backgrounds | Minimum contrast for accessibility |
| Safety Yellow | #F2C200 | Safety warnings, hazard labelling only | Never decorative |
| Controlled Red | #B42318 | Danger/critical warnings only | Never decorative |
| Clean White | #FFFFFF | Page background | With ivory call-outs |
| Ivory | #FAF7EF | Call-out boxes, certificate fields | Warm contrast to navy/gold |
| Mist Grey | #EEF2F5 | Alternating table rows | Subtle banding only |

Contrast rule: body text must meet WCAG AA contrast on its background. Silver #C7CEDA is restricted to large text or text on navy; gold text on white is restricted to headings of 14pt or larger, otherwise Gold Dark is used.

# 4. Typography

Approved type families (appropriately licensed, per Section 30): Montserrat, Inter, Roboto, Source Sans 3, Oswald, Merriweather.

**Implemented document system (v0.1):** PDFs embed the openly licensed Inter family (400/500/600/700/800, with italics) for headings, tables and interface text, and Source Serif 4 for body text and cover display type — a serif body significantly improves sustained reading of long textbook chapters. DOCX files name the same families and additionally name Montserrat for headings, so Word installations with Montserrat installed render the intended display face; where it is absent, Word substitutes cleanly.

| Role | Family | Weight | Size guide |
|---|---|---|---|
| Cover display | Source Serif 4 (PDF) / Montserrat (slides, print) | Bold | 28–40pt |
| Chapter / H1 | Inter / Montserrat | ExtraBold–Bold | 15–17pt, navy |
| H2 | Inter / Montserrat | Bold | 12–13pt, navy |
| H3 | Inter / Montserrat | Bold | 11pt, graphite-navy |
| Body | Source Serif 4 / Inter | Regular | 10.5–11pt, 1.5 leading |
| Tables and captions | Inter | Regular/Bold headers | 8.5–9.5pt minimum |
| Slide body | Inter / Montserrat | Regular | 24pt minimum at 1920px-equivalent; never below 18 |
| Footer credit | Inter | Medium, tracked capitals | 7–9pt (print), proportionate in media |

Rules: British or American spelling may be used but must be consistent within a document and recorded at QA. Technical terms are defined at first use. Numerals in specifications carry units; electrical quantities follow IEC symbol conventions (V, A, Ω, W) with Ω rendered in a font that contains the glyph.

# 5. Document layout system

- **Page:** A4 (210 × 297mm) for prospectus, handbooks, workbook and certificates; A5 pocket format only for the condensed pocket guide, with a companion A4 PDF.
- **Margins:** 17mm left/right, 18mm top (below header rule), 16mm bottom.
- **Cover:** full-bleed midnight navy, deep-navy top band, gold rule above the footer zone, centred institutional eyebrow in silver, serif display title in white, italic gold subtitle, gold divider, then organised-by / mode / duration / website / status lines. No logo, no photograph competing with the title block on document covers; photographic covers are produced for the textbook and handbooks under the same navy/gold frame.
- **Running footer (every content page):** left — TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA; centre — document status (for example DRAFT FOR REVIEW); right — page number. A thin gold rule sits below the header line. These elements are generated by the template system, not typed into body text, so they cannot drift.
- **Headings:** numbered (1., 1.1, 1.1.1), navy, kept with following text; chapters start on a new page in the textbook.
- **Tables:** navy header row with white bold text and gold underline, light grid, alternating Mist Grey rows, header repeated on every page. No table may require landscape rotation in documents; wide matrices are split or summarised with detail moved to text.
- **Call-outs:** safety warnings use bordered ivory boxes with a gold left bar in documents; in slides and charts, safety yellow is added only where the content is genuinely a hazard warning. Each call-out is a real text element, never baked into an image.
- **Contents:** generated automatically with page numbers in PDF; DOCX carries a field-based table of contents refreshed with one click in Word.
- **Accessibility:** searchable text in all PDFs, tagged heading structure in DOCX, minimum type sizes as above, and colour never used as the sole carrier of meaning (warnings also carry the word WARNING/CAUTION).

# 6. Presentation and slide-image system (Phases 07–08)

- **Canvas:** 16:9, authored at 3840 × 2160. Every slide is exported as an individual PNG at exactly 3840 × 2160 pixels, in addition to PPTX and PDF compilation. Collages are prohibited.
- **Layout grid:** 5% safe margins; footer band at bottom containing the exact institutional name in silver capitals on navy, slide title zone top-left, module/Day tag top-right, gold rule separating footer from content.
- **Structure per module:** the 20-step recommended structure in Section 10 of the master prompt (opening, introduction, objectives, concepts, principles, components, functions, architecture, mechanisms, tools, diagnostics, demonstration, common faults, troubleshooting, break, safety, case study, practical exercises, summary, closing).
- **Text discipline:** maximum one governing idea per slide; body copy at or above the minimum sizes in Section 4; formulae rendered as text with units; diagram labels as real text layers. Slides are built programmatically from structured content so that text remains editable and accurate — photographic backgrounds carry no generated lettering.
- **Transitions:** cinematic but restrained (cross-dissolve and motivated push transitions in video rendering); no decorative animation that delays comprehension.

# 7. Wall charts, infographics and flyers (Phases 13, 14, 20)

- **Wall charts:** A2, A3 and A4 editions of each of the 20 subjects, print-ready PDF with 300 DPI rasterised photography, vector-sharp labels, colour-coded systems (consistent across the set: red = danger/hot pressurised, yellow = caution, blue = electrical information, green = safe/verified findings), explanatory caption strip, and the institutional name in the footer. No logo.
- **Infographics:** one learning objective each; delivered as individual square (1080 × 1080), portrait (1080 × 1350) and landscape (1920 × 1080) PNG masters with matching PDFs; mobile-legible type (minimum effective 14px at mobile width).
- **Flyers:** each mandated size produced as a separate independent image — square 1080 × 1080, portrait 1080 × 1350, WhatsApp Status/Stories 1080 × 1920, widescreen 3840 × 2160, website banner 2048 × 1024, A4 print 2480 × 3508 at 300 DPI, A3 print 3508 × 4961 at 300 DPI — with pixel dimensions verified after production. Dates, prices and contact numbers appear only if institutionally confirmed.

# 8. Photography, illustration and video direction

- **Photography:** hyper-photorealistic, authentic workshop and laboratory environments, correct mechanical arrangement, culturally diverse technicians in correct PPE, clean tools and components, shallow documentary depth of field for close-ups. No third-party brand badges in focus, no watermarks, no distorted hands or components.
- **Diagrams:** clean vector schematics with numbered call-outs and a legend; engineering accuracy takes priority over decoration. Every diagram states whether it is generic or represents a specific system family.
- **Video:** documentary educational style, 16:9 4K masters, on-screen typography following this system, steady motivated camera movement, cutaways to component detail, and no character animation. Lower-third safety reminders appear at every high-risk segment. Visual variation is introduced approximately every 15–30 seconds of narration.
- **Never:** institutional logo, faith-related content, cartoon imagery, decorative CGI, illegible generated text, misleading simplifications.

# 9. Implemented templates (v0.1)

The shared builder at `00_Production_Management/tools/build_document.py` is Template System v0.1. It converts Markdown masters to styled PDF (embedded Inter/Source Serif 4, designed navy cover, automatic contents with page numbers, footer system, styled tables and call-outs) and editable DOCX (Montserrat/Inter styles, shaded tables, footer with page field, field-based contents). All Batch 1 documents were produced with it and visually checked. Slide, chart, infographic, certificate and template-spreadsheet templates will be added as versioned tools at their phases without changing the colour, type or footer rules above.

# 10. Naming, versioning and file discipline

Folders 00–27 as specified; filenames `BTS_…` descriptive with day/module numbers zero-padded; versions `v0.1` drafts incrementing to `v1.0` only at APPROVED_FOR_PUBLICATION. Markdown (or structured source) is retained beside DOCX for every document so outputs can be regenerated. Binary masters (fonts, photographic assets) live under `00_Production_Management/assets/` with licence notes. Large rendered media are staged to institutional cloud storage and referenced from the manifest rather than committed as oversized repository files.

# 11. Do / do not summary

**Do:** exact institutional name as footer credit on slides, charts, infographics and document pages; consistent navy/gold system; real editable text; labelled diagrams; verified dimensions and page counts. **Do not:** use any institutional logo image; add faith-related content to slides or videos; substitute collages for individual images; bake text into generated imagery; invent dates, fees, specifications or approvals; or decorate safety content.

---

*End of BTS-PM-004 v0.1. Amendments require a checkpoint entry in BTS-PM-005 and a version increment.*
