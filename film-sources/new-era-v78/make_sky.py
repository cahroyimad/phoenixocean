"""Original cinematic 'enigmatic sky' closing cue for the New Era film.
Starts at 57.5 s in the film and runs to 70 s (12.5 s). 48 kHz stereo -> sky.wav
Film timing it is built around (relative to the cue start):
  1.55  logo appears  -> riser lands on a deep impact
  2.90  "Phoenix Ocean."            (quiet narrator, ~1 s)
  6.40  "Engineering the future."   (quiet narrator, ~1.2 s)
  7.7 - 12.5  final musical pause, fade with the picture
"""
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
DUR = 12.5
n = int(SR * DUR)
t = np.arange(n) / SR
rng = np.random.default_rng(2026)
IMPACT, V1, V2 = 1.55, 2.9, 6.4

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def seg(s0, s1): return slice(max(0, int(s0 * SR)), min(n, int(s1 * SR)))
def saw_ph(ph, k=14): return sum(((-1) ** (j + 1)) * np.sin(j * ph) / j for j in range(1, k + 1))
def env_ar(tt, a, r, total):
    return np.clip(tt / a, 0, 1) * np.clip((total - tt) / r, 0, 1)
def tv_lp(x, f_curve, block=1024):
    """time-varying low-pass (block-wise)"""
    y = np.zeros_like(x)
    for i in range(0, len(x), block):
        fc = float(np.clip(f_curve[min(i, len(f_curve) - 1)], 40, SR / 2 - 100))
        y[i:i + block] = lp(x[max(0, i - 4096):i + block], fc)[-len(x[i:i + block]):]
    return y

dryL = np.zeros(n); dryR = np.zeros(n)     # close sounds
wetL = np.zeros(n); wetR = np.zeros(n)     # sent to the big sky reverb
def put(buf_l, buf_r, s, sig, pl=1.0, pr=1.0):
    a = int(s * SR); b = min(n, a + len(sig))
    if a < n and b > a:
        buf_l[a:b] += sig[:b - a] * pl; buf_r[a:b] += sig[:b - a] * pr

# ---- 1) Riser into the impact (noise sweep + rising tone)
sl = seg(0, IMPACT); tt = t[sl]; d = IMPACT
prog = (tt / d) ** 2.2
noise = rng.standard_normal(len(tt))
sweep = tv_lp(noise, 300 + 7000 * prog) - lp(noise, 150)
tone_ph = 2 * np.pi * np.cumsum(hz(50) * (1 + 1.0 * prog)) / SR
riser = 0.35 * sweep * prog + 0.12 * np.sin(tone_ph) * prog
riser *= np.clip((d - tt) / 0.04, 0, 1)
dryL[sl] += riser * 0.9; dryR[sl] += riser * 1.0
wetL[sl] += riser * 0.6; wetR[sl] += riser * 0.6

# ---- 2) Impact: sub boom + 'braam' + air burst
it = np.arange(int(4.0 * SR)) / SR
boom = np.sin(2 * np.pi * np.cumsum(32 + 38 * np.exp(-it / 0.12)) / SR) * np.exp(-it / 1.3)
boom = 0.9 * boom * np.clip(it / 0.004, 0, 1)
put(dryL, dryR, IMPACT, boom)
bt = np.arange(int(3.5 * SR)) / SR
braam = np.zeros_like(bt)
for m, det in ((26, 0.997), (26, 1.004), (38, 0.998), (38, 1.003), (45, 1.0)):
    braam += saw_ph(2 * np.pi * hz(m) * det * bt)
braam = tv_lp(braam, 120 + 1800 * np.exp(-bt / 0.35)) * np.exp(-bt / 1.1) * np.clip(bt / 0.01, 0, 1)
put(dryL, dryR, IMPACT, 0.16 * braam, 1.0, 0.9)
put(wetL, wetR, IMPACT, 0.20 * braam)
burst = hp(rng.standard_normal(int(1.5 * SR)), 1500) * np.exp(-np.arange(int(1.5 * SR)) / SR / 0.25)
put(wetL, wetR, IMPACT, 0.20 * burst, 1.0, 0.8)

