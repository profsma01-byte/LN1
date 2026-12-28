---
title: Batch 11 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-011
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 11 QA Report
---
# 1. Scope

Batch 11 (Checkpoint CP-011, 28 December 2026) completes Phase 07 (Presentations) and Phase 08 (Slide Images): BTS-PR-01, fourteen 16:9 PPTX lecture decks (BTS_DAY01…DAY14_Presentation.pptx), and BTS-PR-02, one individual 3840 × 2160 PNG per slide (320 files in `slide_images/`). Both formats are rendered from a single shared slide-data model extracted from the verified textbook chapters by the new `tools/generate_presentations.py`, guaranteeing deck/image consistency. Verification is against the BTS-PM-002 specifications (PR-01: "Minimum 20 slides per module; 280+ total; 16:9; institutional footer; no logo", gate Technical review; PR-02: "One 3840 x 2160 PNG per slide; minimum 280 files; no collages", gate Dimension verification). Machine evidence: `BTS_Batch11_QA_data.json`. Both deliverables remain **DRAFT_FOR_REVIEW**.

# 2. Verified measurements

| Deck (Day / Chapter) | Slides (PPTX read-back) | Slide PNGs |
|---|---|---|
| Day 01 (CH01) | 24 | 24 |
| Day 02 (CH02) | 21 | 21 |
| Day 03 (CH03) | 24 | 24 |
| Day 04 (CH04) | 21 | 21 |
| Day 05 (CH05) | 24 | 24 |
| Day 06 (CH06) | 24 | 24 |
| Day 07 (CH07) | 23 | 23 |
| Day 08 (CH08) | 22 | 22 |
| Day 09 (CH09) | 23 | 23 |
| Day 10 (CH10) | 22 | 22 |
| Day 11 (CH11) | 23 | 23 |
| Day 12 (CH12) | 23 | 23 |
| Day 13 (CH13) | 24 | 24 |
| Day 14 (CH14) | 22 | 22 |
| **Total** | **320** | **320** |

Every deck: slide size 13.333 × 7.5 in (aspect ratio 1.778 verified by read-back) ✓ minimum-20 rule ✓ (minimum deck = 21); every PNG exactly 3840 × 2160 px (all 320 measured, 0 wrong-size) ✓; ≥280 files ✓; one PNG per slide, no collages ✓; institutional footer on every PPTX slide and PNG ✓; no logo anywhere ✓.

# 3. Content structure per deck

Title slide (chapter, TB-ID, BTS-PR-01 Day) → learning objectives (chapter §x.2, first 8 + remainder note) → key terms (terminology section, term + first-meaning phrase; continuation slide where the list exceeds one slide) → chapter roadmap (content-section titles) → content-section slides (lead sentences of each content section, in chapter order) → both chapter schematic figures (embedded, captioned) → worked examples (titles + live-work cue) → simulated case studies (2) → safety and boundaries → professional pitfalls → chapter summary → close (references pointer, workbook link, discussion). Speaker notes on every PPTX slide cite the source chapter section. Decks contain no answers: review material is pointed to the textbook/workbook, keys remain solely in BTS-WB-02 — the workbook separation is preserved in slide form.

# 4. Accuracy and rendering checks

- **Extraction integrity:** slide bullets are lead sentences of the verified chapter sections (truncated at word boundaries with ellipsis); objectives/terms/pitfalls extracted by the programme's established parsers (terminology counts reconciled with the verified §x.3 tables — see §5 for the parser defect found and fixed in this batch).
- **Dual-renderer consistency:** PPTX (python-pptx) and PNG (Pillow) renders share one slide-data model per deck. Read-back verification: slide counts per deck match PNG counts exactly (320 = 320); aspect ratio 1.778 on all decks; PNG dimensions uniform.
- **Quantisation legibility:** PNGs are palette-quantised (adaptive 256 colours) to keep the 320-file set at reviewable size (≈24 MB total; unquantised estimates exceeded 100 MB). Title, figure and terminology slides were rendered, read visually, and confirmed legible with no banding damage to text or diagrams (Day 01 title/figure slides; Day 01/02 terminology slides). PPTX decks embed full-resolution figure PNGs and native text — the accessible master remains the PPTX.
- **Boundary fidelity:** Chapter 8 deck safety slide carries the HV recognition/referral boundary; Chapter 9 deck carries the §9.12 restraint boundary; Chapter 10 deck carries ADAS documentation/referral limits; Chapter 11 deck carries safety principles without numeric limits — all extracted from the verified chapter safety sections, none extended.
- **No logo / branding:** footers are text-only institution name + deck/slide identification, per specification.

# 5. Defects corrected in this batch

- **Day 02 below slide minimum (19 slides):** Chapter 2 has the fewest content sections. Corrected structurally, not by padding: a chapter-roadmap slide was added to every deck (standard lecture furniture), plus a guaranteed terminology-continuation slide and a section-split safeguard in the assembler. Result: minimum deck 21 slides.
- **Terminology parser set-logic bug (found via the Day 02 anomaly):** the presentations parser used `set(term) > set("-: ")` (strict superset) instead of "not subset", silently rejecting nearly all terms — source of near-empty key-terms slides in the first full run. Fixed, verified against chapter terminology tables (e.g., CH02: 0 → 15 terms), all decks regenerated, terminology slides visually re-checked (Day 01 slide 3, Day 02 slide 4).
- **First-full-run counts superseded:** the initial 305-slide run (incl. the 19-slide Day 02) was discarded in favour of the regenerated, verified 320-slide set; no first-run artifacts remain in the delivery folders.

# 6. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 remain OPEN; Phases 07–08 exit is met at DRAFT_FOR_REVIEW standard. Technical review (PR-01 gate) and R1/R2 gates still apply to publication and to any dependent video production from held chapter slides (Days 8–11 boundary content).
- Slide bullet text is necessarily compressed (lead sentences, truncated with ellipsis); the textbook chapter remains the authoritative full text, and speaker notes point to it section by section.
- PNG palette quantisation is a file-size measure for review copies; the PPTX decks are the lossless masters for Phase 09/10 video assembly.

# 7. Conclusion

Batch 11 passes verification: fourteen 16:9 decks of 21–24 slides (320 total, footer on every slide, no logo, no answers) with a matching set of 320 individual 3840 × 2160 slide PNGs, dual-rendered from one verified slide model and visually spot-checked. Checkpoint **CP-011** is recorded as VERIFIED in BTS-PM-005 and **Phases 07 and 08 are complete** at DRAFT_FOR_REVIEW standard; BTS-PR-01 and BTS-PR-02 are now DRAFT_FOR_REVIEW in BTS-PM-002 (28 items remain NOT_STARTED). Next in order: Phase 09 video scripts and narration (BTS-NR-01), recorded with the selected production voice voice-00.

---

*End of BTS-QA-011. Evidence file: BTS_Batch11_QA_data.json.*
