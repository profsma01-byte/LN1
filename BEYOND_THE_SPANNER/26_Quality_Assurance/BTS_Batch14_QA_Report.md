---
title: Batch 14 QA Report
subtitle: Beyond the Spanner — International Professional E-Workshop on Modern Automotive Technology and Mechanical Excellence
eyebrow: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
doc_label: QUALITY ASSURANCE — DOCUMENT BTS-QA-014
organiser: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION USA
mode: 100% Online
duration: Two Weeks (14 Days)
website: www.tbuglobalextensionusa.com
president: Prof. Adeleke Daniel Durojaiye (PhD)
status_line: QA EVIDENCE REPORT v0.1 — 28 December 2026
short_title: BTS Batch 14 QA Report
---
# 1. Scope

Batch 14 (Checkpoint CP-014, 28 December 2026) records the first **complete module** of BTS-NR-02 (Phase 10, Spoken Narration Audio): all 24 scenes of Module 1 (Day 01, Foundations of Modern Automotive Technology) synthesised in production voice voice-00 from the verified CP-012 narration scripts, transcoded to 128 kbps mono MP3 with the new `tools/audio_batch.py`, and fully measured. The CP-012 pilot (Scenes 1–3) is subsumed in this complete module set. Verification is against the BTS-PM-002 specification (NR-02: "Single auditioned production voice; durations reported from actual counts", gate User voice selection at audition — voice-00 selected CP-010). Machine evidence: `BTS_Batch14_QA_data.json`. BTS-NR-02 remains **IN_PRODUCTION** (1 of 14 modules); the bitrate/storage decision for Modules 2–14 is brought forward with measured actuals (§3).

# 2. Verified measurements (mutagen read-back, all 91 clips)

| Measure | Value |
|---|---|
| Scenes recorded | 24 / 24 (every scene; part sequences contiguous, no gaps, no missing parts) |
| Clips | 91 MP3 (128 kbps mono), 19.4–131.7 s each |
| Total duration | 7,775.7 s = **129.6 min (2.16 h)** |
| Total size | **118.6 MB** |
| Narration words (script) | 17,900 |
| Measured tempo | **138 wpm** (script estimate 130 wpm — actual 6% faster) |
| Per-scene duration range | 234 s (Scene 24) – 397 s (Scene 7) |

# 3. Programme projection and decision brought forward

Extrapolating measured Module 1 actuals to all 322 scenes / 251,074 words: full-set runtime **≈30.2 h**; size **≈1,661 MB at 128 kbps** or **≈831 MB at 64 kbps** mono speech. Against the VL-01 target (≈2 h/module, ≈28 h total), actual narration runs ≈2.16 h/module — the target will be reported against honestly. The decision required (recorded at CP-015): (a) continue at 128 kbps, (b) switch Modules 2–14 to 64 kbps speech bitrate, or (c) stage bulk media to institutional cloud storage with manifest references per PM-005 standing rule 5. Production rate observed: 10 synthesis calls/turn cap → ≈91 clips ≈ 10 batches/module; remaining 13 modules ≈ 118 batches — batching across sessions is inherent to the tooling and is planned accordingly.

# 4. Production notes and defects

- **Turn-cap burn (Batch 12→14 lesson):** during the Scene 12–13 batch, a 9-clip parallel burst mostly failed transiently, and the service counts failed attempts toward the 10-per-turn cap — only 3 clips landed that turn; the 6-clip carry-over was cleared next turn with no loss (part-contiguity check in §2 confirms). Mitigation adopted and retained: synthesis issued in groups of 5; no same-turn retries beyond cap. All other batches ran 9–10/10 clean.
- **Pipeline:** per-scene TXT → sentence-boundary chunks ≤1,400 chars → voice-00 WAV → lameenc MP3 128 kbps (durations verified unchanged at every transcode) → mutagen measurement. `tools/audio_batch.py` added this batch (transcode + measure + cumulative report).
- **Voice consistency:** single voice (voice-00) across all 91 clips, pilot and production batches alike; no re-audition.

# 5. Residual items and next actions

- Register items A1–A13 and R1–R2 remain OPEN. R1/R2 still gate VL-01 video publication from held chapters; Chapter 8 (Day 08) narration, when recorded, must preserve the recognition/referral boundary already verified in script form (CP-013).
- **Decision at CP-015:** bitrate/storage route for Modules 2–14 (§3). Then: bulk NR-02 recording → NR-03 subtitles synchronised to final audio → VL-01 video lectures (labelled unrendered packages where rendering is not feasible, per specification).
