"""Build a dubbed New Era v78 voice track from one WAV per line.
Usage: python3 build_dub.py <wav_dir> <out_dir>
Writes <out_dir>/voice_main.wav (lines 1-7) and <out_dir>/voice_close.wav (lines 8-9), 70 s, 48 kHz stereo,
each line trimmed, cleaned, placed at its v78 start time and matched to the v78 loudness."""
import os, re, subprocess, sys
import numpy as np
from scipy.io import wavfile

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
SR = 48000
# file, start (s), target loudness (LUFS) = English v78 measured value, must end by (s)
LINES = [("01_intro", 1.0, -19.2, 8.3), ("02_data", 8.8, -18.9, 19.3), ("03_cloud", 19.8, -19.2, 28.7),
         ("04_ai", 29.2, -18.8, 37.7), ("05_security", 38.2, -18.7, 47.3), ("06_web_analytics", 47.8, -19.1, 55.5),
         ("07_new_era", 56.0, -19.3, 59.0), ("08_outro_C1", 60.4, -22.5, 61.9), ("08_outro_C2", 63.9, -25.8, 65.9)]
PRE, POST = 0.08, 0.30   # seconds kept before the first word / after the last word

def lufs(path):
    o = subprocess.run(["ffmpeg", "-hide_banner", "-i", path, "-af", "ebur128", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", o)[-1])

def speech_bounds(x):
    w = int(0.02 * SR); fr = x[:len(x) // w * w].reshape(-1, w)
    db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9)
    thr = max(np.percentile(db, 10) + 12, -50)
    act = np.where(db > thr)[0]
    return act[0] * 0.02, (act[-1] + 1) * 0.02

main = np.zeros(int(70 * SR)); close = np.zeros(int(70 * SR))
report = []
for name, start, target, must_end in LINES:
    raw = os.path.join(src, name + ".wav")
    clean = os.path.join(out, name + "_clean.wav")
    # voice polish: rumble cut, slight mud cut, presence lift, gentle compression
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-ac", "1", "-ar", str(SR), "-af",
                    "highpass=f=80,equalizer=f=250:t=q:w=1.0:g=-2,equalizer=f=3500:t=q:w=1.2:g=2,"
                    "acompressor=threshold=-20dB:ratio=2.5:attack=8:release=150:makeup=1",
                    "-c:a", "pcm_f32le", clean], check=True)
    sr, x = wavfile.read(clean); x = x.astype(np.float64)
    s, e = speech_bounds(x)
    a, b = max(0, int((s - PRE) * SR)), min(len(x), int((e + POST) * SR))
    seg = x[a:b].copy()
    fi, fo = int(0.01 * SR), int(0.12 * SR)
    seg[:fi] *= np.linspace(0, 1, fi); seg[-fo:] *= np.linspace(1, 0, fo)
    tmp = os.path.join(out, name + "_trim.wav"); wavfile.write(tmp, SR, seg.astype(np.float32))
    g = 10 ** ((target - lufs(tmp)) / 20); seg *= g
    wavfile.write(os.path.join(out, name + "_final.wav"), SR, seg.astype(np.float32))
    pos = int((start - PRE) * SR)
    buf = close if name.startswith("08") else main
    buf[pos:pos + len(seg)] += seg
    speech_end = start + (e - s)
    report.append((name, start, round(e - s, 2), round(speech_end, 2), must_end, speech_end <= must_end,
                   round(20 * np.log10(g), 1)))

for buf, fn in ((main, "voice_main.wav"), (close, "voice_close.wav")):
    st = np.stack([buf, buf], 1)
    wavfile.write(os.path.join(out, fn), SR, st.astype(np.float32))
print("line, starts, speech s, speech ends, must end by, fits, gain dB")
for r in report: print(*r, sep=", ")
print("peak main", 20 * np.log10(np.abs(main).max()), "peak close", 20 * np.log10(np.abs(close).max()))
