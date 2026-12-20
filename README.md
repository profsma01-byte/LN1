# LN1

## IENRL.901 — Advanced International Energy and Natural Resources Law

- [Open the cinematic lecture deck](deck.html)
- [Watch the narrated video with chapter navigation](video.html)
- [Download the 4K narrated MP4](assets/ienrl-901/video/ienrl-901-4k.mp4)
- [English captions](assets/ienrl-901/video/ienrl-901-captions.vtt), [chapter markers](assets/ienrl-901/video/ienrl-901-chapters.txt) and [timing manifest](assets/ienrl-901/video/ienrl-901-timing.json)
- [Full lecture script and production prompts](markdown-files/IENRL.901-Advanced-International-Energy-and-Natural-Resources-Law-Lecture.md)
- [16 scene stills (4K UHD)](assets/ienrl-901/stills/)
- [Scene backgrounds (4K UHD)](assets/ienrl-901/images/)
- [Word-count and production QA](assets/ienrl-901/qa.json)
- [Reusable video lecture prompt](markdown-files/IENRL-Video-Lecture-Custom-Prompt.md)

The deck is a static HTML presentation. Open `deck.html` directly or serve the repository root with `python publisher/serve_ienrl.py 4173` (supports byte-range seeking for the MP4). It includes timed playback, scene navigation, captions, browser-based spoken narration, transcripts, visual prompts and source credits. Open `video.html` for the narrated MP4 with chapter navigation, or use the direct MP4 link. The MP4 contains pre-rendered synthetic English narration, embedded English captions and 16 chapter markers. Video imagery is 3840 × 2160 (16:9), with 25-second visual beats and cross-dissolves; the exact institutional footer remains visible.

To rebuild the lecture data, manuscript and QA report after editing the scene metadata or narration: `python publisher/build_ienrl_deck.py`.

Optional video rebuild: install `piper-tts`, `imageio-ffmpeg`, `Pillow` and `playwright-core`; provide the standard `en_US-lessac-medium.onnx` Piper model and its JSON config. Export the deck layers with `node publisher/export_ienrl_layers.mjs` while the local deck server is running, then run `python publisher/render_ienrl_video.py --model /path/to/en_US-lessac-medium.onnx`. Intermediate 4K layers and WAV files are kept outside Git in `/tmp/ienrl-video-work` by default.
