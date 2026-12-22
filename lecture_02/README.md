# Lecture 02 production folder

- `lecture_02_sovereignty_jurisdiction.mp4` — completed 30-minute, 1280×720 lecture video (43.18 MB).
- `lecture_02_sovereignty_jurisdiction.srt` — companion subtitles (249 cues).
- `LECTURE_SCRIPT.md` — narration and onscreen concepts for *Sovereignty, Jurisdiction, and Entitlement to Natural Resources*.
- `STORYBOARD.md` — timing and visual direction for the presentation-led video.
- `render_video.py` — rebuilds the MP4, title/section cards, and SRT captions.
- `assets/` — AI-generated illustrative stills; the renderer also reuses selected Lecture 01 stills.
- `audio_work/` — sentence-bounded narration chunks and the 20 generated voice clips.

The renderer targets about 45 MB and removes any export exceeding the hard 95,000,000-byte individual-file maximum. The video includes a 20-second reflection pause. Narration uses the automatically assigned English voice because the audition was skipped. The visuals are cinematic stills with slow camera movement, not live-action footage.

To rebuild, install the dependencies and run:

```bash
python -m pip install -r lecture_02/requirements.txt
python lecture_02/render_video.py
```