# Soft second accent under "Engineering the future": low boom + reverse swell into it
put(dryL, dryR, V2 - 0.02, 0.35 * boom[: int(3 * SR)])
rs_len = int(1.6 * SR); rt = np.arange(rs_len) / SR
rev_sw = hp(rng.standard_normal(rs_len), 800) * (rt / rt[-1]) ** 3
put(wetL, wetR, V2 - 1.6, 0.10 * rev_sw)

# ---- 3) Sky pad: wide, detuned, shimmering, slowly changing chords (D minor world)
chords = [(IMPACT, 4.6, (62, 69, 74, 76, 77)),      # Dm(add9) high
          (4.2, 7.9, (58, 65, 70, 74, 77)),         # Bbmaj7 colour
          (7.5, 10.2, (60, 67, 72, 74, 79)),        # Csus2 lift
          (9.8, DUR, (62, 69, 74, 76, 81))]         # Dm(add9) wide, resolves
padL = np.zeros(n); padR = np.zeros(n)
for s0, s1, notes in chords:
    sl = seg(s0, s1); tt = t[sl] - s0; tot = s1 - s0
    e = env_ar(tt, 0.9 if s0 > IMPACT else 0.25, 0.9 if s1 < DUR else 0.01, tot)
    for m in notes:
        for det, side in ((0.996, 'L'), (1.004, 'R'), (1.0, 'C')):
            ph = 2 * np.pi * hz(m) * det * tt + rng.uniform(0, 6)
            v = saw_ph(ph, 8) * 0.5 + np.sin(ph) * 0.5
            v += 0.18 * np.sin(2 * ph + 1.0)            # shimmer (octave above)
            if side == 'L': padL[sl] += v * e
            elif side == 'R': padR[sl] += v * e
            else: padL[sl] += 0.6 * v * e; padR[sl] += 0.6 * v * e
cut = 900 + 2600 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.09 * t - 1.2))   # slow 'breathing' filter
padL = tv_lp(padL, cut); padR = tv_lp(padR, cut)
pad_amp = 0.022 * (1 + 0.15 * np.sin(2 * np.pi * 0.23 * t))
dryL += padL * pad_amp * 0.4; dryR += padR * pad_amp * 0.4
wetL += padL * pad_amp; wetR += padR * pad_amp

# ---- 4) Wind across the sky
w = rng.standard_normal((2, n))
wc = 500 + 900 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.07 * t))
windL = tv_lp(hp(w[0], 250), wc); windR = tv_lp(hp(w[1], 250), wc * 1.15)
wenv = np.clip((t - 0.2) / 2.0, 0, 1) * (0.7 + 0.3 * np.sin(2 * np.pi * 0.13 * t + 2))
dryL += 0.05 * windL * wenv; dryR += 0.05 * windR * wenv

# ---- 5) Low male choir 'ooh' (D2 / A2 / D3), swells in the pauses
cs = seg(IMPACT + 0.3, DUR); ct = t[cs] - (IMPACT + 0.3)
choir = np.zeros(len(ct))
for m in (38, 45, 50):
    vib = 1 + 0.005 * np.sin(2 * np.pi * 4.6 * ct + rng.uniform(0, 6))
    choir += saw_ph(2 * np.pi * np.cumsum(hz(m) * vib) / SR, 20)
choir = 1.0 * bp(choir, 250, 420) + 0.5 * bp(choir, 700, 950) + 0.12 * bp(choir, 2300, 2700)
cenv = np.clip(ct / 1.5, 0, 1)
cenv *= 0.55 + 0.45 * np.clip((t[cs] - 7.4) / 1.0, 0, 1)
dryL[cs] += 0.05 * choir * cenv; dryR[cs] += 0.05 * np.roll(choir, 480) * cenv
wetL[cs] += 0.08 * choir * cenv; wetR[cs] += 0.08 * np.roll(choir, 480) * cenv

