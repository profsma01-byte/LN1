---
title: Batch 6 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-006
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 6 QA Report
---
# 1. Scope

Batch 6 (Checkpoint CP-006, 28 December 2026) comprises Textbook Chapter 9 — Sensors, Actuators and ECU Systems (BTS-TB-09) and Chapter 10 — AI and Digital Tools in Automotive Repairs (BTS-TB-10), each delivered as Markdown master, DOCX and PDF with embedded labelled schematic figures. Chapter 10 is deliberately boundaries-first on ADAS calibration: it teaches recognition, sensor protection and referral to manufacturer procedures, and asserts no calibration dimensions, distances, tolerances or proving procedures anywhere (Section 10.5). Chapter 9 likewise carries a restraint-sensor safety warning (Section 9.12) and asserts no airbag/SRS service procedure. This batch also corrects an inherited Chapter 5 erratum (Worked Example 5.3; Section 6) with BTS-TB-05 rebuilt and re-verified. This report records verification against the mandatory chapter structure (master prompt Section 7), including independent re-derivation of every worked example and exercise answer. Machine evidence: `BTS_Batch6_QA_data.json` (same folder), produced by `tools/verify_documents.py`. Both new chapters remain **DRAFT_FOR_REVIEW** pending qualified specialist review; neither is FINAL.

# 2. Verified measurements

| Chapter | PDF pages | MD body words | DOCX words | Tables | Embedded figures | Institution name pages |
|---|---|---|---|---|---|---|
| BTS-TB-09 Chapter 9 | 18 | 6,063 | 6,045 | 5 | 2 (sensor–ECU closed loop; CAN network) | 18 of 18 |
| BTS-TB-10 Chapter 10 | 20 | 6,592 | 6,515 | 2 | 2 (ADAS sensor coverage; digital workflow) | 20 of 20 |
| BTS-TB-05 Chapter 5 (corrected, re-verified) | 17 | 6,276 | 6,248 | 8 | 2 (fuel system; injector pulse) | 17 of 17 |

Both new chapters exceed the 6,000-word minimum on **both** counting methods (source-token count and DOCX whitespace count), excluding front matter. Figure embedding was verified by counting image objects inside the built PDFs (2 per chapter) and by visual inspection of rendered pages and of all four new source figures before drafting.

# 3. Mandatory-structure compliance

| Required element (Section 7) | Chapter 9 | Chapter 10 |
|---|---|---|
| Chapter title, introductory overview | §9.1 | §10.1 |
| Learning objectives | §9.2 (12 objectives) | §10.2 (12 objectives) |
| Key technical terminology | §9.3 table (14 terms with workshop examples) | §10.23 Glossary (7 terms) |
| Foundational concepts | §9.4 (measurement chain) | §§10.3–10.4 (assistance boundaries; sensor suite and fusion) |
| Detailed technical explanations | §§9.6–9.9 (sensor families, ECU architecture, actuators, networks) | §§10.5–10.10 (calibration boundaries, diagnostic software, logging, AI, telematics, OTA updates) |
| Component identification | §9.10 fault matrix; §9.11 tools table | §10.11 fault matrix; §10.12 toolkit table |
| Operating principles | §§9.4, 9.7 (conditioning, computation, drivers, feedback) | §10.4 (fusion plausibility); §10.7 (capture mechanisms) |
| Tools and equipment | §9.11 | §10.12 (evidence rule per tool) |
| Diagrams and photographs | 2 embedded schematics + production requirements in text | 2 embedded schematics (ADAS coverage labelled generic) + production requirements in text |
| Diagnostic methodologies | §§9.4, 9.10 (chain tracing, loaded tests, network evidence) | §§10.6–10.8, 10.11 (software, logging, AI limits, matrices) |
| Common faults, causes, tests | §9.10 (thermal/dependency/network families) | §10.11 Table 10.1 (digital-era misdiagnosis patterns) |
| Manufacturer-specific limitations | §9.13 (no values or procedures asserted) | §10.5 (no calibration dimensions/procedures asserted; referral boundary) |
| Maintenance considerations | §9.13; sensor handling discipline (§9.6) | §10.10 (version records, post-update verification); §10.15 documentation |
| Safety precautions | §9.12 warning (incl. restraint-sensor boundary) | §10.5 (calibration referral); §10.13 (connected-session security) |
| Worked examples | 3 (§9.5: divider; PWM average; Hall frequency) | 3 (§10.15: tyre/distance; logging volume; fusion plausibility) |
| At least two realistic case studies | §§9.14–9.15 (simulated, labelled: heat-only crank-signal stall; chafed CAN pair) | §10.17 (simulated, composite: windscreen/camera calibration referral; confident-but-wrong AI answer) |
| Practical workshop exercises | 5 (§9.16) | 5 practical tasks (§10.22); 10 exercises (§10.18) |
| Common professional mistakes | §9.17 | §10.19 |
| Emerging technologies | §9.18 (zonal architectures, smart sensors, automotive Ethernet concepts) | §10.20 (deeper fusion, V2X concepts, predictive analytics — constants unchanged) |
| Chapter summary | §9.19 | §10.21 |
| 20 MCQ / 10 short-answer / 5 practical-analytical | §9.20 (counted: 20/10/5) | §10.22 (counted: 20/10/5) |
| Answer guide | §9.21 | §10.24 |
| References and recommended reading | §9.22 (6 listed sources) | §10.25 (6 listed sources) |

