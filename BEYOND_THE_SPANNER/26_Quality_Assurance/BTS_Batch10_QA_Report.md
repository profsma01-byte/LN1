---
title: Batch 10 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-010
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 10 QA Report
---
# 1. Scope

Batch 10 (Checkpoint CP-010, 28 December 2026) completes Phase 06 (Reference Handbooks): BTS-HB-01 to HB-05 (15,000+ words each), the BTS-HB-06 Troubleshooting Pocket Guide and the BTS-HB-07 OBD-II Reference Guide, generated from the verified textbook chapters by the new `tools/generate_handbooks.py` (chapter core text — overview through case studies, assessment sections excluded — with handbook introductions, part briefings, checklists/quick-reference apparatus, consolidated glossaries and unified references). The batch also records completion of the standing-order **voice audition**: the user selected **voice-00** (educational narration) as the programme production voice, satisfying the BTS-NR-01/NR-02 voice-selection gates ahead of Phases 09–10; no narration audio has yet been produced. Verification is against the BTS-PM-002 specifications (§3). Machine evidence: `BTS_Batch10_QA_data.json`. All handbooks remain **DRAFT_FOR_REVIEW**.

# 2. Verified measurements

| Deliverable | PDF pages | MD body words | DOCX words | Tables | Institution name pages |
|---|---|---|---|---|---|
| BTS-HB-01 Vol I — Modern Automotive Technology and Advanced Vehicle Maintenance | 47 | 19,693 | 19,654 | 33 | 47 of 47 |
| BTS-HB-02 Vol II — Computerized Diagnostics and Troubleshooting | 49 | 19,809 | 19,656 | 33 | 49 of 49 |
| BTS-HB-03 Vol III — Electrical, Electronic and Engine Management | 48 | 19,214 | 19,085 | 31 | 48 of 48 |
| BTS-HB-04 Vol IV — Hybrid and Electric Vehicle Technology (Recognition, Boundaries and Referral) | 37 | 15,592 | 15,532 | 24 | 37 of 37 |
| BTS-HB-05 Vol V — Workshop Management, Entrepreneurship and Professional Excellence | 51 | 19,009 | 18,970 | 14 | 51 of 51 |
| BTS-HB-06 Troubleshooting Pocket Guide | 16 | 5,022 | 5,059 | 14 | 16 of 16 |
| BTS-HB-07 OBD-II Reference Guide | 11 | 2,958 | 2,996 | 8 | 11 of 11 |

# 3. Specification compliance (BTS-PM-002, Phase 06 rows)

| ID | Specification | Verification |
|---|---|---|
| HB-01 | 15,000+ words; covers; glossary; references; checklists | 19,693/19,654 words (both counters) ✓; two authored checklists (service visit, records) ✓; consolidated glossary ✓; unified references ✓ |
| HB-02 | 15,000+ words; covers; glossary; references | 19,809/19,656 ✓; glossary/references ✓; authored diagnostic workflow + harvested symptom index as apparatus ✓ |
| HB-03 | 15,000+ words; covers; glossary; references | 19,214/19,085 ✓; quick-reference quantities/laws/signals table ✓; glossary/references ✓ |
| HB-04 | 15,000+ words; covers; glossary; references; HV safety; gate: EV specialist review | 15,592/15,532 ✓; HV safety apparatus (boundary charter, identification atlas, recognition safe-state checklist, zoning/routing, emergency-awareness principles, competence boundary) ✓; gate carried in document control — DRAFT_FOR_REVIEW pending EV specialist + safety review (§4) |
| HB-05 | 15,000+ words; covers; glossary; references | 19,009/18,970 ✓; service-desk standards, business-records and excellence-commitment apparatus ✓ |
| HB-06 | Searchable; one-concept quick-reference format | 16 pp. condensed guide: 15 symptom first-move entries, harvested fault tables (10), A–Z one-line terminology (193 terms), conversions card, boundary cards ✓ (no word/page minimum in specification) |
| HB-07 | Generic code and data guidance; no fabricated manufacturer data | 39 generic codes (36× P0xxx, C0035, U0001, U0100), code anatomy, tooling classes, live-data pattern guide, monitor catalogue, freeze-frame protocol, 3 method scenarios, pitfalls ✓; manufacturer-controlled ranges explicitly excluded (§4) |

Covers are provided by the standard builder title/preamble system used programme-wide; all volumes carry the institution name on every page (verified counts above).

# 4. Accuracy, boundary and safety checks

