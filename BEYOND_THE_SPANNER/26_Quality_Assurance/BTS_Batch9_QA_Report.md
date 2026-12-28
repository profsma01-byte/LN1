---
title: Batch 9 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-009
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 9 QA Report
---
# 1. Scope

Batch 9 (Checkpoint CP-009, 28 December 2026) completes Phase 05 (Practical Workbooks) with the separated pair BTS-WB-01 (Participant Edition: tasks, records, self-review — no answers) and BTS-WB-02 (Instructor Edition: answer keys, model points, expected outcomes, assessor and moderation records), generated from the fourteen verified textbook chapters by the new `tools/generate_workbooks.py`. Each edition carries 14 units mirroring BTS-TB-01 to BTS-TB-14. Question-side material (objectives, practical-exercise prompts with expected-outcome spans stripped, short-answer questions) was routed to WB-01; answer-side material (MCQ keys, exercise answers, model points, expected outcomes, common mistakes, terminology) exclusively to WB-02. This report records verification against the BTS-PM-002 specifications (WB-01: "100–150 pages; 14 units; no answers included", formats PDF/fillable PDF/DOCX, gate "Answer-absence verification"; WB-02: "100–150 pages; includes assessment answers and guidance", formats PDF/DOCX, gate "Separation verification"). Machine evidence: `BTS_Batch9_QA_data.json` (same folder). Both workbooks remain **DRAFT_FOR_REVIEW**.

# 2. Verified measurements

| Deliverable | PDF pages | MD body words | DOCX words | Tables | Institution name pages |
|---|---|---|---|---|---|
| BTS-WB-01 Participant Edition | 104 | 22,685 | 22,522 | 202 | 104 of 104 |
| BTS-WB-02 Instructor Edition | 101 | 29,712 | 28,716 | 135 | 101 of 101 |

Both editions sit inside the specified 100–150 page range. Word counts are reported as measured; the manifest specification for workbooks is page- and content-based (no per-chapter word minimum applies).

# 3. Specification compliance

| Specification | WB-01 evidence | WB-02 evidence |
|---|---|---|
| 100–150 pages | 104 pp. | 101 pp. |
| 14 units mirroring chapters | Units 1–14, each headed by its chapter subtitle and TB-ID | Units 1–14, same mapping |
| WB-01: no answers included | Marker-verified absent (Section 4); self-review section states answers are held in BTS-WB-02 and discussed in session | — |
| WB-02: assessment answers and guidance | — | Per unit: MCQ key verbatim (20 items), task expected outcomes, paired short-answer model points (Ch. 1–9) or chapter exercise answers (Ch. 10–14, §4), common errors, terminology reference, assessor focus, observation/discussion/moderation records |
| Formats | MD master + PDF + DOCX (fillable-PDF variant deferred, §5) | MD master + PDF + DOCX |

Per-unit contents (both editions): objectives (extracted), evidence plan/map, safety and scope note (with Unit 8/9/10/11 boundaries), unit briefing, preparation checklist, five practical-exercise tasks (Unit 10: three calculation warm-ups + seven §10.18 documentation tasks), case-study evidence/discussion tables, two record sheets, session log, notes, ten self-review questions (+planning table in WB-01; model answers in WB-02), skills confidence log (WB-01), worked-example verification (WB-02), sign-off and moderation/borderline records.

# 4. Accuracy and separation checks

