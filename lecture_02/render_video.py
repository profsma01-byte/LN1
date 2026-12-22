#!/usr/bin/env python3
"""Build the 30-minute Lecture 02 MP4 from the narration clips and still assets.

Setup: python -m pip install -r lecture_02/requirements.txt
Render: python lecture_02/render_video.py
Prepare presentation cards only: python lecture_02/render_video.py --slides-only

The video is an educational, presentation-led lecture using AI-generated stills,
slow camera movement, and concise concept overlays (not generated live-action footage).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import shlex
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
WORK = ROOT / "video_work"
SLIDES = WORK / "slides"
SCRIPT = ROOT / "LECTURE_SCRIPT.md"
AUDIO_WORK = ROOT / "audio_work"
OUTPUT = ROOT / "lecture_02_sovereignty_jurisdiction.mp4"
WIDTH, HEIGHT = 1280, 720
FPS = 24
TARGET_SECONDS = 30 * 60
TITLE_SECONDS = 8
REFLECTION_SECONDS = 20
END_SECONDS = 10
NARRATION_SECONDS = TARGET_SECONDS - TITLE_SECONDS - REFLECTION_SECONDS - END_SECONDS
# Target about 45 MB for headroom; every exported lecture must stay below 95 MB.
MAX_OUTPUT_BYTES = 95_000_000

SCENES = [
    "scene_01_maritime_entitlement.jpg",
    "../../lecture_01/assets/scene_05_treaty_table.jpg",
    "scene_02_authority_and_licensing.jpg",
    "scene_03_shared_river.jpg",
    "scene_02_authority_and_licensing.jpg",
    "../../lecture_01/assets/scene_05_treaty_table.jpg",
    "scene_03_shared_river.jpg",
    "scene_02_authority_and_licensing.jpg",
    "scene_01_maritime_entitlement.jpg",
    "scene_01_maritime_entitlement.jpg",
    "scene_03_shared_river.jpg",
    "scene_01_maritime_entitlement.jpg",
    "../../lecture_01/assets/scene_02_legal_conference.jpg",
    "scene_03_shared_river.jpg",
    "scene_01_maritime_entitlement.jpg",
]


def load_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size=size)
    return ImageFont.load_default()


def wrap_text(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    lines: list[str] = []
    for raw_line in text.splitlines() or [text]:
        words = raw_line.split()
        if not words:
            lines.append("")
            continue
        current = words[0]
        for word in words[1:]:
            trial = f"{current} {word}"
            if draw.textbbox((0, 0), trial, font=font)[2] <= max_width:
                current = trial
            else:
                lines.append(current)
                current = word
        lines.append(current)
    return lines


def draw_wrapped(draw: ImageDraw.ImageDraw, text: str, xy: tuple[int, int], font: ImageFont.FreeTypeFont,
                 fill: tuple[int, int, int, int], max_width: int, line_gap: int = 10) -> int:
    x, y = xy
    lines = wrap_text(draw, text, font, max_width)
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill, stroke_width=0)
        box = draw.textbbox((x, y), line or " ", font=font)
        y += (box[3] - box[1]) + line_gap
    return y


def make_background(image_path: Path) -> Image.Image:
    image = Image.open(image_path).convert("RGB")
    image = ImageOps.fit(image, (WIDTH, HEIGHT), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
    base = image.convert("RGBA")
    # A cinematic navy veil, strongest at the left so the type stays legible.
    alpha_row = Image.new("L", (WIDTH, 1))
    alpha_row.putdata([int(190 - 105 * (x / max(1, WIDTH - 1))) for x in range(WIDTH)])
    alpha = alpha_row.resize((WIDTH, HEIGHT))
    veil = Image.new("RGBA", (WIDTH, HEIGHT), (4, 12, 24, 0))
    veil.putalpha(alpha)
    base = Image.alpha_composite(base, veil)
    # Gentle darkening at the bottom carries small labels and the progress marker.
    bottom = Image.new("RGBA", (WIDTH, HEIGHT), (2, 7, 14, 0))
    bottom_alpha = Image.new("L", (1, HEIGHT))
    bottom_alpha.putdata([int(100 * (y / max(1, HEIGHT - 1)) ** 2) for y in range(HEIGHT)])
    bottom.putalpha(bottom_alpha.resize((WIDTH, HEIGHT)))
    return Image.alpha_composite(base, bottom)


def draw_common_footer(image: Image.Image, current: int, total: int) -> None:
    draw = ImageDraw.Draw(image, "RGBA")
    x0, x1, y = 78, WIDTH - 78, HEIGHT - 36
    draw.rounded_rectangle((x0, y, x1, y + 3), radius=2, fill=(235, 238, 241, 70))
    if current > 0:
        fill_x = x0 + int((x1 - x0) * current / total)
        draw.rounded_rectangle((x0, y, fill_x, y + 3), radius=2, fill=(226, 174, 93, 255))


def make_title_slide(path: Path) -> None:
    image = make_background(ASSETS / "scene_01_maritime_entitlement.jpg")
    draw = ImageDraw.Draw(image, "RGBA")
    gold = (234, 185, 111, 255)
    white = (247, 248, 250, 255)
    draw.text((80, 72), "INTERNATIONAL ENERGY & NATURAL RESOURCES LAW", font=load_font(20, True), fill=gold)
    draw.rectangle((80, 215, 87, 510), fill=gold)
    draw_wrapped(draw, "WHO CONTROLS\nTHE RESOURCE?", (112, 220), load_font(58, True), white, 950, 14)
    draw.text((114, 440), "LECTURE 02  /  SOVEREIGNTY, JURISDICTION & ENTITLEMENT", font=load_font(24, True), fill=gold)
    draw.text((114, 494), "A legal map of authority and rights over natural resources", font=load_font(21), fill=(237, 240, 245, 255))
    draw.text((80, 640), "30-MINUTE PRESENTATION-LED LECTURE", font=load_font(17, True), fill=(237, 240, 245, 220))
    image.convert("RGB").save(path, quality=94)


def make_section_slide(path: Path, section: dict, index: int, total: int) -> None:
    image = make_background(ASSETS / section["scene"])
    draw = ImageDraw.Draw(image, "RGBA")
    gold = (234, 185, 111, 255)
    white = (248, 249, 251, 255)
    muted = (224, 230, 238, 245)
    draw.text((80, 62), "INTERNATIONAL ENERGY & NATURAL RESOURCES LAW", font=load_font(17, True), fill=gold)
    draw.text((WIDTH - 205, 62), f"{index:02d}  /  {total:02d}", font=load_font(18, True), fill=(245, 246, 248, 225))
    draw.rectangle((80, 190, 87, 478), fill=gold)
    title = section["title"].strip()
    draw_wrapped(draw, title, (112, 195), load_font(44, True), white, 1000, 12)
    concept = section["concept"].strip()
    y = draw_wrapped(draw, concept, (114, 375), load_font(27, True), gold, 1010, 9)
    if index == 3:
        y += 10
        draw.text((114, min(y, 570)), "UNGA Res. 1803 (XVII) · 1962  |  Res. 3281 (XXIX) · 1974", font=load_font(18), fill=muted)
    elif index == 9:
        y += 10
        draw.text((114, min(y, 570)), "UNCLOS (1982) · Articles 2, 3, 56, and 77", font=load_font(18), fill=muted)
    draw.text((80, 620), f"LECTURE 02  ·  {section['chapter'].upper()}", font=load_font(15, True), fill=muted)
    draw_common_footer(image, index, total)
    image.convert("RGB").save(path, quality=94)


def make_reflection_slide(path: Path) -> None:
    image = make_background(ASSETS / "scene_03_shared_river.jpg")
    draw = ImageDraw.Draw(image, "RGBA")
    gold = (234, 185, 111, 255)
    white = (248, 249, 251, 255)
    draw.text((80, 76), "PAUSE  /  20 SECONDS", font=load_font(19, True), fill=gold)
    draw.rectangle((80, 230, 87, 490), fill=gold)
    draw_wrapped(draw, "LOOK AGAIN.\nWHAT IS THE LEGAL QUESTION?", (112, 235), load_font(48, True), white, 980, 14)
    draw_wrapped(draw, "Which state, people, or institution has the relevant right?",
                 (114, 415), load_font(25), white, 900, 8)
    image.convert("RGB").save(path, quality=94)


def make_end_slide(path: Path) -> None:
    image = make_background(ASSETS / "scene_01_maritime_entitlement.jpg")
    draw = ImageDraw.Draw(image, "RGBA")
    gold = (234, 185, 111, 255)
    white = (248, 249, 251, 255)
    draw.text((80, 72), "LECTURE 02  /  RECAP", font=load_font(19, True), fill=gold)
    draw.rectangle((80, 210, 87, 505), fill=gold)
    draw_wrapped(draw, "WHO DECIDES?\nOVER WHICH RESOURCE?\nUNDER WHAT LIMITS?",
                 (112, 215), load_font(46, True), white, 1010, 12)
    draw.text((114, 480), "NEXT  →  INTERNATIONAL INSTITUTIONS & COOPERATION", font=load_font(21, True), fill=gold)
    draw.text((80, 588), "References: UNGA Resolutions 1803 (XVII), 3281 (XXIX), and UNCLOS (1982).",
              font=load_font(14), fill=(240, 243, 247, 235))
    image.convert("RGB").save(path, quality=94)


def parse_sections() -> list[dict]:
    text = SCRIPT.read_text(encoding="utf-8")
    blocks = re.split(r"(?=^## \d\d:\d\d)", text, flags=re.M)
    sections: list[dict] = []
    for block in blocks[1:]:
        lines = block.splitlines()
        heading = lines[0].strip()
        match = re.match(r"## \d\d:\d\d.*?—\s*\d+\.\s*(.*)", heading)
        if not match:
            continue
        title = match.group(1).strip()
        concept_match = re.search(r"^\*\*On screen:\*\*\s*(.+)$", block, flags=re.M)
        concept = concept_match.group(1).strip() if concept_match else title.upper()
        spoken_lines = []
        for line in lines[1:]:
            line = line.strip()
            if line.startswith("###"):
                break
            if not line or line.startswith("**") or line.startswith("#"):
                continue
            spoken_lines.append(line)
        spoken = re.sub(r"\s+", " ", " ".join(spoken_lines)).replace("*", "")
        sections.append({
            "chapter": f"{len(sections) + 1:02d}  /  {title.split(':', 1)[0]}",
            "title": title,
            "concept": concept,
            "spoken": spoken,
        })
    if len(sections) != 15:
        raise RuntimeError(f"Expected 15 timed lecture sections, found {len(sections)}")
    for section, scene in zip(sections, SCENES):
        section["scene"] = scene
    return sections


def prepare_slides(sections: list[dict]) -> list[Path]:
    SLIDES.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []
    title_path = SLIDES / "00_title.png"
    make_title_slide(title_path)
    paths.append(title_path)
    for i, section in enumerate(sections, 1):
        path = SLIDES / f"{i:02d}_section.png"
        make_section_slide(path, section, i, len(sections))
        paths.append(path)
    reflection_path = SLIDES / "16_reflection.png"
    make_reflection_slide(reflection_path)
    paths.append(reflection_path)
    end_path = SLIDES / "17_end.png"
    make_end_slide(end_path)
    paths.append(end_path)
    manifest = {
        "resolution": f"{WIDTH}x{HEIGHT}",
        "slides": [
            {"file": p.name, "title": sections[i - 1]["title"] if 1 <= i <= len(sections) else p.stem}
            for i, p in enumerate(paths)
        ],
    }
    (WORK / "slide_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return paths


def run_checked(command: list[str]) -> None:
    print("+", shlex.join(command))
    subprocess.run(command, check=True)


def mp3_duration(path: Path) -> float:
    from mutagen.mp3 import MP3
    return float(MP3(path).info.length)


def write_srt(sections: list[dict], section_durations: list[float], pause_after: int) -> None:
    def stamp(seconds: float) -> str:
        ms = max(0, round(seconds * 1000))
        h, ms = divmod(ms, 3_600_000)
        m, ms = divmod(ms, 60_000)
        s, ms = divmod(ms, 1000)
        return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"

    entries = []
    cursor = float(TITLE_SECONDS)
    for idx, (section, duration) in enumerate(zip(sections, section_durations), 1):
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", section["spoken"]) if s.strip()]
        weights = [max(1, len(s)) for s in sentences]
        total = sum(weights) or 1
        local = cursor
        for sentence, weight in zip(sentences, weights):
            part = duration * weight / total
            entries.append((local, local + part, sentence))
            local += part
        cursor += duration
        if idx == pause_after:
            cursor += REFLECTION_SECONDS
    out = []
    for number, (start, end, sentence) in enumerate(entries, 1):
        out.extend([str(number), f"{stamp(start)} --> {stamp(end)}", sentence, ""])
    (ROOT / "lecture_02_sovereignty_jurisdiction.srt").write_text("\n".join(out), encoding="utf-8")


def render_full(sections: list[dict], slides: list[Path]) -> None:
    from mutagen.mp4 import MP4
    ffmpeg = __import__("imageio_ffmpeg").get_ffmpeg_exe()
    audio_parts = sorted(AUDIO_WORK.glob("narration_*.mp3"))
    text_parts = sorted(AUDIO_WORK.glob("chunk_*.txt"))
    if len(audio_parts) != len(text_parts):
        raise RuntimeError(f"Audio/text mismatch: {len(audio_parts)} rendered clips vs {len(text_parts)} prepared chunks")
    if len(audio_parts) != 20:
        raise RuntimeError(f"Narration is incomplete: found {len(audio_parts)} of 20 clips")
    WORK.mkdir(parents=True, exist_ok=True)
    concat_list = WORK / "audio_concat.txt"
    concat_list.write_text("".join(f"file '{p.resolve().as_posix()}'\n" for p in audio_parts), encoding="utf-8")
    raw_audio = WORK / "narration_raw.m4a"
    run_checked([ffmpeg, "-y", "-f", "concat", "-safe", "0", "-i", str(concat_list), "-vn",
                 "-c:a", "aac", "-b:a", "96k", "-ar", "48000", str(raw_audio)])
    raw_duration = float(MP4(raw_audio).info.length)
    speed = raw_duration / NARRATION_SECONDS
    if not 0.92 <= speed <= 1.18:
        print(f"Warning: fitting narration to 30:00 requires atempo={speed:.3f}; check timing before accepting.")
    # The mild tempo adjustment accounts for synthesized narration varying by voice and prosody.
    speech = WORK / "narration_fitted.m4a"
    run_checked([ffmpeg, "-y", "-i", str(raw_audio), "-filter:a", f"atempo={speed:.6f}",
                 "-c:a", "aac", "-b:a", "96k", "-ar", "48000", str(speech)])

    char_counts = [max(1, len(s["spoken"])) for s in sections]
    total_chars = sum(char_counts)
    section_durations = [NARRATION_SECONDS * n / total_chars for n in char_counts]
    write_srt(sections, section_durations, pause_after=7)

    # The composed video timeline is: title card, first narration half, reflection pause,
    # remaining narration, then a quiet end card. The mid-point is section 7's end.
    split_at = sum(section_durations[:7])
    audio_input_index = len(slides)
    filter_parts = [
        f"[{audio_input_index}:a]asplit=2[a_first_src][a_second_src]",
        f"[a_first_src]atrim=duration={split_at:.6f},asetpts=PTS-STARTPTS[a_first]",
        f"[a_second_src]atrim=start={split_at:.6f},asetpts=PTS-STARTPTS[a_second]",
        f"anullsrc=r=48000:cl=stereo,atrim=duration={TITLE_SECONDS},asetpts=PTS-STARTPTS[silence_intro]",
        f"anullsrc=r=48000:cl=stereo,atrim=duration={REFLECTION_SECONDS},asetpts=PTS-STARTPTS[silence_reflection]",
        f"anullsrc=r=48000:cl=stereo,atrim=duration={END_SECONDS},asetpts=PTS-STARTPTS[silence_end]",
        "[silence_intro][a_first][silence_reflection][a_second][silence_end]concat=n=5:v=0:a=1[aout]",
    ]
    filters = []
    video_input_count = len(slides)
    for idx, (slide, duration) in enumerate(zip(slides, [TITLE_SECONDS] + section_durations + [REFLECTION_SECONDS, END_SECONDS])):
        frames = max(1, int(round(duration * FPS)))
        filters.append(
            f"[{idx}:v]zoompan=z='min(1+on*0.000009,1.035)':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={WIDTH}x{HEIGHT}:fps={FPS},"
            f"trim=duration={duration:.6f},setpts=PTS-STARTPTS,setsar=1[v{idx}]"
        )
    concat_video = "".join(f"[v{i}]" for i in range(video_input_count))
    filters.append(f"{concat_video}concat=n={video_input_count}:v=1:a=0,format=yuv420p[vout]")
    filter_complex = ";".join(filters + filter_parts)

    command = [ffmpeg, "-y"]
    durations = [TITLE_SECONDS] + section_durations + [REFLECTION_SECONDS, END_SECONDS]
    for slide, duration in zip(slides, durations):
        command.extend(["-loop", "1", "-framerate", str(FPS), "-t", f"{duration:.6f}", "-i", str(slide)])
    command.extend(["-i", str(speech), "-filter_complex", filter_complex,
                    "-map", "[vout]", "-map", "[aout]",
                    "-c:v", "libx264", "-preset", "fast", "-b:v", "150k", "-maxrate", "170k",
                    "-bufsize", "340k", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "40k", "-ac", "1", "-ar", "48000", "-t", str(TARGET_SECONDS),
                    "-movflags", "+faststart", str(OUTPUT)])
    run_checked(command)
    size = OUTPUT.stat().st_size
    if size > MAX_OUTPUT_BYTES:
        OUTPUT.unlink(missing_ok=True)
        raise RuntimeError(f"Export exceeded the 95 MB video cap: {size} bytes; oversized output was removed.")
    print(f"Finished: {OUTPUT} ({size / 1_000_000:.1f} MB; below the 95 MB cap)")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--slides-only", action="store_true", help="Create the visual presentation cards without rendering audio/video")
    args = parser.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    sections = parse_sections()
    slides = prepare_slides(sections)
    if args.slides_only:
        print(f"Prepared {len(slides)} slide cards in {SLIDES}")
        return
    render_full(sections, slides)


if __name__ == "__main__":
    main()
