---
title: Batch 3 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-003
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 3 QA Report
---
# 1. Scope

Batch 3 (Checkpoint CP-003, 28 December 2026) comprises Textbook Chapter 3 — Automotive Electrical and Electronic Systems (BTS-TB-03) and Chapter 4 — Computerized Vehicle Diagnostics and OBD-II Technology (BTS-TB-04), each delivered as Markdown master, DOCX and PDF with embedded labelled schematic figures. Because a defect was found and repaired in the multiple-choice question (MCQ) option texts of all four textbook chapters during this batch (Section 5), Chapters 1 and 2 were also restored and rebuilt, and their re-verification is recorded here. Machine evidence: `BTS_Batch3_QA_data.json` (same folder), produced by `tools/verify_documents.py`. Both new chapters remain **DRAFT_FOR_REVIEW** pending qualified specialist review; neither is FINAL.

# 2. Verified measurements

| Chapter | PDF pages | MD body words | DOCX words | Tables | Embedded figures | Institution name pages |
|---|---|---|---|---|---|---|
| BTS-TB-03 Chapter 3 | 17 | 6,017 | 6,058 | 9 | 2 (simple circuit and Ohm's law; wiring symbols) | 17 of 17 |
| BTS-TB-04 Chapter 4 | 19 | 6,096 | 6,038 | 9 | 2 (eight-step diagnostic workflow; simulated scan-tool screen) | 19 of 19 |

Both chapters exceed the 6,000-word minimum on **both** counting methods (source-token count and DOCX whitespace count), excluding front matter. Figure embedding was verified by counting image objects inside the built PDFs (2 per chapter) and by visual inspection of rendered pages, including a direct re-check of the patched circuit figure (formula line clear of the circuit conductors).

Repaired chapters re-verified after rebuild, counts unchanged from CP-002: BTS-TB-01 Chapter 1 — 17 pages, 6,139 MD words / 6,191 DOCX words, 9 tables, 2 figures; BTS-TB-02 Chapter 2 — 18 pages, 6,202 MD words / 6,208 DOCX words, 10 tables, 2 figures.

# 3. Mandatory-structure compliance

| Required element (Section 7) | Chapter 3 | Chapter 4 |
|---|---|---|
| Chapter title, introductory overview | §3.1 | §4.1 |
| Learning objectives | §3.2 (12 objectives) | §4.2 (10 objectives) |
| Key technical terminology | §3.3 table (14 terms with workshop examples) | §4.3 table (14 terms with workshop examples) |
| Foundational concepts | §3.4 (pressure/flow/opposition; limits of the analogy) | §4.4 (sensor–ECU–actuator–monitor architecture) |
| Detailed technical explanations | §§3.6–3.10 (battery/charging/starting; protection and switching; wiring and grounds; measurement; electronic components) | §§4.5–4.8 (systems and tools; live data and fuel trims; codes/freeze frame/readiness; workflow in depth) |
| Component identification | §3.12 tools table; §3.8 wiring/grounds | §4.10 tools and procedures; §4.5 tool classes |
| Operating principles | §§3.4, 3.6–3.7 | §§4.4, 4.6–4.7 |
| Tools and equipment | §3.12 | §4.10 |
| Diagrams and photographs | 2 embedded schematics + production requirements in text | 2 embedded schematics (scanner screen explicitly labelled simulated data) + production requirements in text |
| Diagnostic methodologies | §3.9 voltage-drop method; §3.11 fault matrices | §4.8 eight-step workflow; §4.11 fault-pattern guide |
| Common faults, causes, tests | §3.11 matrices (no-crank, dim lights, drain, charging) | §§4.6–4.7, 4.11 (fuel-trim and misfire pattern reading) |
| Manufacturer-specific limitations | §3.14 (no universal voltage/current values asserted) | §4.10–4.11 (generic vs enhanced vs manufacturer data distinguished) |
| Maintenance considerations | §§3.6, 3.10A harness/connector service; §3.20 | §§4.10, 4.17 |
| Safety precautions | §3.13 + §3.3 battery/short-circuit warning box | §4.10 (scan-tool, road-test and battery-support safety) |
| Worked examples | 3 (§3.5: lamp resistance/power; corrosion voltage drop; cable resistance) | 3 (§4.9: fuel-trim arithmetic; freeze-frame reasoning; misfire rate) |
| At least two realistic case studies | §§3.15–3.16 (simulated, labelled: ground-strap starter case; parasitic-drain case) | §§4.12–4.13 (simulated, labelled: idle-only lean P0171; load-only P0302 misfire) |
| Practical workshop exercises | 5 (§3.17) | 5 (§4.14) |
| Common professional mistakes | §3.18 | §4.15 |
| Emerging technologies | §3.19 | §4.16 |
| Chapter summary | §3.20 | §4.17 |
| 20 MCQ / 10 short-answer / 5 practical-analytical | §3.21 (counted: 20/10/5) | §4.18 (counted: 20/10/5) |
| Answer guide | §3.22 | §4.19 |
| References and recommended reading | §3.23 (6 listed sources) | §4.20 (7 listed sources) |

Question and exercise counts were counted in the built sources. Answer keys were re-derived independently (Section 4) and re-validated after the Section 5 repair.

# 4. Technical and mathematical accuracy checks

- **Worked Example 3.1:** R = V/I = 12/5 = 2.4 Ω; P = V × I = 12 × 5 = 60 W ✓. **3.2:** 12.6 V source − 1.4 V lost across the corroded ground = 11.2 V at the load ✓. **3.3:** cable resistance ≈ 0.0275 Ω (ρL/A basis stated generically); at 40 A the drop ≈ 1.1 V ✓. Case 3.1 return-path drop 0.9 V consistent with a healthy starter condemned by a series ground fault; Case 3.2 total draw ≈ 740 mA resolving to a ≈700 mA glovebox lamp class fault — arithmetic of the sleep-versus-draw comparison verified ✓.
- **Worked Example 4.1:** short-term trim +13% plus long-term trim +10% = +23% total correction; base pulse width 4.0 ms → 4.0 × 1.23 ≈ 4.9 ms ✓. **4.2:** freeze-frame operating conditions used to discriminate idle-only from load-dependent faults (qualitative, consistent with §4.7) ✓. **4.3:** misfire rate 60 events / 2,400 revolutions = 2.5% ✓. Case 4.1 (P0171 at idle only, trims normalizing with speed) fits an unmetered-air leak pattern; Case 4.2 (P0302 under load only) fits a load-dependent ignition-insulation breakdown pattern; both are presented as simulated training cases, not vehicle-specific repair instructions ✓.
- Generic-code statements (P0xxx generic powertrain; P0171 lean Bank 1; P0300 random/multiple misfire; P0420 catalyst efficiency theme) are framed generically with explicit warnings that exact meanings and thresholds are manufacturer-specific; no torque, fluid or threshold specification is asserted anywhere in either chapter ✓.

# 5. MCQ integrity incident found and repaired in this batch

**Defect.** The deterministic option-shuffle utility (`tools/shuffle_mcq_options.py`, introduced in Batch 3 to balance answer-key positions) sliced each option using an end-bound offset by four characters, which appended the following separator's letter fragment to the end of option texts (for example, “…data  C.” inside an option). A post-build grep spot-check caught the corruption before sign-off, in the built Chapter 3 and Chapter 4 sources; Chapters 1 and 2 had been shuffled by the same run and showed the same defect.

**Repair.** (1) The utility's slicing was corrected (option segments now end at the next separator, not four characters past it) and unit-checked on synthetic lines. (2) Chapters 1 and 2 were restored byte-for-byte from commit `3a81eaf` (PR #6) and re-shuffled with the fixed utility, so their question texts are exactly the CP-002 verified texts with rebalanced option order. (3) Chapters 3 and 4 were cleaned in place by a validated reconstruction script that removes stray separator tokens and then asserts every question line parses to exactly the separators A–D in order. (4) All four chapters were rebuilt and re-verified; word counts are unchanged (Section 2) because no substantive text was added or removed by the repair, apart from the Chapter 4 expansion in Section 6.

**Validation evidence.** All 80 MCQ lines (20 per chapter) parse to exactly four options A–D with zero stray separator tokens (automated check over the question sections). Answer keys were regenerated by the utility from the preserved correct-answer texts, so key–question correspondence is mechanical, not hand-edited. Final key distributions: Chapter 1 — A2 B7 C8 D3; Chapter 2 — A3 B5 C5 D7; Chapter 3 — A5 B6 C7 D2; Chapter 4 — A3 B4 C6 D7. Chapter 3 sample verified by eye after rebuild (“The unit of electric current is: A. volt B. ampere C. watt D. ohm.”).

**Lesson recorded.** Any future use of the shuffle utility must be followed by the parse validation above before build; the tool now carries the corrected bounds and this report is the reference standard.

# 6. Other defects corrected in this batch

- Chapter 4 fell below 6,000 words on the DOCX whitespace counter after the repair rebuild (5,990) while passing the source count. Two substantive closing sentences on diagnostic record-keeping were added to §4.17 and the chapter re-verified at 6,096 MD / 6,038 DOCX words — no padding, no other chapter affected.
- The Chapter 3 circuit figure originally drew the Ohm's-law triangle/formula over the bottom conductor; the formula line was moved below the wire, the figure regenerated, and the patched PNG visually re-checked before sign-off.
- Figure-generator `__main__` guard placement (appended functions after the guard were silently skipped on first run) corrected; all eight chapter figures now regenerate in one run.
- American spelling standardized in Chapter 4 (“organized”, “internalize”, “standardized”) to match its “Computerized” title convention.

# 7. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 (BTS-PM-005 §4) remain OPEN: no dates, fees, contacts, signatures or approvals have been asserted in Chapters 3–4, and both chapters await qualified specialist review (R1), with safety review (R2) required before dependent media production.
- Both chapters remain **DRAFT_FOR_REVIEW**; nothing in Batch 3 authorises a FINAL or APPROVED_FOR_PUBLICATION label.
- EPUB output is deferred to final textbook assembly (BTS-TB-00), per the Phase 04 plan; photographic assets remain specified in text and pending production (labelled schematics and the explicitly simulated scanner screen are used meanwhile, never presented as photographs).
- DOCX visual check in Word/LibreOffice (A13) and the Montserrat display-font decision remain open.

# 8. Conclusion

Batch 3 passes verification: Chapters 3 and 4 meet the mandatory chapter structure at 6,000+ words on both counters with embedded figures, re-derived worked examples, two simulated case studies each, and 20/10/5 assessments whose answer keys survived a detected, repaired and re-validated MCQ defect. Checkpoint **CP-003** is recorded as VERIFIED in BTS-PM-005; BTS-TB-03 and BTS-TB-04 are now DRAFT_FOR_REVIEW in BTS-PM-002. Next in order: Textbook Chapters 5–6 (BTS-TB-05, BTS-TB-06), then Chapters 7–14 in the sequence recorded in BTS-PM-005 §3.

---

*End of BTS-QA-003. Evidence file: BTS_Batch3_QA_data.json.*