# ---- 6) Distant chimes / bells (D minor pentatonic), only in the pauses
penta = [74, 77, 79, 81, 84, 86, 89]
for s in list(np.arange(4.1, 6.1, 0.42)) + list(np.arange(7.8, 11.2, 0.5)):
    s += rng.uniform(-0.08, 0.08)
    m = penta[rng.integers(0, len(penta))]
    bt2 = np.arange(int(2.5 * SR)) / SR
    f = hz(m)
    bell = (np.sin(2 * np.pi * f * bt2) + 0.4 * np.sin(2 * np.pi * 2.76 * f * bt2) * np.exp(-bt2 / 0.3)
            + 0.2 * np.sin(2 * np.pi * 5.4 * f * bt2) * np.exp(-bt2 / 0.12))
    bell *= np.exp(-bt2 / 0.9) * np.clip(bt2 / 0.002, 0, 1)
    pan = rng.uniform(0.2, 0.8)
    put(wetL, wetR, s, 0.035 * bell, 2 * (1 - pan), 2 * pan)
    put(dryL, dryR, s, 0.010 * bell, 2 * (1 - pan), 2 * pan)

# ---- 7) Breathy bamboo-style flute with pitch bends, in the pauses
phr = [(3.95, 0.55, 69, -1.0), (4.5, 0.5, 72, -0.5), (5.0, 1.0, 74, -1.0),
       (7.75, 0.6, 77, -1.0), (8.35, 0.55, 76, 0.0), (8.9, 0.7, 74, 0.0), (9.6, 2.0, 69, -2.0)]
for s, d_, m, bend in phr:
    sl = seg(s, s + d_ + 0.5); tt = t[sl] - s
    e = env_ar(tt, 0.12, 0.45, d_ + 0.5)
    semis = bend * np.exp(-tt / 0.18)                         # slide up into the note
    vib = 0.25 * np.sin(2 * np.pi * 5.3 * tt) * np.clip((tt - 0.25) / 0.4, 0, 1)
    f = hz(m) * 2 ** ((semis + vib * 0.1) / 12)
    ph = 2 * np.pi * np.cumsum(f) / SR
    tone = np.sin(ph) + 0.10 * np.sin(2 * ph) + 0.04 * np.sin(3 * ph)
    air = bp(rng.standard_normal(len(tt)), hz(m) * 0.9, hz(m) * 4) * (0.35 + 0.4 * np.exp(-tt / 0.1))
    sig = 0.055 * e * (tone + air)
    dryL[sl] += sig * 0.9; dryR[sl] += sig * 0.7
    wetL[sl] += sig * 0.9; wetR[sl] += sig * 1.1

# ---- 8) Slow heartbeat drums (big, soft, far away)
kt = np.arange(int(0.8 * SR)) / SR
tom = np.sin(2 * np.pi * np.cumsum(55 + 40 * np.exp(-kt / 0.05)) / SR) * np.exp(-kt / 0.35)
tom += 0.15 * lp(rng.standard_normal(len(kt)), 900) * np.exp(-kt / 0.04)
beat = 60 / 68
for i, s in enumerate(np.arange(IMPACT + 4 * beat, DUR - 2.8, beat)):
    g = 0.22 if i % 2 == 0 else 0.13
    put(dryL, dryR, s, g * tom)
    put(wetL, wetR, s, 0.5 * g * tom)

# ---- Big sky reverb (5 s, pre-delay 40 ms, darkening tail)
ir_len = int(5.0 * SR); itr = np.arange(ir_len) / SR
def make_ir():
    x = rng.standard_normal(ir_len) * np.exp(-itr / 1.35)
    x = lp(x, 6500)
    x[: int(0.04 * SR)] = 0
    return x / np.sqrt((x ** 2).sum())
irL, irR = make_ir(), make_ir()
revL = fftconvolve(wetL, irL)[:n]; revR = fftconvolve(wetR, irR)[:n]
L = dryL + 0.9 * revL + 0.25 * wetL
R = dryR + 0.9 * revR + 0.25 * wetR

# Gentle fade in, long fade out with the picture
fade = np.ones(n)
fi, fo = int(0.3 * SR), int(3.0 * SR)
fade[:fi] = np.linspace(0, 1, fi)
fade[-fo:] = np.cos(np.linspace(0, np.pi / 2, fo)) ** 1.5
L = hp(L, 25) * fade; R = hp(R, 25) * fade
st = np.stack([L, R], 1)
st /= np.abs(st).max()
wavfile.write("sky.wav", SR, (st * 0.93 * 32767).astype(np.int16))
print("sky.wav written")
