# IENRL.901 production assets

## Deliverables

- `../../deck.html` — cinematic, interactive lecture deck.
- `../../video.html` — narrated 4K video player with chapter navigation.
- `video/ienrl-901-4k.mp4` — narrated 4K UHD MP4 with embedded English captions and 16 chapters.
- `video/ienrl-901-captions.vtt` — separate English captions.
- `video/ienrl-901-chapters.txt` — FFmpeg chapter metadata.
- `video/ienrl-901-timing.json` — scene start times and durations in seconds.
- `stills/scene-01.jpg` through `stills/scene-16.jpg` — complete 3840 × 2160 scene stills, including text, diagrams and the exact institutional footer.
- `images/scene-01.jpg` through `images/scene-16.jpg` — 3840 × 2160 photographic backgrounds without overlays.
- `images/raw/` — original generated or sourced images before 4K resizing and 16:9 cropping.
- `narration/scene-01.md` through `narration/scene-16.md` — original spoken narration, one file per scene.
- `scenes.json` — scene metadata, visual prompts, diagrams, choreography, transitions and image credits.
- `references.json` — legal references and primary-source links.
- `qa.json` — narration counts, timing and production checks.
- `lecture-data.js` — generated data used by the deck.

## Playback

Open `../../deck.html` directly, or serve the repository root with `python publisher/serve_ienrl.py 4173` and open `/deck.html` or `/video.html`. The interactive deck supports scene navigation, timed playback, captions, transcript and production notes, and browser speech synthesis. The standalone MP4 uses pre-rendered synthetic English narration (Piper / Lessac, US English) and embedded captions; the deck’s live narration uses the browser’s available English voice. The MP4 uses 25-second photographic/diagram beats and 0.75-second cross-dissolves. The video player provides chapter navigation and an external VTT track; the local server supports HTTP byte ranges for seeking.

Keyboard shortcuts: Left/Right = previous/next scene; Space = play/pause; N = narration; C = captions; S = scene list; T = notes; F = fullscreen; Escape = close panel.

## Image provenance and resolution

Scenes 01–09 use AI-generated photographic-style imagery. Scenes 10–16 use sourced photography from Pexels or Wikimedia Commons; each source, author and licence is recorded in `scenes.json` and shown in the deck’s Notes panel. The output canvas is 3840 × 2160 (16:9); source images were cropped and resized to that canvas and are not all native 4K captures. The full stills were exported from the deck and include the exact footer: `TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA`.

## Rebuild

From the repository root: `python publisher/build_ienrl_deck.py`.

The build checks that all 16 scenes are present, all instructional scenes meet 1,200 words, the instructional total meets 18,000 words, and all photographic backgrounds are 3840 × 2160. The current instructional total is 18,906 words; the cover is 137 words and is excluded from that minimum.
