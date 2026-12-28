---
title: Batch 4 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-004
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 4 QA Report
---
# 1. Scope

Batch 4 (Checkpoint CP-004, 28 December 2026) comprises Textbook Chapter 5 — Fuel Injection Systems and Engine Performance (BTS-TB-05) and Chapter 6 — Modern Transmission Systems and Maintenance (BTS-TB-06), each delivered as Markdown master, DOCX and PDF with embedded labelled schematic figures. This report records verification against the mandatory chapter structure (master prompt Section 7), including independent re-derivation of every worked example and exercise answer. Machine evidence: `BTS_Batch4_QA_data.json` (same folder), produced by `tools/verify_documents.py`. Both chapters remain **DRAFT_FOR_REVIEW** pending qualified specialist review; neither is FINAL.

# 2. Verified measurements

| Chapter | PDF pages | MD body words | DOCX words | Tables | Embedded figures | Institution name pages |
|---|---|---|---|---|---|---|
| BTS-TB-05 Chapter 5 | 17 | 6,212 | 6,185 | 8 | 2 (port-injection layout; injector pulse width) | 17 of 17 |
| BTS-TB-06 Chapter 6 | 17 | 6,359 | 6,360 | 6 | 2 (manual gearbox principle; gear-ratio chart) | 17 of 17 |

Both chapters exceed the 6,000-word minimum on **both** counting methods (source-token count and DOCX whitespace count), excluding front matter. Figure embedding was verified by counting image objects inside the built PDFs (2 per chapter) and by visual inspection of rendered pages and of all four new source figures before drafting.

# 3. Mandatory-structure compliance

| Required element (Section 7) | Chapter 5 | Chapter 6 |
|---|---|---|
| Chapter title, introductory overview | §5.1 | §6.1 |
| Learning objectives | §5.2 (12 objectives) | §6.2 (12 objectives) |
| Key technical terminology | §5.3 table (14 terms with workshop examples) | §6.3 table (14 terms with workshop examples) |
| Foundational concepts | §5.4 (stoichiometry, lambda, mixture effects table) | §6.4 (speed–torque trade, road load, Figure 6.2) |
| Detailed technical explanations | §§5.6–5.10 (delivery, air metering, injectors, trims, performance) | §§6.6–6.9 (MT/clutch, AT, CVT/DCT, final drive/differential) |
| Component identification | §5.11 fault matrix; §5.12 tools table | §6.11 fault matrix; §6.12 tools table; §6.8 family comparison table |
| Operating principles | §§5.4, 5.7–5.8 | §§6.4, 6.6–6.8 |
| Tools and equipment | §5.12 | §6.12 |
| Diagrams and photographs | 2 embedded schematics + production requirements in text | 2 embedded schematics + production requirements in text |
| Diagnostic methodologies | §5.11 matrices; pressure-versus-volume discipline (§5.6) | §6.11 matrices; speed-source discrimination (§6.4) |
| Common faults, causes, tests | §5.11 (lean/rich/single-cylinder/bleed-down patterns) | §6.11 (crunch, slip, flare, whine, shudder patterns) |
| Manufacturer-specific limitations | §5.14 (no universal pressures/flows/blend limits asserted) | §6.14 (no generic ratios, fluids or levels asserted) |
| Maintenance considerations | §§5.6, 5.14 (filters, contamination evidence) | §6.10 (fluid specification, level procedure, debris evidence) |
| Safety precautions | §5.13 + §5.6 call-out (depressurize, fire, GDI boundary) | §6.13 (lifting, weight, hot fluid, diaphragm-spring energy) |
| Worked examples | 3 (§5.5: duty cycle; fuel demand; airflow cross-check) | 3 (§6.5: overall ratio/wheel torque/road speed; upshift drop; clutch capacity) |
| At least two realistic case studies | §§5.15–5.16 (simulated, labelled: load lean surge; leaking injector) | §§6.15–6.16 (simulated, labelled: single-shift crunch; hot flare/low fluid) |
| Practical workshop exercises | 5 (§5.17) | 5 (§6.17) |
| Common professional mistakes | §5.18 | §6.18 |
| Emerging technologies | §5.19 (GDI, dual injection, blends, electrification interfaces) | §6.19 (multi-speed AT, DCT/CVT trends, hybrid DHT, EV single-speed) |
| Chapter summary | §5.20 | §6.20 |
| 20 MCQ / 10 short-answer / 5 practical-analytical | §5.21 (counted: 20/10/5) | §6.21 (counted: 20/10/5) |
| Answer guide | §5.22 | §6.22 |
| References and recommended reading | §5.23 (6 listed sources) | §6.23 (6 listed sources) |

Question and exercise counts were counted in the built sources. Answer keys were re-derived independently (Section 4).

# 4. Technical and mathematical accuracy checks

