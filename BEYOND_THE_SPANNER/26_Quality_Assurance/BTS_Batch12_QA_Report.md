---
title: Batch 12 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-012
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 12 QA Report
---
# 1. Scope

Batch 12 (Checkpoint CP-012, 28 December 2026) begins Phase 09 (Video Scripts and Narration) and pilots Phase 10 (Spoken Narration Audio): BTS-NR-01 video lecture scripts/storyboards for Modules 1–4 (`08_Spoken_Narrations/BTS_VideoScript_Day01…04.md` + PDF/DOCX masters, plus 92 per-scene narration TXTs), generated from the verified textbook chapters by the new `tools/generate_video_scripts.py`; and a BTS-NR-02 audio pilot — Module 1 Scenes 1–3 synthesised in production voice voice-00 (selected CP-010) and transcoded to MP3 (`09_Audio_Lectures/`). Verification is against the BTS-PM-002 specifications (NR-01: "14 modules; 20+ scenes each; full Section 11 scene template; 17,000–20,000 words per module", gate Technical review; NR-02: "Single auditioned production voice; durations reported from actual counts", gate User voice selection at audition). Machine evidence: `BTS_Batch12_QA_data.json`. **Neither deliverable is complete**: NR-01 stands at 4 of 14 modules and NR-02 at a 3-scene pilot, so both are recorded **IN_PRODUCTION** in BTS-PM-002 — not DRAFT_FOR_REVIEW.

# 2. Verified measurements

| Module (Day / Chapter) | Scenes | Narration words (TXT) | Est. runtime @130 wpm | Script pages (PDF) |
|---|---|---|---|---|
| Day 01 (CH01) | 24 | 17,900 | ≈138 min | 35 |
| Day 02 (CH02) | 22 | 18,314 | ≈141 min | 36 |
| Day 03 (CH03) | 24 | 17,915 | ≈138 min | 35 |
| Day 04 (CH04) | 22 | 17,789 | ≈137 min | 36 |

Per-module minimums met for Modules 1–4: scenes ≥ 20 ✓; narration words inside 17,000–20,000 ✓ (every module sits mid-band, ≥789 words above the floor). Script masters verify clean (`verify_documents.py`: placeholders 0 on all four; MD body 19,267–19,598 / DOCX 19,045–19,532 words including scene template furniture). Narration TXTs: 92 files, zero markup leakage (`**`, `__`, `|`, headings, TODO/TBD all absent) ✓.

**Audio pilot (measured, mutagen read-back):** 10 MP3 clips (128 kbps mono), Module 1 Scenes 1–3 complete. Durations 36.7–108.2 s, total **896.5 s (≈14.9 min)**, 13.7 MB total. Single production voice voice-00 throughout ✓; clip durations match the synthesised WAV intermediates exactly after transcoding ✓.

# 3. Scene and script structure

Each scene follows the full Section 11 template: scene number/title, visual direction, on-screen text, spoken narration, estimated duration (130 wpm), and source chapter section. Module assembly: opener → learning objectives → dedicated key-terminology-in-speech scene → content scenes in chapter order → two figure-study scenes (the chapter's embedded schematics, captioned in speech) → up to three worked examples → up to two simulated case studies → safety and boundaries → professional pitfalls → emerging developments → summary → close. Assessment sections are excluded (no answers anywhere, consistent with the workbook/lecture separation). Chapter tables are converted to spoken row sentences so nothing on screen is silently dropped from narration; wording is normalised for speech (units spelled as spoken where the chapter itself does so).

# 4. Defects corrected in this batch

- **First run below word band (11,687–12,975 narration words/module) and Day 02 at 19 scenes:** causes were (a) chapter tables collapsed to a single "see table" sentence, (b) thin sections (e.g. a one-sentence faults section) starved the expansion loop, and (c) no dedicated terminology scene. Fixed structurally in the generator: spoken table-row conversion (first 15 rows + continuation note), presenter framing/self-check/terminology banks cycled against a per-scene word target with iterative whole-module rescaling, a terminology-in-speech scene drawn from §x.3, and a scene-split guarantee (≥22 scenes/module). Rerun landed all four modules mid-band at 22–24 scenes.
- **Verbatim restatement padding (caught on read-back of Day 01 Scenes 1–2):** the first expansion pass repeated chapter sentences prefixed "In other words:", which is technically word-count but not publishable narration. Rewritten: expansion now uses topical presenter framing, term-named self-tests (terms drawn from each chapter's own glossary), and next-section spoken previews, with a capped one-line recap. Read-back after the fix: zero "In other words:" restatements; sample scenes re-read clean (Day 01 Scenes 1–3, Day 04 Scene 12 figure study) with no markup or formatting leakage into speech.
- **WAV bulk (75 MB for 10 clips):** pilot audio retains only 128 kbps MP3 (13.7 MB), transcoded locally (lameenc) with durations verified unchanged; WAV intermediates discarded. Phase 10 bulk recording (≈28 h programme) will need an agreed bitrate/storage decision recorded at its checkpoint (see §6).

# 5. Boundary fidelity

Scripts and pilot narration inherit the verified chapter boundaries unchanged: Chapter 8 content recognition/referral only (no HV procedures or values), Chapter 9 §9.12 restraint referral only, Chapter 10 ADAS documentation/referral only (no calibration), Chapter 11 safety principles only. Modules 1–4 carry no held boundary content beyond these inherited statements. R1 (specialist review) and R2 (safety review) remain OPEN and gate publication and any dependent video production (BTS-VL-01); script drafting is not gated by them.

# 6. Residual items and next actions

- **Modules 5–14 scripts outstanding** (generator run `5-14` with the same iterative scaling; expected 22–24 scenes and 17.8–18.3k words each). Until then NR-01 stays IN_PRODUCTION.
- **Full NR-02 audio not yet recorded**: 92 scene TXTs exist for Modules 1–4 (≈9.2 h at measured tempo); bulk synthesis must respect the per-turn generation cap and the storage decision in §4. Subtitles (BTS-NR-03) and video lectures (BTS-VL-01) follow in Phase 10.
- Register items A1–A13 and R1–R2 remain OPEN. Next in order per BTS-PM-005: complete Phase 09 scripts (Modules 5–14), then Phase 10 audio/subtitles/video, then Phases 11–23.
