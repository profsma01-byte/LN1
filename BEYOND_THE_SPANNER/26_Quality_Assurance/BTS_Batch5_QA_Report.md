---
title: Batch 5 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-005
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 5 QA Report
---
# 1. Scope

Batch 5 (Checkpoint CP-005, 28 December 2026) comprises Textbook Chapter 7 — Braking, Steering and Suspension Systems (BTS-TB-07) and Chapter 8 — Hybrid and Electric Vehicle Technology (BTS-TB-08), each delivered as Markdown master, DOCX and PDF with embedded labelled schematic figures. Chapter 8 is deliberately concepts-and-boundaries only: it contains no high-voltage service procedures and states throughout that traction-circuit work is restricted to trained, authorized personnel (Sections 8.11–8.12). This report records verification against the mandatory chapter structure (master prompt Section 7), including independent re-derivation of every worked example and exercise answer. Machine evidence: `BTS_Batch5_QA_data.json` (same folder), produced by `tools/verify_documents.py`. Both chapters remain **DRAFT_FOR_REVIEW** pending qualified specialist review; neither is FINAL.

# 2. Verified measurements

| Chapter | PDF pages | MD body words | DOCX words | Tables | Embedded figures | Institution name pages |
|---|---|---|---|---|---|---|
| BTS-TB-07 Chapter 7 | 17 | 6,098 | 6,083 | 5 | 2 (brake hydraulics; MacPherson strut/Rack steering) | 17 of 17 |
| BTS-TB-08 Chapter 8 | 18 | 6,055 | 6,012 | 5 | 2 (powertrain topologies; EV energy flow) | 18 of 18 |

Both chapters exceed the 6,000-word minimum on **both** counting methods (source-token count and DOCX whitespace count), excluding front matter. Figure embedding was verified by counting image objects inside the built PDFs (2 per chapter) and by visual inspection of rendered pages and of all four new source figures before drafting.

# 3. Mandatory-structure compliance

| Required element (Section 7) | Chapter 7 | Chapter 8 |
|---|---|---|
| Chapter title, introductory overview | §7.1 | §8.1 (incl. HV programme boundary) |
| Learning objectives | §7.2 (12 objectives) | §8.2 (12 objectives) |
| Key technical terminology | §7.3 table (14 terms with workshop examples) | §8.3 table (14 terms with workshop examples) |
| Foundational concepts | §7.4 (Pascal, friction-to-heat, grip, weight transfer) | §8.4 (kW vs kWh, electric torque, efficiency chain) |
| Detailed technical explanations | §§7.6–7.9 (hardware, ABS/ESC, steering, suspension) | §§8.6–8.8 (batteries/charging, drive units, hybrid architectures) |
| Component identification | §7.10 fault matrix; §7.11 tools table | §8.9 fault matrix; §8.10 tools table |
| Operating principles | §§7.4, 7.7, 7.9 | §§8.4, 8.7–8.8 |
| Tools and equipment | §7.11 | §8.10 (generalist-boundary tooling only) |
| Diagrams and photographs | 2 embedded schematics + production requirements in text | 2 embedded schematics (HV content labelled generic, not service) + production requirements in text |
| Diagnostic methodologies | §7.10 matrices; inspection sequence (§7.6) | §8.9 generalist-safe matrices; boundary-first test design |
| Common faults, causes, tests | §7.10 (hydraulic/friction/geometric/joint families) | §8.9 (12 V gatekeeper, charging, thermal, blended-brake patterns) |
| Manufacturer-specific limitations | §7.13 (no angles/torques/fluids/limits asserted) | §8.12 (no voltages/capacities/procedures asserted; specialist-review flag) |
| Maintenance considerations | §§7.6, 7.13 (fluid discipline, wear evidence) | §§8.6, 8.12 (aging/SoH concepts; no service intervals asserted) |
| Safety precautions | §7.12 + §7.4 context (support, springs, chemicals, SRS boundary) | §8.11 warning call-out (HV lethal boundary; programme qualification explicitly denied) |
| Worked examples | 3 (§7.5: force chain; stopping distance; ride frequency) | 3 (§8.5: range; charging time; regenerative energy) |
| At least two realistic case studies | §§7.14–7.15 (simulated, labelled: air in hydraulics; worn track-rod ends) | §§8.13–8.14 (simulated, labelled: dead 12 V gatekeeper; winter range physics) |
| Practical workshop exercises | 5 (§7.16) | 5 (§8.15) |
| Common professional mistakes | §7.17 | §8.16 |
| Emerging technologies | §7.18 (brake-by-wire, EPB service modes, adaptive systems) | §8.17 (wide-bandgap inverters, structural packs, heat pumps, bidirectional concepts) |
| Chapter summary | §7.19 | §8.18 |
| 20 MCQ / 10 short-answer / 5 practical-analytical | §7.20 (counted: 20/10/5) | §8.19 (counted: 20/10/5) |
| Answer guide | §7.21 | §8.20 |
| References and recommended reading | §7.22 (6 listed sources) | §8.21 (6 listed sources) |