Question and exercise counts were counted in the built sources. Answer keys were re-derived independently (Section 4).

# 4. Technical and mathematical accuracy checks

- **Worked Example 9.1:** cold 5 × 3,000 ÷ (2,700 + 3,000) = 15000 ÷ 5,700 ≈ 2.63 V; hot 5 × 300 ÷ (2,700 + 300) = 1,500 ÷ 3,000 = 0.50 V ✓. Glossary ADC step: 5 ÷ 1,023 ≈ 4.89 mV ≈ 4.9 mV ✓. **9.2:** 12 × 0.40 = 4.8 V (idealized, flagged as such) ✓. **9.3:** 60,000 ÷ 3,600 ÷ 2.0 ≈ 8.33 rev/s; × 48 = 400.0 Hz ✓.
- **Chapter 9 exercise answers re-derived:** §9.16 Exercise 1 — 5 × 1,200 ÷ (2,700 + 1,200) = 6,000 ÷ 3,900 ≈ 1.54 V ✓. Exercise 2 — 12 × 0.65 = 7.8 V ✓. Exercise 3 — 400 Hz (as Worked Example 9.3) ✓.
- **Worked Example 10.1:** believed 1,000 × 2.00 = 2,000 m; true 1,000 × 1.96 = 1,960 m; error 40 ÷ 2,000 = 2.0% over-read; indicated 100 km/h ⇒ true ≈ 98 km/h ✓. **10.2:** 2 × 1,800 = 3,600 samples per parameter; × 40 = 144,000 values ✓. **10.3:** qualitative plausibility check (62 vs 60 km/h evidences agree within a few percent; dissenting-source procedure) ✓.
- **Chapter 10 exercise answers re-derived:** §10.18 Exercise 1 — true 2,040 m vs believed 2,000 m = 2.0% under-read ✓. Exercise 2 — 25 × 4 × 1,200 = 120,000 values ✓. Exercises 4–10 are procedural and agree with §§10.13–10.16 (as renumbered) ✓.
- **Boundary audit (Chapter 9):** full-text review confirms the restraint-sensor warning (§9.12) restricts SRS-adjacent work to trained, authorized personnel per manufacturer procedure; no SRS service procedure, squib data or deployment instruction appears. CAN termination is presented only as a generic teaching value (120 Ω, labelled generic in Figure 9.2) ✓.
- **Boundary audit (Chapter 10):** full-text review confirms no ADAS calibration target, distance, height, tolerance or proving procedure is asserted; calibration is taught exclusively as recognition, protection, documentation and referral (§10.5), and the AI section (§10.8) prohibits AI-sourced specifications/procedures outright. Cybersecurity and privacy duties (§§10.13–10.14) are stated generically without inventing model-specific requirements ✓.
- **Chapter 5 erratum re-derivation:** corrected Worked Example 5.3 halves intake for the four-stroke cycle (0.85 L per revolution at the example displacement; 42.5 L/s = 2.55 m³/min at 3,000 rpm), giving ≈184 kg/h air and ≈12.5 kg/h fuel at the example conditions — consistent with Exercise 3's corrected expected values (≈2.6 m³/min, ≈184 kg/h, ≈12.5 kg/h) and the corrected answer guide ✓.
- No arithmetic defects were found in this batch's *new* chapters; the one defect found was inherited (Chapter 5, Section 6).

# 5. MCQ integrity (post-CP-003 procedure followed)

Both chapters were authored with the correct answer at position A and redistributed with the fixed shuffle utility, then parse-validated before build (BTS-QA-003 §5 standard): every question line parses to exactly the separators A–D in order, zero stray tokens or letter-prefix remnants, trailing periods normalized. Result: 20 of 20 lines valid in each chapter. Final distributions: Chapter 9 — A5 B4 C5 D6; Chapter 10 — A5 B4 C5 D6 (identical deterministic sequence in both chapters: 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D). Keys were regenerated mechanically from preserved correct-answer texts. One process slip was caught by this validation stage and corrected before build: Chapter 10's first shuffle attempt was skipped by the utility (answer-key line not in the required `**MCQ:**` format); the key line was corrected, the chapter re-shuffled, and validation then passed 20 of 20 (Section 6).

# 6. Defects corrected in this batch

