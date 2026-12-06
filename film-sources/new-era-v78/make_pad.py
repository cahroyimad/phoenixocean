"""Very soft ambient music bed for the New Era film (64 s, 48 kHz stereo)."""
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR, DUR = 48000, 64.0
n = int(SR * DUR)
t = np.arange(n) / SR
L = np.zeros(n); R = np.zeros(n)

def hz(m):  # MIDI note -> Hz
    return 440.0 * 2 ** ((m - 69) / 12)

# Calm progression, 8 s per chord: Cmaj9 - Am9 - Fmaj9 - Gsus2 (x2)
chords = [[48, 55, 64, 67, 74], [45, 52, 60, 67, 71], [41, 53, 57, 64, 67], [43, 50, 57, 62, 67]] * 2
seg = 8.0
for i, ch in enumerate(chords):
    s0 = i * seg - 2.0          # overlap 2 s each side for smooth crossfades
    s1 = (i + 1) * seg + 2.0
    a, b = max(0, int(s0 * SR)), min(n, int(s1 * SR))
    tt = t[a:b] - s0
    env = np.clip(tt / 3.0, 0, 1) * np.clip((s1 - s0 - tt) / 3.0, 0, 1)
    env = np.sin(env * np.pi / 2) ** 2
    for k, m in enumerate(ch):
        f = hz(m)
        amp = 0.16 if m < 50 else 0.10
        ph = np.random.rand() * 2 * np.pi
        trem = 1 + 0.12 * np.sin(2 * np.pi * (0.11 + 0.03 * k) * tt + ph)
        vl = np.sin(2 * np.pi * f * 0.9985 * tt + ph) + 0.15 * np.sin(4 * np.pi * f * tt)
        vr = np.sin(2 * np.pi * f * 1.0015 * tt + ph * 1.3) + 0.15 * np.sin(4 * np.pi * f * tt + 0.5)
        L[a:b] += amp * env * trem * vl
        R[a:b] += amp * env * trem * vr

# A few sparse, soft bell notes (one every ~4 s) from the chord tones, high octave
rng = np.random.default_rng(7)
for i, ch in enumerate(chords):
    for off in (1.5, 5.5):
        st = i * seg + off + rng.uniform(-0.3, 0.3)
        if st > DUR - 4: continue
        m = ch[rng.integers(2, len(ch))] + 12
        f = hz(m); a = int(st * SR); b = min(n, a + int(4 * SR))
        tt = t[a:b] - st
        env = (1 - np.exp(-tt / 0.01)) * np.exp(-tt / 1.1)
        tone = np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt) * np.exp(-tt / 0.4)
        pan = rng.uniform(0.35, 0.65)
        L[a:b] += 0.07 * env * tone * (1 - pan) * 2
        R[a:b] += 0.07 * env * tone * pan * 2

# Warm it up: gentle low-pass, cut rumble
sos_lp = butter(2, 3200, 'low', fs=SR, output='sos')
sos_hp = butter(2, 70, 'high', fs=SR, output='sos')
L = sosfilt(sos_hp, sosfilt(sos_lp, L)); R = sosfilt(sos_hp, sosfilt(sos_lp, R))

# Fade in 2.5 s, fade out 3 s
fade = np.ones(n)
fi, fo = int(2.5 * SR), int(3 * SR)
fade[:fi] = np.linspace(0, 1, fi) ** 2
fade[-fo:] = np.linspace(1, 0, fo) ** 2
st = np.stack([L * fade, R * fade], 1)
st /= np.abs(st).max()
wavfile.write("pad.wav", SR, (st * 0.9 * 32767).astype(np.int16))
print("pad.wav written")
