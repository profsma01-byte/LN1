#!/usr/bin/env python3
"""Verify the IENRL.901 4K MP4, captions, chapters and narration counts."""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets' / 'ienrl-901'
VIDEO = ASSETS / 'video' / 'ienrl-901-4k.mp4'
VTT = ASSETS / 'video' / 'ienrl-901-captions.vtt'
WORD = re.compile(r"\b[\w]+(?:[’'-][\w]+)*\b", re.UNICODE)


def main() -> None:
    if not VIDEO.is_file():
        raise SystemExit(f'Missing MP4: {VIDEO}')
    probe = os.environ.get('FFPROBE') or shutil.which('ffprobe')
    if not probe:
        raise SystemExit('ffprobe is required; set FFPROBE or install it.')
    result = subprocess.run([probe, '-v', 'error', '-show_entries', 'format=duration,size:stream=index,codec_type,codec_name,codec_tag_string,width,height,duration:stream_tags=language:chapter=start_time,end_time:chapter_tags=title', '-of', 'json', str(VIDEO)], check=True, capture_output=True, text=True)
    if result.stderr.strip():
        raise SystemExit(f'ffprobe reported a container error: {result.stderr.strip()}')
    metadata = json.loads(result.stdout)
    streams = metadata.get('streams', [])
    video = next(stream for stream in streams if stream.get('codec_type') == 'video')
    audio = next(stream for stream in streams if stream.get('codec_type') == 'audio')
    subtitles = next(stream for stream in streams if stream.get('codec_type') == 'subtitle')
    chapters = metadata.get('chapters', [])
    if (video.get('width'), video.get('height')) != (3840, 2160):
        raise SystemExit(f'Wrong video dimensions: {video}')
    if video.get('codec_name') != 'h264' or audio.get('codec_name') != 'aac' or subtitles.get('codec_name') != 'mov_text':
        raise SystemExit(f'Unexpected codecs: {video}, {audio}, {subtitles}')
    if not any(stream.get('codec_type') == 'data' and stream.get('codec_tag_string') == 'text' for stream in streams):
        raise SystemExit('The referenced QT chapter text track is missing.')
    if subtitles.get('tags', {}).get('language') != 'eng':
        raise SystemExit('The embedded captions are not marked as English.')
    if len(chapters) != 16:
        raise SystemExit(f'Expected 16 chapters; found {len(chapters)}')
    timing = json.loads((ASSETS / 'video' / 'ienrl-901-timing.json').read_text())
    for scene, chapter in zip(timing['scenes'], chapters):
        if float(chapter['start_time']) != scene['global_start'] or float(chapter['end_time']) != scene['global_start'] + scene['duration'] or chapter.get('tags', {}).get('title') != f'{scene["id"]:02} — {scene["title"]}':
            raise SystemExit(f'Chapter {scene["id"]} does not match the timing manifest: {chapter}')
    for stream in [metadata['format'], video, audio, subtitles]:
        if not (8160 <= float(stream['duration']) <= 8162):
            raise SystemExit(f'Unexpected duration: {stream}')
    packets = subprocess.run([probe, '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'packet=pts_time,flags', '-of', 'json', str(VIDEO)], check=True, capture_output=True, text=True)
    if packets.stderr.strip():
        raise SystemExit(f'ffprobe reported a packet error: {packets.stderr.strip()}')
    keyframes = [float(packet['pts_time']) for packet in json.loads(packets.stdout).get('packets', []) if 'K' in packet.get('flags', '')]
    for scene in timing['scenes']:
        if not any(abs(keyframe - scene['global_start']) < .1 for keyframe in keyframes):
            raise SystemExit(f'No seekable keyframe at chapter {scene["id"]}: {scene["global_start"]}')
    narration = ' '.join((ASSETS / 'narration' / f'scene-{i:02}.md').read_text() for i in range(1, 17))
    lines = VTT.read_text().splitlines()
    cue_lines = [line for line in lines if line and line != 'WEBVTT' and '-->' not in line and not line.isdigit()]
    captions = '\n'.join(cue_lines)
    if WORD.findall(narration) != WORD.findall(captions):
        raise SystemExit('Caption words do not match the narration in order.')
    cue_timestamps = [line for line in lines if '-->' in line]
    if len(cue_timestamps) != 1218 or cue_timestamps[-1].split(' --> ')[1] != '02:16:01.000':
        raise SystemExit(f'Unexpected caption cue count or final timestamp: {len(cue_timestamps)}, {cue_timestamps[-1:]}')
    qa = json.loads((ASSETS / 'qa.json').read_text())
    if qa['instructional_words'] < 18000 or not all(item['minimum_met'] for item in qa['scene_word_counts']):
        raise SystemExit('Narration minimums failed.')
    print(f'PASS: 3840×2160 H.264, AAC audio, English captions, 16 chapters, {len(WORD.findall(narration)):,} caption words, {metadata["format"]["duration"]} seconds, {int(metadata["format"]["size"]):,} bytes.')


if __name__ == '__main__':
    main()