- **Extraction integrity:** cores are the verified chapter texts (assessment sections — practical exercises onward — excluded by heading-boundary cut, verified in generator diagnostics: Vol I core ≈18,051 words across Chapters 1/2/6/7; Vol II ≈17,731 (4/10/3/5); Vol III ≈17,731 (3/4/5/10); Vol IV ≈13,215 (1/6/8) + authored boundary apparatus; Vol V ≈17,507 (12/13/11/14)). Chapter overlaps between standalone volumes (e.g., Chapters 3–5 and 10 serve both Vol II and Vol III) are by design — each volume is a self-contained reference — and are declared here and in each volume's contents.
- **Vol IV boundary audit (the batch's critical safety check):** content sources are Chapter 1 (classification/architecture context), Chapter 6 (driveline principles, framed in its part introduction as context only) and Chapter 8 (the verified concepts-and-boundaries chapter), plus authored apparatus written under the printed boundary charter. The volume states no voltages, currents, torques, clearances, isolation/test sequences or HV repair procedures; its checklists are recognition-only (identify, zone, secure per site plan, document, refer); emergency content is evacuate/alarm/inform principles. Rendered boundary charter and notice inspected visually (§4 visual checks). EV specialist review remains a publishing gate in the volume's own document control.
- **HB-07 generic-only audit:** the 39 listed codes are generic-range codes with standardised generic descriptions, each tabled under an explicit "confirm vehicle-specific meaning in manufacturer documentation" notice; manufacturer-controlled ranges (P1xxx/P3xxx-style) are mentioned only to exclude them; no parameter limits, thresholds or expected ranges are stated anywhere (pattern-judgement guidance only). No manufacturer data was reproduced or fabricated.
- **Visual checks:** Vol IV p.3 (boundary charter + scope notice + contents) and HB-07 p.8 (generic codes table + glossary) rendered and read clean; generated contents pages of Vol IV/HB-07 also inspected clean. No table overflow observed in spot checks; builder legibility standards unchanged from verified chapters.
- **Voice audition record:** Battle 00 — two educational-narration candidates auditioned on programme introduction text; user selected **voice-00**. Recorded in BTS-PM-005 (CP-010) and §3 task 2 closure. Narration production (NR-02) remains gated to Phases 09–10 work, not begun in this batch.

# 5. Defects corrected in this batch

- **Volume shortfalls at first generation:** Vol IV assembled at ≈11,252 raw words and Vols II/III were within ~400 raw words of the 15,000 gate. Corrected substantively — Vol IV widened with Chapter 6 driveline context (boundary-framed part introduction) plus authored zoning/routing apparatus; Vols I/II/III/V widened by one framed core chapter each — all volumes now clear 15,000 on **both** counters (thinnest: Vol IV at 15,592/15,532).
- **Fault-table harvester too narrow:** first pass found 2 tables programme-wide (header-keyword filter); broadened to fault/symptom/cause/condition/pattern/diagnosis headers → 10 tables (Vol II symptom index; HB-06 Part B).
- **HB-07 thinness:** first build 9 pp. / 1,992 MD words. Expanded with authored generic-only content (code anatomy, tooling classes, live-data pattern catalogue, monitor catalogue, freeze-frame/verification protocols, three method scenarios, pitfalls) to 11 pp. / 2,958 words. No minimum applies to HB-07; expansion stopped at the boundary of legitimate generic content rather than inventing manufacturer data to fill pages.
- **Cosmetic title duplication:** part headings read "Chapter 1: Chapter 1 — …" (subtitle already carries the chapter prefix); fixed with a display-title strip in the generator and all volumes rebuilt.
- **Checkpoint-log patch failure (process):** the first CP-010 patch script asserted on a regex (the §3 phases item is not bold, so the lookahead missed) and exited before writing — BTS-PM-005 was verified unchanged (still CP-009, 12 pp.), then reapplied with exact-text anchors and verified (CP-010, 13 pp.). No corrupt intermediate state was committed.
- **Stray artifacts:** an accidental build of the pre-existing 05-folder README stub produced README.pdf/docx; removed before commit (README.md itself replaced with a proper CP-010 folder README).

# 6. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 remain OPEN. Phase 06 exit is met at DRAFT_FOR_REVIEW standard; FINAL status still requires specialist reviews — for Vol IV explicitly **EV specialist review** (its BTS-PM-002 gate) plus safety review (R2).
- Vol IV clears the 15,000-word gate by the batch's smallest margin (+592 MD / +532 DOCX). Any future Vol IV edit must re-verify both counters before rebuild.
- HB-06 (16 pp.) and HB-07 (11 pp.) carry no specification minimum; their sizes reflect condensed/generic-only design intent (§3). The `/tmp` toolchain venv was wiped between batches and recreated (python-docx/reportlab/pymupdf/pillow/ebooklib/markdown) with no effect on deliverables.
- Dependent-media holds stand (Chapters 8/9/10/11 contents; R1/R2). Handbook apparatus authored in this batch asserts no new technical values beyond the verified chapters and the generic OBD-II standard meanings audited in §4.

# 7. Conclusion

Batch 10 passes verification: all five volumes clear 15,000 words on both counters with glossaries, references and (Vol I) checklists; Vol IV satisfies its HV-safety specification within a strict recognition/referral boundary; HB-06/HB-07 meet their condensed/generic specifications with the generic-only audit clean. The programme voice (voice-00) is selected and recorded. Checkpoint **CP-010** is recorded as VERIFIED in BTS-PM-005 and **Phase 06 (Reference Handbooks) is complete** at DRAFT_FOR_REVIEW standard; BTS-HB-01 to HB-07 are now DRAFT_FOR_REVIEW in BTS-PM-002 (30 items remain NOT_STARTED). Next in order: Phase 07 Lecture Presentations (BTS-PR-01/PR-02).

---

*End of BTS-QA-010. Evidence file: BTS_Batch10_QA_data.json.*
