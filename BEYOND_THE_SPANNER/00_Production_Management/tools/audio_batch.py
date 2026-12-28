"""Transcode synthesised WAV narration clips in 09_Audio_Lectures to MP3 (lameenc, 128 kbps mono),
measure durations with mutagen, delete WAVs, and report cumulative module progress.
Usage: audio_batch.py [bitrate]   (default 128)"""
import sys, glob, os, wave
import lameenc
from mutagen import File

BITRATE = int(sys.argv[1]) if len(sys.argv) > 1 else 128
D = os.path.join(os.path.dirname(__file__), "..", "..", "09_Audio_Lectures")
D = os.path.normpath(D)

def transcode(f):
    w = wave.open(f); p = w.getparams(); data = w.readframes(p.nframes); w.close()
    enc = lameenc.Encoder(); enc.set_bit_rate(BITRATE); enc.set_in_sample_rate(p.framerate)
    enc.set_channels(p.nchannels); enc.set_quality(2)
    mp3 = enc.encode(data) + enc.flush()
    out = f[:-4] + ".mp3"; open(out, "wb").write(mp3)
    os.remove(f)
    return out

for f in sorted(glob.glob(os.path.join(D, "*.wav"))):
    out = transcode(f)
    a = File(out)
    print(f"{os.path.basename(out):52s} {a.info.length:7.1f}s  {os.path.getsize(out)//1024} KiB")

mp3s = sorted(glob.glob(os.path.join(D, "*.mp3")))
tot_s = sum(File(f).info.length for f in mp3s)
tot_b = sum(os.path.getsize(f) for f in mp3s)
print(f"\nMP3 clips in 09_Audio_Lectures: {len(mp3s)}  total {tot_s:.1f}s ({tot_s/60:.2f} min)  {tot_b/1024/1024:.1f} MB")
