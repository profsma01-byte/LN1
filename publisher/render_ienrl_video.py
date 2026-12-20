#!/usr/bin/env python3
"""Render the IENRL.901 lecture: Piper narration, captions, 4K MP4 and chapters.

Large intermediate layers and WAV files default to /tmp; only the final MP4,
VTT and chapter manifest are written to the repository. Python dependencies:
  pip install piper-tts imageio-ffmpeg Pillow
A standard Piper voice (en_US-lessac-medium.onnx and its .json) is required.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
import time
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / 'assets' / 'ienrl-901'
SCENES = ASSETS / 'scenes.json'
NARRATION = ASSETS / 'narration'
VIDEO = ASSETS / 'video'
DEFAULT_WORK = Path('/tmp/ienrl-video-work')
WORD = re.compile(r"\b[\w]+(?:[’'-][\w]+)*\b", re.UNICODE)
ABBREVIATIONS = ('art.', 'arts.', 'para.', 'paras.', 'edn.', 'eds.', 'e.g.', 'i.e.', 'v.', 'no.', 'u.s.', 'u.k.', 'dr.', 'mr.', 'mrs.', 'ms.', 'prof.', 'inc.', 'ltd.')


def ffmpeg() -> str:
    if value := os.environ.get('FFMPEG'):
        return value
    if value := shutil.which('ffmpeg'):
        return value
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        raise SystemExit('FFmpeg is required: pip install imageio-ffmpeg, or set FFMPEG.')


def ffprobe() -> str:
    if value := os.environ.get('FFPROBE'):
        return value
    return shutil.which('ffprobe') or ''


def run(command: list[str], **kwargs) -> None:
    subprocess.run(command, check=True, **kwargs)


def split_sentences(text: str) -> list[str]:
    text = ' '.join(text.split())
    starts = [0]
    for match in re.finditer(r'(?<=[.!?])\s+(?=[A-Z“"(])', text):
        before = text[max(0, match.start() - 18):match.start()].lower()
        if any(before.endswith(abbr) for abbr in ABBREVIATIONS):
            continue
        starts.append(match.end())
    starts.append(len(text))
    sentences = [text[a:b].strip() for a, b in zip(starts, starts[1:]) if text[a:b].strip()]
    result = []
    for sentence in sentences:
        words = sentence.split()
        if len(words) <= 32:
            result.append(sentence)
            continue
        # Break long legal sentences at natural clause boundaries for readable captions.
        remaining = sentence
        while len(remaining.split()) > 32:
            candidates = list(re.finditer(r'[,;:]\s+', remaining))
            chosen = None
            for candidate in candidates:
                count = len(remaining[:candidate.start()].split())
                if 13 <= count <= 29:
                    chosen = candidate
            if chosen is None:
                chosen = next((candidate for candidate in candidates if len(remaining[:candidate.start()].split()) >= 13), None)
            if chosen is None:
                positions = list(re.finditer(r'\s+', remaining))
                chosen = positions[23] if len(positions) > 23 else None
            if chosen is None:
                break
            end = chosen.start() + 1 if remaining[chosen.start():chosen.start() + 1] in ',;:' else chosen.start()
            result.append(remaining[:end].strip())
            remaining = remaining[chosen.end():].strip()
        if remaining:
            result.append(remaining)
    return result


def vtt_time(seconds: float) -> str:
    milliseconds = max(0, round(seconds * 1000))
    hours, milliseconds = divmod(milliseconds, 3600000)
    minutes, milliseconds = divmod(milliseconds, 60000)
    seconds, milliseconds = divmod(milliseconds, 1000)
    return f'{hours:02}:{minutes:02}:{seconds:02}.{milliseconds:03}'


def ff_time(seconds: float) -> str:
    return vtt_time(seconds).replace('.', '.')


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def make_audio(work: Path, model: Path, selected: set[int] | None = None) -> dict:
    try:
        from piper_tts import PiperVoice, SynthesisConfig
    except ImportError:
        raise SystemExit('Piper is required: pip install piper-tts')
    if not model.is_file() or not Path(str(model) + '.json').is_file():
        raise SystemExit(f'Missing Piper model/config: {model} and {model}.json')
    scenes = json.loads(SCENES.read_text())
    wavdir = work / 'wav'
    wavdir.mkdir(parents=True, exist_ok=True)
    timing_path = work / 'timing.json'
    timing = json.loads(timing_path.read_text()) if timing_path.is_file() else {'voice': 'Piper / Lessac (en_US, medium)', 'model_sha256': '5efe09e69902187827af646e1a6e9d269dee769f9877d17b16b1b46eeaaf019f', 'scenes': []}
    previous = {item['id']: item for item in timing.get('scenes', [])}
    voice = PiperVoice.load(model)
    config = SynthesisConfig(length_scale=1.22, noise_scale=.65, noise_w_scale=.7, sentence_silence=.32)
    for scene in scenes:
        scene_id = scene['id']
        if selected and scene_id not in selected:
            continue
        paragraphs = [part.strip() for part in (NARRATION / f'scene-{scene_id:02}.md').read_text().strip().split('\n\n') if part.strip()]
        sentences = []
        for paragraph_index, paragraph in enumerate(paragraphs):
            sentences.extend({'text': sentence, 'paragraph': paragraph_index} for sentence in split_sentences(paragraph))
        raw = wavdir / f'scene-{scene_id:02}-raw.wav'
        final = wavdir / f'scene-{scene_id:02}.wav'
        if final.exists() and final.stat().st_size > 1000 and scene_id in previous:
            print(f'audio scene {scene_id:02}: cached', flush=True)
            continue
        started = time.monotonic()
        cues = []
        cursor = 0.0
        sample_rate = voice.config.sample_rate
        with wave.open(str(raw), 'wb') as output:
            output.setnchannels(1); output.setsampwidth(2); output.setframerate(sample_rate)
            for index, sentence in enumerate(sentences):
                chunks = list(voice.synthesize(sentence['text'], syn_config=config))
                audio = b''.join(chunk.audio_int16_bytes for chunk in chunks)
                if not audio:
                    raise RuntimeError(f'No audio generated for scene {scene_id}, cue {index}: {sentence["text"]}')
                start = cursor
                output.writeframes(audio)
                cursor += len(audio) / (sample_rate * 2)
                cues.append({'start': start, 'end': cursor, 'text': sentence['text'], 'paragraph': sentence['paragraph']})
                if index + 1 < len(sentences):
                    gap = .62 if sentences[index + 1]['paragraph'] != sentence['paragraph'] else .32
                    output.writeframes(b'\0\0' * round(gap * sample_rate))
                    cursor += gap
        words = sum(len(WORD.findall(paragraph)) for paragraph in paragraphs)
        target = max(45 if scene_id == 1 else 480, round(words / 140 * 60))
        target_speech = target - 1.2
        factor = cursor / target_speech
        if not .80 <= factor <= 1.20:
            print(f'warning: scene {scene_id} speech factor {factor:.3f}; retaining natural pacing', file=sys.stderr)
            factor = 1.0
            target = math.ceil(cursor + 1.2)
        filters = []
        if abs(factor - 1) > .003:
            filters.append(f'atempo={factor:.8f}')
        filters.extend([f'apad=whole_dur={target}', 'atrim=duration=' + str(target)])
        run([ffmpeg(), '-hide_banner', '-loglevel', 'error', '-y', '-i', str(raw), '-af', ','.join(filters), '-ar', str(sample_rate), '-ac', '1', str(final)])
        for cue in cues:
            cue['start'] /= factor
            cue['end'] /= factor
        previous[scene_id] = {'id': scene_id, 'title': scene['title'], 'duration': target, 'raw_speech_seconds': cursor, 'tempo_factor': factor, 'words': words, 'cues': cues, 'audio': str(final)}
        timing['scenes'] = [previous[n] for n in sorted(previous)]
        write_json(timing_path, timing)
        print(f'audio scene {scene_id:02}: {words:,} words, {target}s, {len(cues)} cues, {time.monotonic()-started:.1f}s render', flush=True)
    timing['scenes'] = [previous[n] for n in sorted(previous)]
    if len(timing['scenes']) != len(scenes):
        if selected:
            return timing
        raise SystemExit(f'Only {len(timing["scenes"])} scenes have audio; rerun without --scenes to complete all 16.')
    timing['total_seconds'] = sum(item['duration'] for item in timing['scenes'])
    offset = 0
    for scene in timing['scenes']:
        scene['global_start'] = offset
        offset += scene['duration']
    write_json(timing_path, timing)
    return timing


def captions_and_chapters(timing: dict) -> None:
    VIDEO.mkdir(parents=True, exist_ok=True)
    vtt = ['WEBVTT', '']
    counter = 0
    for scene in timing['scenes']:
        for cue in scene['cues']:
            counter += 1
            start = scene['global_start'] + cue['start']
            end = min(scene['global_start'] + scene['duration'] - .15, scene['global_start'] + cue['end'])
            if scene is timing['scenes'][-1] and cue is scene['cues'][-1]:
                end = scene['global_start'] + scene['duration']
            vtt.extend([str(counter), f'{vtt_time(start)} --> {vtt_time(end)}', cue['text'], ''])
    (VIDEO / 'ienrl-901-captions.vtt').write_text('\n'.join(vtt) + '\n')
    chapters = [';FFMETADATA1', 'title=IENRL.901 — Advanced International Energy and Natural Resources Law', 'artist=TRIUNE BIBLICAL UNIVERSITY GLOBAL EXTENSION, USA', 'comment=16 scenes; 18,906 instructional narration words; synthetic English narration.', '']
    for scene in timing['scenes']:
        start = scene['global_start'] * 1000
        end = (scene['global_start'] + scene['duration']) * 1000
        title = scene['title'].replace('=', '\\=').replace(';', '\\;').replace('#', '\\#')
        chapters.extend(['[CHAPTER]', 'TIMEBASE=1/1000', f'START={start}', f'END={end}', f'title={scene["id"]:02} — {title}', ''])
    (VIDEO / 'ienrl-901-chapters.txt').write_text('\n'.join(chapters) + '\n')
    public = {k: v for k, v in timing.items() if k != 'scenes'}
    public['scenes'] = [{k: v for k, v in scene.items() if k not in ('audio', 'cues')} for scene in timing['scenes']]
    write_json(VIDEO / 'ienrl-901-timing.json', public)


def combine_audio(work: Path, timing: dict) -> Path:
    concat = work / 'audio-concat.txt'
    concat.write_text(''.join(f"file '{Path(scene['audio']).as_posix()}'\n" for scene in timing['scenes']))
    audio = work / 'lecture.m4a'
    if not audio.exists() or audio.stat().st_size < 10000:
        run([ffmpeg(), '-hide_banner', '-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(concat), '-af', 'loudnorm=I=-18:TP=-1.5:LRA=11', '-c:a', 'aac', '-b:a', '40k', '-ar', '44100', '-ac', '1', '-movflags', '+faststart', str(audio)])
    return audio


def load_layer(work: Path, layer: str, scene_id: int, beat: int = 0):
    from PIL import Image
    suffix = f'-beat-{beat + 1:02}' if layer == 'overlay' and beat else ''
    path = work / layer / f'scene-{scene_id:02}{suffix}.png'
    if not path.is_file() and layer == 'overlay' and beat:
        path = work / layer / f'scene-{scene_id:02}.png'
    if not path.is_file():
        raise SystemExit(f'Missing {layer} for scene {scene_id:02}: {path}. Run publisher/export_ienrl_layers.mjs first.')
    return Image.open(path).convert('RGBA' if layer == 'overlay' else 'RGB')


def zoom(base, scene_id: int, timestamp: float):
    from PIL import Image
    width, height = base.size
    phase = 2 * math.pi * timestamp / 80
    scale = 1 + .025 * (.5 - .5 * math.cos(phase))
    crop_width, crop_height = int(width / scale), int(height / scale)
    center_x = .5 + (.012 if scene_id % 2 else -.012) * math.sin(phase)
    center_y = .5 + .008 * math.sin(phase * .5)
    left = max(0, min(width - crop_width, int(width * center_x - crop_width / 2)))
    top = max(0, min(height - crop_height, int(height * center_y - crop_height / 2)))
    return base.crop((left, top, left + crop_width, top + crop_height)).resize((width, height), Image.Resampling.BICUBIC)


def compose(base, overlay, scene_id: int, timestamp: float):
    from PIL import Image
    return Image.alpha_composite(zoom(base, scene_id, timestamp).convert('RGBA'), overlay).convert('RGB')


def make_frames(work: Path, timing: dict, interval: int, transition: float) -> Path:
    from PIL import Image
    frame_dir = work / 'frames'
    frame_dir.mkdir(parents=True, exist_ok=True)
    manifest = work / 'video-concat.txt'
    entries = []
    previous = None
    previous_overlay = None
    previous_scene = None
    previous_end = None
    last_path = None
    scene_metadata = json.loads(SCENES.read_text())
    for scene in timing['scenes']:
        scene_id = scene['id']
        base = load_layer(work, 'base', scene_id)
        overlay = load_layer(work, 'overlay', scene_id)
        overlay_count = max(1, len((scene_metadata[scene_id - 1].get('diagram') or {}).get('items', [])))
        overlays = [load_layer(work, 'overlay', scene_id, beat) for beat in range(overlay_count)]
        start = scene['global_start']
        duration = scene['duration']
        if previous is not None and transition:
            transition_steps = 6
            for step in range(1, transition_steps):
                timestamp = start - transition + transition * step / transition_steps
                alpha = step / transition_steps
                alpha = alpha * alpha * (3 - 2 * alpha)
                path = frame_dir / f'transition-{scene_id:02}-{step:02}.jpg'
                if not path.exists():
                    left = compose(previous, previous_overlay, previous_scene, previous_end)
                    right = compose(base, overlay, scene_id, 0)
                    frame = Image.blend(left, right, alpha)
                    frame.save(path, quality=92, subsampling=0)
                entries.append((timestamp, path))
        last_rendered_local = 0
        for local in range(0, duration, interval):
            if local > 0 and local > duration - transition - .76:
                continue
            last_rendered_local = local
            beat = (local // interval) % len(overlays)
            path = frame_dir / f'scene-{scene_id:02}-{local:04}.jpg'
            if not path.exists():
                compose(base, overlays[beat], scene_id, local).save(path, quality=93, subsampling=0)
            if local and local + .75 < duration - transition:
                previous_local = local - interval
                previous_beat = (previous_local // interval) % len(overlays)
                midpoint = frame_dir / f'scene-{scene_id:02}-{local:04}-mid.jpg'
                if not midpoint.exists():
                    left = compose(base, overlays[previous_beat], scene_id, previous_local)
                    right = compose(base, overlays[beat], scene_id, local)
                    Image.blend(left, right, .5).save(midpoint, quality=93, subsampling=0)
                entries.append((start + local + .375, midpoint))
                entries.append((start + local + .75, path))
            else:
                entries.append((start + local, path))
        previous = base
        previous_overlay = overlays[(last_rendered_local // interval) % len(overlays)]
        previous_scene = scene_id
        previous_end = last_rendered_local
        last_path = frame_dir / f'scene-{scene_id:02}-{duration:04}.jpg'
        if not last_path.exists():
            compose(base, previous_overlay, scene_id, last_rendered_local).save(last_path, quality=93, subsampling=0)
        if scene_id == timing['scenes'][-1]['id']:
            entries.append((start + duration, last_path))
        print(f'frames scene {scene_id:02}: {duration}s, {len(entries)} cumulative keyframes', flush=True)
    entries.sort(key=lambda item: item[0])
    with manifest.open('w') as output:
        for index, (timestamp, path) in enumerate(entries):
            if index + 1 == len(entries):
                output.write(f"file '{path.as_posix()}'\n")
                break
            duration = entries[index + 1][0] - timestamp
            if duration <= 0:
                continue
            output.write(f"file '{path.as_posix()}'\nduration {duration:.6f}\n")
        if last_path:
            output.write(f"file '{last_path.as_posix()}'\n")
    return manifest


def render_video(work: Path, timing: dict, manifest: Path, audio: Path, crf: int, preset: str) -> Path:
    VIDEO.mkdir(parents=True, exist_ok=True)
    output = VIDEO / 'ienrl-901-4k.mp4'
    temporary = work / 'ienrl-901-4k.mp4'
    # With sparse VFR keyframes, B-frame reordering makes MP4 remuxers add an
    # extra edit-list duration. P-frames keep DTS/PTS ordered and chapter muxing
    # preserves the exact 2 h 16 min timeline; the visual content is unchanged.
    chapter_frames = ','.join(str(scene['global_start']) for scene in timing['scenes'])
    # With VFR, a 24-frame GOP is roughly 4–5 minutes. Force each chapter
    # boundary as well so native and web players can seek without decoding the
    # entire preceding lecture. Disable scene-cut auto detection to bound size.
    command = [ffmpeg(), '-hide_banner', '-loglevel', 'warning', '-y', '-f', 'concat', '-safe', '0', '-i', str(manifest), '-i', str(audio), '-f', 'ffmetadata', '-i', str(VIDEO / 'ienrl-901-chapters.txt'), '-i', str(VIDEO / 'ienrl-901-captions.vtt'), '-map', '0:v:0', '-map', '1:a:0', '-map', '3:0', '-map_metadata', '2', '-map_chapters', '-1', '-fps_mode', 'vfr', '-enc_time_base:v', '1:24', '-c:v', 'libx264', '-preset', preset, '-crf', str(crf), '-bf', '0', '-g', '24', '-keyint_min', '1', '-sc_threshold', '0', '-force_key_frames', chapter_frames, '-tune', 'stillimage', '-threads', '2', '-pix_fmt', 'yuv420p', '-c:a', 'copy', '-c:s', 'mov_text', '-metadata:s:s:0', 'language=eng', '-metadata:s:s:0', 'title=English captions', '-metadata:s:a:0', 'language=eng', '-metadata:s:a:0', 'title=English synthetic narration — Piper / Lessac', '-movflags', '+faststart', '-video_track_timescale', '24000', str(temporary)]
    run(command)
    remuxed = work / 'ienrl-901-4k-chapters.mp4'
    run([ffmpeg(), '-hide_banner', '-loglevel', 'error', '-y', '-i', str(temporary), '-f', 'ffmetadata', '-i', str(VIDEO / 'ienrl-901-chapters.txt'), '-map', '0:v:0', '-map', '0:a:0', '-map', '0:s:0', '-map_metadata', '1', '-map_chapters', '1', '-c', 'copy', '-movflags', '+faststart', '-movie_timescale', '1000', str(remuxed)])
    shutil.move(remuxed, output)
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--work', type=Path, default=DEFAULT_WORK)
    parser.add_argument('--model', type=Path, default=Path('/tmp/ienrl-video-model/en_US-lessac-medium.onnx'))
    parser.add_argument('--scenes', type=str, default='')
    parser.add_argument('--audio-only', action='store_true')
    parser.add_argument('--video-only', action='store_true')
    parser.add_argument('--frames-only', action='store_true')
    parser.add_argument('--interval', type=int, default=25)
    parser.add_argument('--transition', type=float, default=.75)
    parser.add_argument('--crf', type=int, default=36)
    parser.add_argument('--preset', default='medium')
    args = parser.parse_args()
    args.work.mkdir(parents=True, exist_ok=True)
    selected = {int(item) for item in args.scenes.split(',') if item.strip()} if args.scenes else None
    if args.video_only or args.frames_only:
        timing = json.loads((args.work / 'timing.json').read_text())
    else:
        timing = make_audio(args.work, args.model, selected)
    if len(timing['scenes']) != 16:
        print(f'Cached {len(timing["scenes"])} of 16 scenes; rerun without --scenes to finish.', flush=True)
        return
    captions_and_chapters(timing)
    if args.frames_only:
        manifest = make_frames(args.work, timing, args.interval, args.transition)
        print(f'Frame manifest: {manifest}', flush=True)
        return
    if args.audio_only:
        combine_audio(args.work, timing)
        return
    audio = combine_audio(args.work, timing)
    manifest = make_frames(args.work, timing, args.interval, args.transition)
    output = render_video(args.work, timing, manifest, audio, args.crf, args.preset)
    print(f'Rendered {output} ({output.stat().st_size / 1024 / 1024:.1f} MiB)', flush=True)


if __name__ == '__main__':
    main()
