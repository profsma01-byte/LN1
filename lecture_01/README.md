# Lecture 01 production folder

- `LECTURE_SCRIPT.md` — expanded narration and onscreen concepts for Topic 1, *Introduction to the field*.
- `STORYBOARD.md` — cinematic 30-minute sequence, scene direction, and concept overlays.
- `render_video.py` — reproducible build script for the HD presentation-led MP4 and SRT captions.
- `requirements.txt` — Python dependencies for the render script.
- `assets/` — seven cinematic, AI-generated stills used as illustrative visuals.
- `audio_work/` — narration text chunks and 19 generated MP3 clips used by the renderer.

## Production status

The 30-minute lecture MP4 and companion SRT are complete. The narration uses the automatically assigned English voice because the audition was skipped; it was not a user-selected voice.

To rebuild the video, install the dependencies and run:

```bash
python -m pip install -r lecture_01/requirements.txt
python lecture_01/render_video.py
```

The renderer fits the narration to a 30:00 timeline, creates slow camera movement over the stills, inserts the reflection pause, and writes the MP4 plus a companion SRT subtitle file. It targets roughly 45 MB and fails rather than delivering an MP4 over 95,000,000 bytes. The visuals are illustrative generated stills—not live-action footage.
