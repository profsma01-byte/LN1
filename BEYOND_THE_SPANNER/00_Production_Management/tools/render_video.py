"""Render a module video lecture (BTS-VL-01 pilot) from slide PNGs + narration MP3s.

Builds per-slide audio segments (scene MP3s concatenated, optional trims),
an SRT subtitle sidecar from the scene narration TXTs timed by measured MP3
durations, and encodes 1080p slideshow MP4 (fps=5, CRF 24, AAC 128k) with
ffmpeg from imageio-ffmpeg. Day 01 scene->slide mapping is explicit (pilot);
other modules need their mapping reviewed against slide/scene titles.

Usage: render_video.py <day>    (only Day 01 mapped so far)
"""
import os, re, sys, glob, subprocess, tempfile

FF = "/tmp/bts-venv/lib/python3.11/site-packages/imageio_ffmpeg/binaries/ffmpeg-linux-x86_64-v9.0.2"
ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", ".."))
SLIDES = os.path.join(ROOT, "06_Lecture_Presentations", "slide_images")
AUDIO = os.path.join(ROOT, "09_Audio_Lectures")
SCRIPTS = os.path.join(ROOT, "08_Spoken_Narrations")
OUTDIR = os.path.join(ROOT, "07_Video_Lectures")

def mp3_dur(p):
    from mutagen import File
    return File(p).info.length

def scene_mp3s(day, sc):
    fs = sorted(glob.glob(os.path.join(AUDIO, f"BTS_DAY{day:02d}_Scene_{sc:03d}_Narration*.mp3")))
    fs.sort(key=lambda p: (0 if p.endswith("Narration.mp3") else 1, p))
    return fs

def scene_dur(day, sc):
    return sum(mp3_dur(p) for p in scene_mp3s(day, sc))

# Day 01 segments: (slide_no, [(scene, part_lo, part_hi)], trim_start_s_on_segment, trim_end_s_on_segment)
# parts are 1-based clip indexes within the scene (1 = base file)
DAY01_SEGMENTS = [
    (1,  [(1,1,2)], None, None),
    (2,  [(2,1,99)], None, None),
    (3,  [(3,1,99)], None, None),
    (4,  [(4,1,1)], 0, 20),          # roadmap over first 20 s of Scene 004
    (5,  [(1,3,99)], None, None),    # chapter overview = tail of Scene 001
    (6,  [(4,1,99)], 20, None),      # remainder of Scene 004
    (7,  [(5,1,99)], None, None),
    (8,  [(6,1,99)], None, None),
    (9,  [(7,1,99)], None, None),
    (10, [(8,1,99)], None, None),
    (11, [(9,1,99)], None, None),
    (12, [(10,1,99)], None, None),
    (13, [(11,1,99)], None, None),
    (14, [(12,1,99)], None, None),
    (16, [(13,1,99)], None, None),
    (17, [(14,1,99)], None, None),
    (18, [(15,1,99),(16,1,99),(17,1,99)], None, None),  # worked-examples overview slide
    (19, [(18,1,99)], None, None),
    (20, [(19,1,99)], None, None),
    (21, [(20,1,99)], None, None),
    (22, [(21,1,99)], None, None),
    (15, [(22,1,99)], None, None),   # emerging technologies (deck order differs; narration order used)
    (23, [(23,1,99)], None, None),
    (24, [(24,1,99)], None, None),
]

def seg_files(day, spec):
    out = []
    for sc, lo, hi in spec:
        fs = scene_mp3s(day, sc)
        out += [f for i, f in enumerate(fs, 1) if lo <= i <= hi]
    return out

def run(cmd):
    print("+", " ".join(cmd[:6]), "...", flush=True)
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-3000:]); raise SystemExit(f"ffmpeg failed: {cmd[1]}")

def make_segment_audio(day, idx, spec, trim_in, trim_out, tmp):
    files = seg_files(day, spec)
    lst = os.path.join(tmp, f"seg{idx:02d}.txt")
    with open(lst, "w") as fh:
        for f in files: fh.write(f"file '{f}'\n")
    out = os.path.join(tmp, f"seg{idx:02d}.m4a")
    cmd = [FF, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst]
    if trim_in: cmd += ["-ss", str(trim_in)]
    if trim_out: cmd += ["-t", str(trim_out - (trim_in or 0))]
    cmd += ["-c:a", "aac", "-b:a", "128k", out]
    run(cmd)
    return out

