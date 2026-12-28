# 07 Video Lectures

Cinematic video lectures (BTS-VL-01, Phase 10): MP4 where renderable, otherwise
labelled unrendered asset packages. Rendered with
`00_Production_Management/tools/render_video.py` (ffmpeg via imageio-ffmpeg):
1080p slide slideshow (5 fps, H.264 CRF 24) + voice-00 narration (AAC 128 kbps)
+ subtitles (embedded mov_text track and sidecar .srt).

## Day 01 pilot render (Batch 15, CP-015)

- `BTS_DAY01_Video_Lecture_PILOT.mp4` — **2:09:35.76, 139 MB**, 1920×1080.
  Slideshow of the 24 Day-01 slide images timed to the measured Module 1
  narration (7,775.7 s), scene↔slide alignment by template mapping
  (`render_video.py` DAY01_SEGMENTS): roadmap slide holds the first 20 s of
  Scene 004, chapter-overview slide carries the tail of Scene 001, the single
  worked-examples slide (S18) spans Scenes 015–017, and the emerging-
  technologies slide (S15) is placed at its narration position (Scene 022).
  Subtitle cues are timed from measured MP3 durations with within-scene
  word-proportional distribution (pilot-grade sync, ±a few seconds).
- `BTS_DAY01_Video_Lecture_PILOT.srt` — sidecar subtitles (same timing).
- `BTS_DAY01_Pilot_Sample60s.mp4` — 60-second feasibility sample (Slide 001 +
  Scene 001 audio) used for the render-speed/size measurement.
- The pilot MP4 is a large binary: it is **not committed to git**. A split-copy
  backup (`.part1`/`.part2` + reassembly note) is held in the programme's
  Google Drive folder ("Beyond the Spanner — Programme Copy (28 Dec 2026)").

Render lessons (recorded for VL-01 production): single-pass encodes of the
4K-PNG concat list OOM-stall on the frame queue — per-slide segment encodes
followed by a stream-copy mux are the supported pipeline. Static-slide video
bitrate is tiny (≈14 kb/s); file size is dominated by the 128 kbps audio.

## Status

Pilot only. Full BTS-VL-01 (14 modules, ≈2 h each) follows completion of
NR-02 bulk audio (Modules 2–14) and NR-03 subtitle synchronisation; per-module
scene↔slide mappings must be reviewed for each module (slide/scene counts and
template order vary). Deliverable status remains NOT_STARTED until the full
set is rendered or formally packaged as labelled unrendered assets.

Parent specification: MASTER PRODUCTION PROMPT Sections 32–33.
