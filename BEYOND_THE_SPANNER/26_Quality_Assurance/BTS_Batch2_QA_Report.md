---
title: Batch 2 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-002
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 2 QA Report
---
# 1. Scope

Batch 2 (Checkpoint CP-002, 28 December 2026) comprises Textbook Chapter 1 — Foundations of Modern Automotive Technology (BTS-TB-01) and Chapter 2 — Advanced Engine Systems and Troubleshooting (BTS-TB-02), each delivered as Markdown master, DOCX and PDF with embedded labelled schematic figures. This report records verification against the mandatory chapter structure (master prompt Section 7). Machine evidence: `BTS_Batch2_QA_data.json` (same folder), produced by `tools/verify_documents.py`. Both chapters remain **DRAFT_FOR_REVIEW** pending qualified specialist review; neither is FINAL.

# 2. Verified measurements

| Chapter | PDF pages | MD body words | DOCX words | Tables | Embedded figures | Institution name pages |
|---|---|---|---|---|---|---|
| BTS-TB-01 Chapter 1 | 17 | 6,139 | 6,191 | 9 | 2 (vehicle layouts; VIN structure) | 17 of 17 |
| BTS-TB-02 Chapter 2 | 18 | 6,202 | 6,208 | 10 | 2 (four-stroke cycle; lubrication circuit) | 18 of 18 |

Both chapters exceed the 6,000-word minimum on **both** counting methods (source-token count and DOCX whitespace count), excluding front matter. Figure embedding was verified by counting image objects inside the built PDFs (2 per chapter) and by visual inspection of rendered pages.

# 3. Mandatory-structure compliance

| Required element (Section 7) | Chapter 1 | Chapter 2 |
|---|---|---|
| Chapter title, introductory overview | §1.1 | §2.1 |
| Learning objectives | §1.2 (10 objectives) | §2.2 (10 objectives) |
| Key technical terminology | §1.3 table (14 terms with examples) | §2.3 table (16 terms) |
| Foundational concepts | §§1.4–1.6 | §2.4 |
| Detailed technical explanations | §§1.5–1.10 | §§2.5–2.7 |
| Component identification | §1.9 tools table; §1.5 systems | §2.5 components table |
| Operating principles | §§1.6, 1.11 | §§2.4, 2.6, 2.7 |
| Tools and equipment | §1.9 | §2.10 table |
| Diagrams and photographs | 2 embedded schematics + §1.13 photographic production requirements (honestly specified as pending photographic assets) | 2 embedded schematics + production requirements in text |
| Diagnostic methodologies | §1.11 + fault table §1.12 | §2.8 systematic sequence with three matrices |
| Common faults, causes, tests | §1.12 | §2.8 (overheating, oil consumption, noise, performance) |
| Manufacturer-specific limitations | §§1.4, 1.10; conversion cautions | §§2.6–2.8, 2.10 (no universal values asserted) |
| Maintenance considerations | §1.15 maintenance literacy | §§2.7, 2.15 |
| Safety precautions | §1.14 + lifting/tool rules | §2.3 warning box + §2.10 boundaries |
| Worked examples | 3 (torque, power, conversion danger) | 3 (displacement, compression ratio, power) |
| At least two realistic case studies | §§1.16–1.17 (simulated, labelled) | §§2.11–2.12 (simulated, labelled) |
| Practical workshop exercises | 5 (§1.18) | 5 (§2.13) |
| Common professional mistakes | §1.19 | §2.14 |
| Emerging technologies | §1.15 | §2.15 |
| Chapter summary | §1.20 | §2.16 |
| 20 MCQ / 10 short-answer / 5 practical-analytical | §1.21 (counted: 20/10/5) | §2.17 (counted: 20/10/5) |
| Answer guide | §1.22 | §2.18 |
| References and recommended reading | §1.23 (7 real sources) | §2.19 (7 real sources) |

Question and exercise counts were counted in the built sources. Answer keys were re-derived independently (see Section 4).

# 4. Technical and mathematical accuracy checks