- **Worked Example 5.1:** 60 s ÷ 3,000 rpm = 20 ms/rev; four-stroke cycle = 40 ms; 6 ÷ 40 = 15%; 32 ÷ 40 = 80% ✓. **5.2:** 100 kW × 270 g/kWh = 27 kg/h; ÷ 0.74 kg/L ≈ 36.5 L/h ≈ 608 cm³/min; ÷ 4 = 152; ÷ 0.80 = 190 cm³/min ✓. **5.3:** 2.0 L × 0.85 × 50 rev/s = 85 L/s = 5.1 m³/min; × 1.2 kg/m³ × 60 = 367 kg/h; ÷ 14.7 ≈ 25 kg/h ✓ (cross-checks 5.2 within stated assumptions).
- **Chapter 5 exercise answers re-derived:** §5.17 Exercise 3 / §5.22 practical answer — 1.6 L × 0.80 × 4,000 rev/min = 5,120 L/min ≈ **5.1 m³/min**; ≈ **369 kg/h** air; ÷ 14.7 ≈ **25 kg/h** fuel. A first-draft expected value (4.3 m³/min / 309 kg/h / 21 kg/h) failed this re-derivation and was corrected in both places before build (Section 6). Exercise 5: 74 × 280 = 20.7 kg/h ≈ 466 cm³/min; ÷4 ≈ 117; ÷0.85 ≈ 137 cm³/min ✓. Short-answer 2: cycle at 4,500 rpm = 26.7 ms; 18 ÷ 26.7 ≈ 67% ✓.
- **Worked Example 6.1:** 3.60 × 3.90 = 14.04; 200 × 14.04 = 2,808 N·m ideal; × 0.85 ≈ 2,387 N·m; 3,000 ÷ 14.04 ≈ 214 rpm × 2.0 m ≈ 428 m/min ≈ 25.7 km/h ✓. **6.2:** 6,000 × 2.10 ÷ 3.60 = 3,500 rpm ✓. **6.3:** 0.35 × 3,500 × 0.105 × 2 ≈ 257 N·m; ÷ 200 ≈ 1.3 safety factor ✓.
- **Chapter 6 exercise answers re-derived:** short-answer 2: 2.10 × 3.90 = 8.19; × 180 ≈ 1,474 N·m ✓. Practical 2: 2,500 ÷ 3.90 ≈ 641 rpm; × 2.0 m ≈ 77 km/h ✓. Practical 5: 0.30 × 4,000 × 0.11 × 2 = 264 N·m; factor ≈ 1.32 ✓. Figure 6.2 bar values (3.60/2.10/1.40/1.00/0.80/3.20 × final drive 3.90) consistent with §6.4–6.5 text ✓.
- No service specification is asserted in either chapter: pressures, flows, pulse times, ratios, fluid levels and temperatures are labelled teaching examples or simulated data, with manufacturer service information named as controlling throughout (cf. §§5.14, 6.14) ✓.

# 5. MCQ integrity (post-CP-003 procedure followed)

Both chapters were authored with the correct answer at position A and redistributed with the **fixed** shuffle utility, then subjected to the mandatory post-shuffle parse validation from BTS-QA-003 §5 before build: every question line must parse to exactly the separators A–D in order, with no stray separator tokens and no letter-prefix remnants inside option texts. Result: 20 of 20 lines valid in each chapter, zero problems; trailing sentence periods normalized (options A–C period-free, option D period-terminated). Answer keys were regenerated mechanically from preserved correct-answer texts. Final distributions: Chapter 5 — A5 B4 C5 D6 (key: 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D); Chapter 6 — A5 B4 C5 D6 (same key sequence, deterministic seed). Spot-read after rebuild, Chapter 5 Q1: “The stoichiometric air–fuel ratio for petrol by mass is approximately: A. 10.0 : 1 B. 20.0 : 1 C. 12.5 : 1 D. 14.7 : 1.” ✓.

# 6. Defects corrected in this batch

- **Chapter 5, Exercise 3 expected answers (arithmetic).** First-draft expected airflow/fuel-demand values failed independent re-derivation (Section 4); corrected to ≈5.1 m³/min, ≈369 kg/h air, ≈25 kg/h fuel in §5.17 and §5.22 before build.
- **Chapter 5 figure text overflow.** CH05_fuel_system.png initially overflowed its ECU and manifold text boxes and routed a dashed control line through text; layout, strings and routing corrected and the figure visually re-checked (twice) before embedding.
- **Chapter 6 typographical defect.** A stray “21” inside “manufacturer's21 adaptation” in §6.7 was caught on review and corrected before build.
- **Word-count margins.** Both chapters were expanded with substantive material only (Chapter 5: pump-module/contamination, injector deposits, power-curve reading; Chapter 6: road-load physics, synchromesh tribology, automatic control hierarchy, AWD/differential behaviour, fluid-debris evidence, repair-scope boundary) to clear 6,000 words on the stricter DOCX whitespace counter with margin, rather than by padding.

# 7. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 (BTS-PM-005 §4) remain OPEN: no dates, fees, contacts, signatures or approvals have been asserted in Chapters 5–6, and both chapters await qualified specialist review (R1), with safety review (R2) required before dependent media production.
- Both chapters remain **DRAFT_FOR_REVIEW**; nothing in Batch 4 authorises a FINAL or APPROVED_FOR_PUBLICATION label.
- EPUB output is deferred to final textbook assembly (BTS-TB-00); photographic assets remain specified in text and pending production (labelled schematics meanwhile, never presented as photographs).
- DOCX visual check in Word/LibreOffice (A13) and the Montserrat display-font decision remain open.

# 8. Conclusion

Batch 4 passes verification: Chapters 5 and 6 meet the mandatory chapter structure at 6,000+ words on both counters with embedded figures, independently re-derived worked examples and exercise answers (one arithmetic defect found and corrected pre-build), two simulated case studies each, and 20/10/5 assessments whose keys were mechanically redistributed and parse-validated. Checkpoint **CP-004** is recorded as VERIFIED in BTS-PM-005; BTS-TB-05 and BTS-TB-06 are now DRAFT_FOR_REVIEW in BTS-PM-002. Next in order: Textbook Chapters 7–8 (BTS-TB-07 braking/steering/suspension; BTS-TB-08 hybrid/EV technology under its HV safety boundaries, specialist review required before dependent media).

---

*End of BTS-QA-004. Evidence file: BTS_Batch4_QA_data.json.*
