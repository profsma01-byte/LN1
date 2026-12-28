---
title: Batch 13 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-013
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 13 QA Report
---
# 1. Scope

Batch 13 (Checkpoint CP-013, 28 December 2026) **completes Phase 09**: BTS-NR-01 video lecture scripts and storyboards for Modules 5–14 (`08_Spoken_Narrations/BTS_VideoScript_Day05…14.md` + PDF/DOCX masters, plus 230 per-scene narration TXTs), generated from the verified textbook chapters by `tools/generate_video_scripts.py` (run `5-14`) — the same generator and iterative word-target scaling verified for Modules 1–4 at CP-012 (BTS-QA-012). Verification is against the BTS-PM-002 specification (NR-01: "14 modules; 20+ scenes each; full Section 11 scene template; 17,000–20,000 words per module", gate Technical review). Machine evidence: `BTS_Batch13_QA_data.json`. With Modules 1–4 (CP-012) and 5–14 (this batch) both verified, BTS-NR-01 is complete at **DRAFT_FOR_REVIEW** standard. BTS-NR-02 (spoken audio) remains IN_PRODUCTION at pilot stage.

# 2. Verified measurements

| Module (Day / Chapter) | Scenes | Narration words (TXT) | Est. runtime @130 wpm | Script pages (PDF) |
|---|---|---|---|---|
| Day 05 (CH05) | 24 | 17,858 | ≈137 min | 35 |
| Day 06 (CH06) | 24 | 17,940 | ≈138 min | 35 |
| Day 07 (CH07) | 23 | 17,925 | ≈137 min | 35 |
| Day 08 (CH08) | 22 | 17,830 | ≈137 min | 35 |
| Day 09 (CH09) | 23 | 17,868 | ≈137 min | 36 |
| Day 10 (CH10) | 22 | 18,127 | ≈139 min | 36 |
| Day 11 (CH11) | 23 | 17,933 | ≈137 min | 36 |
| Day 12 (CH12) | 23 | 17,860 | ≈137 min | 36 |
| Day 13 (CH13) | 24 | 17,910 | ≈137 min | 36 |
| Day 14 (CH14) | 22 | 17,905 | ≈137 min | 36 |

Whole-deliverable totals (Modules 1–14, CP-012 + CP-013): **322 scenes; 251,074 narration words** (≈1,932 min ≈ 32.2 h at 130 wpm; the measured voice-00 pilot tempo in CP-012 ran slightly faster, ≈119 wpm, implying ≈35 h recorded — Phase 10 will report actuals). Every module: scenes ≥ 22 ✓ (spec ≥ 20); narration words inside 17,000–20,000 ✓ (narrowest margin Day 04: +789 above floor). Script masters verify clean (`verify_documents.py`: placeholders 0 on all 14; MD body 19,172–19,598 / DOCX 19,045–19,532 words including scene template furniture; PDFs 35–36 pp.). Narration TXTs: 322 files, zero markup leakage and zero verbatim "In other words:" restatements across all 14 modules ✓.

# 3. Boundary-chapter narration audit

The four held-boundary chapters were sample-audited in narration form this batch (Modules 1–4 carried no held content beyond inherited statements):

- **Day 08 (CH08, high voltage):** narration keeps every first test on the low-voltage/external/data-reading side; traction-circuit work is "referral territory by definition", specialist toolkit "trained, authorized personnel only (Section 8.11)" — recognition/referral only, no procedures or values asserted ✓.
- **Day 09 (CH09, restraints):** "this programme authorizes no restraint-system service… only under manufacturer procedures by authorized personnel" (§9.12 referral) ✓.
- **Day 10 (CH10, ADAS/AI):** calibration treated as concept, stakes and boundaries — "manufacturer-procedure-bound and condition-bound", workshop "cannot perform in-house", job card states required/performed/referred; no calibration procedure, dimension or value asserted ✓.
- **Day 11 (CH11, safety):** safety principles and non-negotiables only; no numeric limits introduced ✓.

All boundary statements are inherited verbatim-in-substance from the verified chapters via the generator's safety-section extraction; none were extended in adaptation.

# 4. Production notes

- **First-run success:** unlike Batch 12's first run, the corrected generator landed all ten modules in band on the first `5-14` run (iterative scaling retained from CP-012). No generator changes were needed for this batch.
- **Rebuild hygiene:** Days 01–04 masters were rebuilt during verification and then reverted (content counts identical to CP-012 verification: MD/DOCX words unchanged), so the committed Day 01–04 binaries remain the CP-012 builds — no binary churn carried into this batch.
- **Scene template:** unchanged from CP-012 — visual direction, on-screen text, spoken narration, 130 wpm duration estimate, source section per scene; assessment sections excluded (no answers anywhere).

# 5. Residual items and holds (unchanged by this batch)

- Register items A1–A13 and review items R1–R2 remain OPEN. Phase 09 exit is met at DRAFT_FOR_REVIEW standard; the NR-01 Technical review gate, and R1/R2 for dependent media, still apply to publication and to BTS-VL-01 video production from held chapters (Days 8–11).
- **Phase 10 is next:** BTS-NR-02 bulk narration in voice-00 (322 scenes; ≈1,000 synthesis chunks at pilot chunking — production must be batched across sessions within per-turn generation caps), BTS-NR-03 subtitles synchronised to final audio, BTS-VL-01 video lectures (≈2 h/module target; at measured tempo the full set runs ≈32–35 h, so the ≈28 h target will be reported honestly against actuals). The storage/bitrate decision flagged at CP-012 (128 kbps full set ≈1.8 GB) must be recorded before bulk recording; standing rule PM-005 §6.5 anticipates institutional cloud staging for large media.