def fmt_ts(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def make_srt(day, nscenes, tmp):
    cues, t = [], 0.0
    for sc in range(1, nscenes + 1):
        txt = open(os.path.join(SCRIPTS, f"BTS_DAY{day:02d}_Scene_{sc:03d}_Script.txt"), encoding="utf-8").read().strip()
        sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", txt) if s.strip()]
        dur = scene_dur(day, sc)
        words = [len(s.split()) for s in sents]; tot = sum(words) or 1
        ct = t
        for s, w in zip(sents, words):
            cd = dur * w / tot
            cues.append((ct, ct + cd, " ".join(s.split())))
            ct += cd
        t += dur
    p = os.path.join(tmp, "subs.srt")
    with open(p, "w", encoding="utf-8") as fh:
        for i, (a, b, txt) in enumerate(cues, 1):
            fh.write(f"{i}\n{fmt_ts(a)} --> {fmt_ts(max(b, a + 0.8))}\n{txt}\n\n")
    return p, t

def main():
    day = int(sys.argv[1])
    assert day == 1, "Only Day 01 mapping defined (pilot)"
    tmp = tempfile.mkdtemp(prefix=f"vid_day{day:02d}_")
    print("tmp:", tmp, flush=True)
    nscenes = 24
    # segment durations (from source mp3s, trims applied arithmetically)
    audios, slides_txt = [], []
    for idx, (slide_no, spec, ti, to) in enumerate(DAY01_SEGMENTS, 1):
        files = seg_files(day, spec)
        d = sum(mp3_dur(f) for f in files)
        if ti: d -= ti
        if to: d -= (sum(mp3_dur(f) for f in files) - to)
        png = os.path.join(SLIDES, f"BTS_DAY{day:02d}_Slide_{slide_no:03d}_4K.png")
        seg = make_segment_audio(day, idx, spec, ti, to, tmp)
        audios.append(seg)
        slides_txt.append((png, d))
        print(f"segment {idx:02d}: slide {slide_no:02d}  {d:7.1f}s  files={len(files)}", flush=True)
    total = sum(d for _, d in slides_txt)
    print(f"total video duration: {total:.1f}s", flush=True)
    # SRT (scene-timed)
    srt, _ = make_srt(day, nscenes, tmp)
    # image concat list (last image repeated per concat-demuxer convention)
    img_lst = os.path.join(tmp, "slides.txt")
    with open(img_lst, "w") as fh:
        for png, d in slides_txt:
            fh.write(f"file '{png}'\nduration {d:.3f}\n")
        fh.write(f"file '{slides_txt[-1][0]}'\n")
    aud_lst = os.path.join(tmp, "audio.txt")
    with open(aud_lst, "w") as fh:
        for a in audios: fh.write(f"file '{a}'\n")
    out = os.path.join(OUTDIR, f"BTS_DAY{day:02d}_Video_Lecture_PILOT.mp4")
    # Per-slide segment encodes (bounded memory), then a stream-copy mux.
    # Encoding the whole concat-demuxer image list in one pass OOM-stalls:
    # the demuxer races ahead decoding 4K PNGs into the frame queue
    # (observed twice on the Day 01 pilot, exit 137).
    from PIL import Image
    vids = []
    for idx, (png, d) in enumerate(slides_txt, 1):
        small = os.path.join(tmp, f"slide{idx:02d}_1080.png")
        Image.open(png).convert("RGB").resize((1920, 1080), Image.LANCZOS).save(small)
        segv = os.path.join(tmp, f"segvid{idx:02d}.mp4")
        frames = max(1, round(d * 5))
        run([FF, "-y", "-loglevel", "error",
             "-loop", "1", "-framerate", "5", "-i", small,
             "-frames:v", str(frames),
             "-vf", "scale=1920:1080:flags=lanczos,format=yuv420p",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "24",
             "-pix_fmt", "yuv420p", "-an", segv])
        vids.append(segv)
        print(f"video segment {idx:02d} done ({frames} frames)", flush=True)
    vid_lst = os.path.join(tmp, "vidsegs.txt")
    with open(vid_lst, "w") as fh:
        for v in vids: fh.write(f"file '{v}'\n")
    # sidecar SRT copy next to the MP4 for players that prefer external subs
    import shutil
    shutil.copy(srt, os.path.join(OUTDIR, f"BTS_DAY{day:02d}_Video_Lecture_PILOT.srt"))
    run([FF, "-y", "-loglevel", "error",
         "-f", "concat", "-safe", "0", "-i", vid_lst,
         "-f", "concat", "-safe", "0", "-i", aud_lst,
         "-i", srt,
         "-map", "0:v", "-map", "1:a", "-map", "2:s",
         "-c:v", "copy", "-c:a", "copy",
         "-c:s", "mov_text",
         "-movflags", "+faststart", out])
    print("OUT:", out, os.path.getsize(out) // 1024 // 1024, "MB", flush=True)
    print("DONE", flush=True)

if __name__ == "__main__":
    main()