Question and exercise counts were counted in the built sources. Answer keys were re-derived independently (Section 4).

# 4. Technical and mathematical accuracy checks

- **Worked Example 7.1:** pushrod 300 × 4 = 1,200 N; bore area π/4 × 0.022² ≈ 3.80 × 10⁻⁴ m²; pressure ≈ 3.16 MPa; piston area π/4 × 0.054² ≈ 2.29 × 10⁻³ m²; clamp ≈ 7,240 N ✓. **7.2:** 13.9² ÷ (2 × 6.87) ≈ 14 m at 50 km/h; 27.8² ÷ 13.74 ≈ 56 m at 100 km/h (speed-squared law) ✓. **7.3:** (1 ÷ 2π)√(25,000 ÷ 300) ≈ 1.45 Hz; 300 × 9.81 ÷ 25,000 ≈ 118 mm ✓.
- **Chapter 7 exercise answers re-derived:** §7.16 Exercise 1 — 250 × 4.5 = 1,125 N; ÷ (π/4 × 0.020²) ≈ 3.6 MPa; × (π/4 × 0.048²) ≈ 6.5 kN ✓. Exercise 2 — 22.2² ÷ (2 × 6.38) ≈ 39 m at 80 km/h; ≈9.7 m at 40 km/h ✓. Exercise 3 — (1 ÷ 2π)√(20,000 ÷ 320) ≈ 1.26 Hz; deflection ≈157 mm ✓. Short-answer 3/8 agree ✓.
- **Worked Example 8.1:** usable 60 × 0.90 = 54 kWh; 54 ÷ 18 × 100 = 300 km; winter cross-check 54 ÷ 22 × 100 ≈ 245 km ✓. **8.2:** 30 ÷ 11 ≈ 2.7 h; ÷ 0.90 efficiency ≈ 3.0 h ✓. **8.3:** ½ × 1,500 × 13.9² ≈ 144,700 J ≈ 0.040 kWh; × 0.60 ≈ 0.024 kWh; × 100 stops ≈ 2.4 kWh ≈ 13 km at 18 kWh/100 km ✓.
- **Chapter 8 exercise answers re-derived:** §8.15 Exercise 1 — 45 ÷ 16.5 × 100 ≈ 273 km ✓. Exercise 2 — 36 ÷ 7.4 ≈ 4.9 h; ÷ 0.88 ≈ 5.5 h ✓. Exercise 3 — ½ × 1,200 × 8.33² ≈ 0.0116 kWh; × 0.65 ≈ 0.0075 kWh ✓. MCQ spot values (Q11 ≈2.7 h, Q12 ≈300 km, Q16 ≈0.040 kWh) agree ✓.
- **Safety-boundary audit (Chapter 8):** full-text review confirms no high-voltage service procedure, torque, voltage rating, fluid specification or live-measurement instruction is given anywhere; traction-circuit work is consistently restricted to trained, authorized personnel per manufacturer procedure, and programme completion is explicitly stated not to confer high-voltage qualification (§§8.1, 8.9–8.12, 8.16, status note) ✓. Chapter 7 likewise asserts no alignment specification, torque value, fluid grade or wear limit, and flags spring stored-energy and SRS boundaries (§§7.12–7.13) ✓.
- No arithmetic defects were found in this batch's re-derivations; all first-draft exercise expected values reproduced exactly (contrast BTS-QA-004 §4).

