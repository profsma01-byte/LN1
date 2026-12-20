#!/usr/bin/env python3
"""Build the IENRL.901 lecture data, Markdown script and QA report (stdlib only)."""
from __future__ import annotations

import json
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets" / "ienrl-901"
SCENES = ASSETS / "scenes.json"
REFERENCES = ASSETS / "references.json"
NARRATION = ASSETS / "narration"
DATA = ASSETS / "lecture-data.js"
QA = ASSETS / "qa.json"
SCRIPT = ROOT / "markdown-files" / "IENRL.901-Advanced-International-Energy-and-Natural-Resources-Law-Lecture.md"
WORD = re.compile(r"\b[\w]+(?:[’'-][\w]+)*\b", re.UNICODE)


def words(text: str) -> int:
    return len(WORD.findall(text))


def jpeg_size(path: Path) -> tuple[int, int] | None:
    with path.open("rb") as file:
        if file.read(2) != b"\xff\xd8":
            return None
        while True:
            marker = file.read(1)
            if not marker:
                return None
            if marker != b"\xff":
                continue
            while marker == b"\xff":
                marker = file.read(1)
            if not marker or marker in (b"\x00", b"\xd8", b"\xd9"):
                continue
            if marker in (b"\xda", b"\xd0", b"\xd1", b"\xd2", b"\xd3", b"\xd4", b"\xd5", b"\xd6", b"\xd7"):
                continue
            length_bytes = file.read(2)
            if len(length_bytes) != 2:
                return None
            length = struct.unpack(">H", length_bytes)[0]
            data = file.read(length - 2)
            if marker in (b"\xc0", b"\xc1", b"\xc2", b"\xc3", b"\xc5", b"\xc6", b"\xc7", b"\xc9", b"\xca", b"\xcb", b"\xcd", b"\xce", b"\xcf") and len(data) >= 5:
                height, width = struct.unpack(">HH", data[1:5])
                return width, height


def duration(seconds: int) -> str:
    minutes, remainder = divmod(seconds, 60)
    return f"{minutes}:{remainder:02}"