- **Worked Example 1.1:** 250 N × 0.40 m = 100 N·m ✓. **1.2:** P = 200 × 2π(3000/60) ≈ 62.8 kW ✓. **1.3:** 90 × 1.35582 = 122.0 N·m; 12 lbf·in = 1.36 N·m; the 12× misread factor verified ✓.
- **Worked Example 2.1:** (π/4)(8.6²)(8.6)(4) ≈ 1,998 cm³ ✓. **2.2:** (499.5+62.5)/62.5 ≈ 9.0:1 ✓. **2.3:** 180 × 5000/9549 ≈ 94.2 kW ✓. Answer-guide computations (Ch.2 short-answer 2: ≈1,357 cm³; practical 4: CR ≈ 9.54:1, 2,460 cm³) recomputed ✓.
- **Conversion table:** 1 in = 25.4 mm; 1 lbf·ft = 1.35582 N·m; 1 psi ≈ 6.895 kPa; Imperial gallon 4.546 L vs US 3.785 L — all verified ✓.
- **No fabricated specifications:** chapters assert no universal torque values, compression pressures, oil-consumption limits, grades-for-engines or intervals; every such quantity is explicitly referred to manufacturer service information. Simulated case figures are labelled simulated in place.
- **References:** seven per chapter, all real published works or standards bodies (Erjavec; Duffy; Halderman; Heywood; Nunney; Reif (ed.); ISO 3779; SAE J300). No ISBNs, years, page numbers or standard clauses were invented; entries will gain edition details only when verified against publisher records at final assembly.

# 5. Defects found and corrected during Batch 2 QA

1. **Word-count shortfalls on first draft** (Ch.1: 5,066; Ch.2: 5,644 by source counter). Corrected with substantive expansions only — friction and unit-reading discipline, complaint-taking, maintenance literacy, lifting-equipment ratings (Ch.1); exhaust-heat management, intake/timing performance traps, friction-reduction trends, mounts/breathers/leak-tracing (Ch.2). Final counts in Section 2 exceed 6,000 on both counters.
2. **Figure label collisions** in the four-stroke diagram (spark-plug label over subtitle; flow arrows over headings) across two render iterations; fixed by annotation redesign (plug identified in caption; shortened flow arrows). Verified visually.
3. **Vehicle-layout diagram** cropping and engine/cabin overlap in first render; fixed by canvas/panel redesign. Verified visually.
4. **VIN diagram** adjacent “model-year/plant” label collision; fixed with short labels plus explanatory sentence. **Lubrication diagram:** return line crossed a component box and bottom box cropped; redrawn with manifold routing and edge return. All four figures visually re-inspected after correction.

# 6. Safety and honesty review (self-check)

Chapters instruct no high-voltage, airbag, brake-repair or lifting procedures; lifting, pressure-system, fuel and rotating-machinery content is framed as boundaries and supervised-context principles. Case resolutions describe professional sequences without presenting unsupervised learner execution. Simulated data is labelled simulated at each case and in chapter status notes. Specialist review (register R1/R2) remains required before publication-ready designation and before dependent media (presentations, narration, demonstrations) reuse chapter content as final.

# 7. Remaining known limitations

Photorealistic chapter photography is specified (Section 1.13 and Ch.2 production requirements) but not yet produced — embedded visuals at this draft stage are clean schematics, honestly captioned “generic — not to scale”. EPUB compilation of the full textbook occurs at Phase 04 completion when all 14 chapters plus front/back matter exist. Chapter answer guides are included within chapters at this stage and will be consolidated into the back-matter Answer Guide at assembly, with participant-facing question sections separated per Section 7 at that time.

# 8. Verdict

Batch 2 passes structural, quantitative, mathematical and consistency QA as recorded above. Status: **DRAFT_FOR_REVIEW** for BTS-TB-01 and BTS-TB-02. Recommended next batch: Chapters 3–4 (electrical/electronic systems; computerized diagnostics and OBD-II), preserving this chapter template exactly.

---

*End of BTS-QA-002 v0.1. Evidence: BTS_Batch2_QA_data.json.*