- **Extraction completeness (generator diagnostics, all 14 chapters):** objectives 10–12 per chapter; practical-exercise prompts 5 (CH10: 10 items in §10.18, split 3 warm-ups + 7 tasks); short-answer questions 10/10 in every chapter; MCQ keys extracted 14/14 (full 20-item pattern); common mistakes 6–8 per chapter; terminology entries validated against the chapter §x.3 tables (14, 15, 16, 15, 14, 14, 14, 14, 14, 7, 14, 14, 14, 14 = 193, reconciling with BTS-TB-00); worked-example titles 3 per chapter (42).
- **Answer separation (the WB-01 gate):** substring counts in the final WB-01 Markdown master — `Expected:` 0, `**MCQ:**` 0, `Exercise answers` 0, `model points):` 0. WB-02 carries 14 "Answer key — multiple-choice" unit sections with keys verbatim (Chapters 5–14: 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D; Chapters 1–4 their original keys).
- **CRITICAL defect caught pre-issue (§6):** a first WB-01 draft leaked Chapter 10's warm-up expected values, which are printed in the chapter as `*(Expected: …)*` spans — a format the first splitter missed. Detected by the separation grep (3 hits) before any PDF was finalised, splitter generalised to both span formats, WB-01 regenerated and re-grepped to zero. WB-02 Unit 10 warm-up expecteds now come from those chapter spans (authoritative), superseding the editor's draft guidance.
- **Independent re-derivations (Unit 10 warm-ups):** believed distance 1,000 × 2.00 m = 2,000 m vs true 1,000 × 2.04 m = 2,040 m (2.0% under-read) ✓ matches chapter span; data volume 25 × 4 × 1,200 = 120,000 values ✓.
- **Answer-source mapping:** task expected outcomes come from (in priority order) the chapter practical-exercise Expected spans, the chapter exercise answers, then labelled editorial rubric guidance where the chapter prints no expected value (CH04 Tasks 4.4–4.5, CH10 Tasks 10.4–10.10, CH14 Tasks 14.3–14.5). Short-answer model points are split and paired question↔model for Chapters 1–9; Chapters 10–14 print exercise answers rather than a separate model-points block in that format, so WB-02 presents the chapter's exercise answers plus task expecteds as the assessor's answer source, cross-referenced per unit (§5 residual).
- **Visual checks:** WB-01 p.55 (Unit 8 evidence plan, BOUNDARY safety note, briefing, checklist) and WB-02 p.68 (Unit 10 evidence map, MCQ key, warm-up expecteds) rendered and read clean; tables legible, no overflow.

# 5. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 (BTS-PM-005 §4) remain OPEN. Phase 05 exit is met at DRAFT_FOR_REVIEW standard only; FINAL status still requires R1 specialist review and the A-register decisions.
- **Fillable PDF:** BTS-PM-002 lists WB-01 formats as "Print PDF, fillable PDF, DOCX". This batch issues print PDF + DOCX + MD master. Interactive form fields are a publication-format enhancement deferred to the production phase; the record sheets are structured tables and the DOCX is directly completable electronically.
- Editorial rubric guidance (§4) is assessor scaffolding written to the chapter methods by the workbook editor; it asserts no new technical values and is subject to R1 review like the rest of the draft.
- Dependent-media holds stand: Unit 8 (HV), Unit 9 restraint, Unit 10 ADAS calibration, Unit 11 numeric limits — workbook content respects every boundary and no dependent media may be produced from those contents until R1/R2 pass.
- QA-008 JSON correction (see §6) is recorded in that file; BTS-TB-00 itself required no change.

# 6. Defects corrected in this batch

- **Answer leak (critical):** Chapter 10 `*(Expected: …)*` spans reached a first WB-01 draft; caught by separation grep, splitter generalised (`*Expected:*` and `*(Expected:`), regenerated, markers verified zero (§4).
- **Warm-up direction:** the editor's first Unit 10 guidance draft reversed believed/true distance; corrected to the chapter's own Expected span (believes 2,000 m; true 2,040 m).
- **Exercise-answer splitting:** run-on exercise answers with very short items (e.g., CH11 "2: ≈88 dB.") initially failed the segment-length guard; threshold corrected and Chapters 11–14 exercise answers extracted (values reproduced verbatim as printed in the chapters).
- **Page specification:** first builds were 62 pp. (WB-01) and 59 pp. (WB-02) against the 100–150 requirement. Enrichment was substantive only — multi-session record tables, session logs, notes, evidence plans/maps, skills confidence log, case-study evidence/discussion records, authored per-unit task briefings, assessor workflow chapter and weak-evidence guidance — reaching 104 pp. and 101 pp. No content-free padding was added; every added table is a record participants or assessors complete.
- **QA-008 JSON:** `per_chapter_terms` corrected to the verified §x.3 table counts (193 entries); the Batch 8 extraction-v1 attribution in that one JSON field was wrong. The TB-00 glossary data (term→chapter locators) was independently re-verified correct against the chapter tables, so no textbook change was required.

# 7. Conclusion

Batch 9 passes verification: BTS-WB-01 meets its specification with answers marker-verified absent (104 pp.), BTS-WB-02 carries the full answer and guidance apparatus under controlled handling (101 pp.), and the pair is generated reproducibly from the verified chapters by `tools/generate_workbooks.py`. Checkpoint **CP-009** is recorded as VERIFIED in BTS-PM-005 and **Phase 05 (Practical Workbooks) is complete** at DRAFT_FOR_REVIEW standard; BTS-WB-01 and BTS-WB-02 are now DRAFT_FOR_REVIEW in BTS-PM-002 (37 items remain NOT_STARTED). Next in the standing order: voice audition scheduling ahead of the audio phases (Phase 07/08), without which no narration work can begin.

---

*End of BTS-QA-009. Evidence file: BTS_Batch9_QA_data.json.*