def main() -> None:
    scenes = json.loads(SCENES.read_text())
    references = json.loads(REFERENCES.read_text())
    if len(scenes) != 16 or [s["id"] for s in scenes] != list(range(1, 17)):
        raise SystemExit("Expected exactly 16 ordered scenes (01–16).")
    for scene in scenes:
        path = NARRATION / f"scene-{scene['id']:02}.md"
        narration = path.read_text().strip()
        if not narration:
            raise SystemExit(f"Missing narration for scene {scene['id']:02}.")
        scene["narration"] = narration
        scene["paragraphs"] = [part.strip() for part in narration.split("\n\n") if part.strip()]
        scene["word_count"] = words(narration)
        scene["duration_seconds"] = max(45 if scene["id"] == 1 else 480, round(scene["word_count"] / 140 * 60))
        scene["duration"] = duration(scene["duration_seconds"])
        image = ROOT / scene["image"]
        if not image.is_file():
            raise SystemExit(f"Missing image: {image}")
        scene["image_dimensions"] = jpeg_size(image)
        if scene["image_dimensions"] != (3840, 2160):
            raise SystemExit(f"Expected 3840 × 2160: {image} ({scene['image_dimensions']})")
        still = ASSETS / "stills" / f"scene-{scene['id']:02}.jpg"
        scene["still_image"] = f"assets/ienrl-901/stills/scene-{scene['id']:02}.jpg"
        scene["still_dimensions"] = jpeg_size(still) if still.is_file() else None
        if still.is_file() and scene["still_dimensions"] != (3840, 2160):
            raise SystemExit(f"Expected 3840 × 2160: {still} ({scene['still_dimensions']})")
        if scene["id"] > 1 and scene["word_count"] < 1200:
            raise SystemExit(f"Scene {scene['id']:02} has only {scene['word_count']} words (minimum 1200).")
        if not scene.get("visual_prompt") or not scene.get("onScreen") or not scene.get("animation") or not scene.get("transition"):
            raise SystemExit(f"Incomplete production fields in scene {scene['id']:02}.")
    instructional = sum(s["word_count"] for s in scenes if s["id"] > 1)
    if instructional < 18000:
        raise SystemExit(f"Instructional narration is only {instructional} words (minimum 18000).")
    total = sum(s["word_count"] for s in scenes)
    seconds = sum(s["duration_seconds"] for s in scenes)
    video = ASSETS / "video" / "ienrl-901-4k.mp4"
    captions = ASSETS / "video" / "ienrl-901-captions.vtt"
    chapters = ASSETS / "video" / "ienrl-901-chapters.txt"
    data = {"title": "Advanced International Energy and Natural Resources Law", "code": "IENRL.901", "programme": "PhD in International Energy and Natural Resources Law (IENRL)", "footer": "TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA", "pace_wpm": 140, "total_words": total, "instructional_words": instructional, "total_seconds": seconds, "video": "assets/ienrl-901/video/ienrl-901-4k.mp4" if video.is_file() else None, "video_size_bytes": video.stat().st_size if video.is_file() else None, "captions": "assets/ienrl-901/video/ienrl-901-captions.vtt" if captions.is_file() else None, "chapters": "assets/ienrl-901/video/ienrl-901-chapters.txt" if chapters.is_file() else None, "scenes": scenes, "references": references}
    DATA.write_text("window.IENRL_LECTURE = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")
    qa = {"course":"IENRL.901", "scene_count":len(scenes), "instructional_scene_count":len(scenes)-1, "cover_words":scenes[0]["word_count"], "instructional_words":instructional, "total_words":total, "minimum_instructional_words_per_scene":1200, "minimum_instructional_words_total":18000, "word_count_method":"Unicode word tokens; hyphenated and apostrophised words count as one; headings and production notes excluded", "estimated_duration_seconds":seconds, "estimated_duration":duration(seconds), "pace_wpm":140, "image_resolution":[3840,2160], "all_scene_images_present":True, "all_scene_images_4k":True, "all_scene_stills_present":all(s["still_dimensions"] is not None for s in scenes), "all_scene_stills_4k":all(s["still_dimensions"] == (3840,2160) for s in scenes), "video_present":video.is_file(), "video_size_bytes":video.stat().st_size if video.is_file() else None, "captions_present":captions.is_file(), "chapters_present":chapters.is_file(), "all_scene_prompts_present":True, "footer":"TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA",  "scene_word_counts":[{"scene":s["id"],"title":s["title"],"words":s["word_count"],"minimum_met":s["id"]==1 or s["word_count"]>=1200,"duration":s["duration"]} for s in scenes]}
    QA.write_text(json.dumps(qa, ensure_ascii=False, indent=2) + "\n")
    lines = ["# IENRL.901 — Advanced International Energy and Natural Resources Law", "", "PhD in International Energy and Natural Resources Law (IENRL)", "", "Author credit: TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA", "", f"16 scenes (1 cover + 15 instructional); {instructional:,} instructional narration words; {total:,} words including cover. Estimated narration time at 140 words per minute: {duration(seconds)}. The cover is excluded from the instructional minimum.", "", "The scene images are 3840 × 2160 (16:9). The generated and sourced base images were resized to that output canvas; sourced images are credited below and in the deck. The deck provides browser narration. The [narrated video player](../video.html) and rendered [4K MP4](../assets/ienrl-901/video/ienrl-901-4k.mp4), when present, include synthetic English narration and English captions; separate [captions](../assets/ienrl-901/video/ienrl-901-captions.vtt), [chapter markers](../assets/ienrl-901/video/ienrl-901-chapters.txt) and [timing manifest](../assets/ienrl-901/video/ienrl-901-timing.json) are also provided.", "", "---", ""]
    for scene in scenes:
        lines.extend([f"## Scene {scene['id']:02} — {scene['title']}", "", f"- **Estimated duration:** {scene['duration']}", f"- **Narration words:** {scene['word_count']}", f"- **Image:** [{Path(scene['image']).name}](../{scene['image']})", "", "### Visual generation prompt", "", scene["visual_prompt"], "", "### On-screen text", ""])
        lines.extend(f"- {text}" for text in scene["onScreen"])
        if scene.get("diagram"):
            diagram = scene["diagram"]
            lines.extend(["", "### Diagram / illustration", "", diagram["label"], ""])
            lines.extend(f"- **{item['title']}** — {item['text']}" for item in diagram["items"])
        lines.extend(["", "### Animation choreography", "", scene["animation"], "", "### Transition", "", scene["transition"], "", "### Spoken narration", "", scene["narration"], ""])
        if scene.get("sources"):
            lines.extend(["### Scene sources", ""])
            lines.extend(f"- {source}" for source in scene["sources"])
            lines.append("")
        source = scene["image_source"]
        credit = source["credit"]
        if source.get("url"):
            credit += f" — [{source['license']}]({source['license_url']}); [source]({source['url']})"
        if source.get("changes"):
            credit += f". {source['changes']}"
        lines.extend(["### Image credit", "", credit, "", "---", ""])
    lines.extend(["## References", ""])
    for ref in references:
        lines.append(f"- [{ref['title']}]({ref['url']})")
    SCRIPT.write_text("\n".join(lines) + "\n")
    print(f"Built {len(scenes)} scenes; {instructional:,} instructional words; {total:,} including cover; {duration(seconds)} estimated.")


if __name__ == "__main__":
    main()