- **Chapter 5 arithmetic erratum (BTS-TB-05, inherited from CP-004 shipping text).** Worked Example 5.3 computed intake throughput from displacement × engine speed without the four-stroke halving (intake strokes occur once per two revolutions), overstating volumetric flow roughly twofold at the example speed. Corrected with the halving applied (2.55 m³/min; ≈184 kg/h air; ≈12.5 kg/h fuel at the example conditions; capacity judged at peak breathing); Exercise 3 expected values and the answer-guide line corrected to match; BTS-TB-05 rebuilt and re-verified (17 pages; 6,276 MD / 6,248 DOCX words). Chapter 5 remains DRAFT_FOR_REVIEW and is superseded by the corrected build wherever the CP-004 PDF/DOCX circulates. This is precisely the class of defect the standing independent-re-derivation standard exists to catch; the Batch 4 pre-build re-derivation caught Exercise 3's first error but the Worked Example's intake basis escaped that pass.
- **Chapter 10 template gaps (caught in pre-build structural review, corrected before commit).** As first drafted, Chapter 10 lacked the template's numbered Learning Objectives section, its Answer Guide was unnumbered, and it had no References section. Corrected: Learning Objectives inserted as §10.2 (12 objectives) with §§10.3–10.23 renumbered in headings and cross-references; Answer Guide numbered §10.24; References and recommended reading added as §10.25 (6 listed sources). The renumbering cross-reference audit then caught two sentence-final stale references (§10.7→§10.8 for the AI protocol; §10.6→§10.7 for logging rules) and one malformed range (§§10.13–10.13→§§10.13–10.14) — all corrected, and the full §10.x reference sweep re-run clean (§10.3, §10.7, §10.8, §§10.13–10.14, §10.14, §10.16, §10.17 all verified against heading topics).
- **Chapter 10 front matter:** the first build used a minimal front-matter block unlike the CH01–CH09 template (visible in the running header and cover); aligned to the standard template and rebuilt.
- **MCQ typographical defect:** Chapter 10 MCQ 11 option D separator typo ("D._update") corrected before shuffling; post-shuffle parse validation passed 20 of 20.
- **Figure label defects (all pre-embedding, visually verified).** CH09_can_network.png: instrument-cluster label overflowed its box, the termination sub-label clipped, and "analogue" spelling corrected. CH10_adas_sensors.png: front coverage cones obscured the title area and the blind-spot leader line floated off target; cone origins lowered and label/leader repositioned. CH09_sensor_ecu_loop.png and CH10_digital_workflow.png were clean on first read. All four figures were re-read after fixes.
- **Word-count margins (substantive expansions only).** Chapter 9's first verified build stood at 5,629 DOCX words; expanded with signal-taxonomy, sensor-power, software-stage, sleep-state and current-waveform material to 6,045. Chapter 10 cleared 6,000 at its first verified build (6,115 DOCX) and rose to 6,515 with template completion. No padding used.
- **Expansion-script discipline:** one Chapter 10 expansion run aborted on an anchor assertion before any write (file unchanged); anchors were grep-verified exactly and the run repeated successfully — the Batch 5 lesson applied routinely.

# 7. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 (BTS-PM-005 §4) remain OPEN. Dependent-media holds requiring specialist/safety review (R1/R2) now stand on: Chapter 8 high-voltage content (recorded at CP-005), Chapter 10 ADAS calibration content (this chapter teaches referral only; any calibration-procedure media needs reviewed manufacturer procedures and competent facilities), and Chapter 9 restraint-sensor-adjacent content (§9.12 boundary). The textbook drafts are concepts-and-boundaries only on all three fronts until reviewed.
- Both new chapters (and corrected Chapter 5) remain **DRAFT_FOR_REVIEW**; nothing in Batch 6 authorises a FINAL or APPROVED_FOR_PUBLICATION label.
- EPUB output is deferred to final textbook assembly (BTS-TB-00); photographic assets remain specified in text and pending production (labelled schematics meanwhile, never presented as photographs; ADAS and CAN schematics are additionally labelled generic, not vehicle-specific guidance).
- DOCX visual check in Word/LibreOffice (A13) and the Montserrat display-font decision remain open.

# 8. Conclusion

Batch 6 passes verification: Chapters 9 and 10 meet the mandatory chapter structure at 6,000+ words on both counters with embedded figures, independently re-derived worked examples and exercise answers (no arithmetic defects in the new chapters), two simulated case studies each, and 20/10/5 assessments whose keys were mechanically redistributed and parse-validated. Chapter 10's template completion and Chapter 5's four-stroke erratum correction are recorded in Section 6; the corrected BTS-TB-05 supersedes its CP-004 build. Checkpoint **CP-006** is recorded as VERIFIED in BTS-PM-005; BTS-TB-09 and BTS-TB-10 are now DRAFT_FOR_REVIEW in BTS-PM-002. Next in order: Textbook Chapters 11–14 (BTS-TB-11 to BTS-TB-14 per the BTS-PM-002 sequence), with Chapter 11 (workshop safety) carrying a specialist-review requirement before any dependent media production.

---

*End of BTS-QA-006. Evidence file: BTS_Batch6_QA_data.json.*