# 5. MCQ integrity (post-CP-003 procedure followed)

Both chapters were authored with the correct answer at position A and redistributed with the fixed shuffle utility, then parse-validated before build (BTS-QA-003 §5 standard): every question line parses to exactly the separators A–D in order, zero stray tokens or letter-prefix remnants, trailing periods normalized. Result: 20 of 20 lines valid in each chapter. Final distributions: Chapter 7 — A5 B4 C5 D6; Chapter 8 — A5 B4 C5 D6 (identical deterministic sequence in both chapters: 1-D, 2-C, 3-A, 4-C, 5-A, 6-C, 7-D, 8-B, 9-C, 10-B, 11-B, 12-C, 13-B, 14-D, 15-D, 16-A, 17-A, 18-A, 19-D, 20-D). Keys were regenerated mechanically from preserved correct-answer texts and spot-checked against the worked examples (e.g., Chapter 7 Q6 = 3.2 MPa position D; Chapter 8 Q16 = 0.040 kWh position A).

# 6. Defects corrected in this batch

- **Figure label overflows (all pre-embedding, visually verified).** CH07_brake_system.png: booster/master-cylinder title and ABS sub-label overflowed their boxes; corrected (font size, string length, American spelling). CH08_powertrain_topology.png: bottom-right panel box clipped its panel border; panel height corrected. CH08_ev_energy_flow.png: auxiliary-battery label tightness and a floating dashed connector corrected. All four figures were re-read after fixes.
- **Word-count margins (substantive expansions only).** Chapter 7 first verified build stood at 5,756 DOCX words and Chapter 8 at 4,709; both were expanded with technical material (weight transfer, parking brakes, ABS diagnostics, geometry handling concepts, measurement preconditions; efficiency chain, battery aging, energy management, referral packets, charge-acceptance patterns) and re-verified above 6,000 on both counters (Chapter 8 DOCX margin is narrow at 6,012 and is reported as measured).
- **Figure-generator discipline.** New functions were inserted before the `__main__` guard (Batch 3 lesson applied); all sixteen chapter figures now regenerate in one run.
- No mathematical or safety-content defects survived to build; the Chapter 8 boundary audit (Section 4) passed on first full read.

# 7. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 (BTS-PM-005 §4) remain OPEN. Chapter 8 carries an explicit hold: **specialist review (R1) and safety review (R2) are required before any dependent media production** (presentations, videos, demonstrations) from HV content; the textbook draft is concepts-and-boundaries only until reviewed.
- Both chapters remain **DRAFT_FOR_REVIEW**; nothing in Batch 5 authorises a FINAL or APPROVED_FOR_PUBLICATION label.
- EPUB output is deferred to final textbook assembly (BTS-TB-00); photographic assets remain specified in text and pending production (labelled schematics meanwhile, never presented as photographs; the Chapter 8 schematics are additionally labelled generic teaching diagrams, not service guidance).
- DOCX visual check in Word/LibreOffice (A13) and the Montserrat display-font decision remain open.

# 8. Conclusion

Batch 5 passes verification: Chapters 7 and 8 meet the mandatory chapter structure at 6,000+ words on both counters with embedded figures, independently re-derived worked examples and exercise answers (no arithmetic defects found this batch), two simulated case studies each, and 20/10/5 assessments whose keys were mechanically redistributed and parse-validated. Chapter 8's high-voltage boundary was audited as a safety artefact in its own right. Checkpoint **CP-005** is recorded as VERIFIED in BTS-PM-005; BTS-TB-07 and BTS-TB-08 are now DRAFT_FOR_REVIEW in BTS-PM-002. Next in order: Textbook Chapters 9–10 (BTS-TB-09, BTS-TB-10 per the BTS-PM-002 sequence).

---

*End of BTS-QA-005. Evidence file: BTS_Batch5_QA_data.json.*
