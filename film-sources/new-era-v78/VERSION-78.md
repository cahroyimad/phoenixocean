# New Era film — version 78

Live file: `assets/phoenix-ocean-new-era.mp4` (home page top film and /films)
Git tag: `new-era-v78`
Published: 7 Dec 2026
Length: 70 s, 1280x720, 30 fps, H.264 + AAC 192 kbps
SHA-256 (first 16): 8b244c662ab933c3
Original film before v78: `assets/phoenix-ocean-new-era-original.mp4` (64 s, no narrator)

## What v78 contains

Picture
- Original New Era picture up to 63.2 s.
- "A new era has begun." (55.9–59.2 s) redrawn in Inter SemiBold 43 px, colour #F2FAFF, so the
  "a" in "era" and the "h" in "has" are no longer clipped (`fix_text.py`, `newtext.png`).
- Logo end card held for 6 s (63.2–69.2 s) with a slow 2.5 % push-in, then the original fade-out (to 70 s).

Narrator (Piper, voice en_US-ryan-high, length scale 1.08; files in `narration_wav/`)
| Line | File | Starts |
|---|---|---|
| Every great business is built on one thing: decisions you can trust. | 01_intro | 1.0 s |
| Data only has value when it flows. When every system speaks to the others, the truth becomes clear. | 02_data | 8.8 s |
| The best infrastructure is the one nobody notices, because it simply never stops. | 03_cloud | 19.8 s |
| AI is not about replacing people. It's about giving them back time for what matters. | 04_ai | 29.2 s |
| Trust is earned slowly and lost in a moment. Security has to be designed in from day one. | 05_security | 38.2 s |
| Build for the business you will become, and let your numbers guide every next step. | 06_web_analytics | 47.8 s |
| The future belongs to those who prepare for it. | 07_new_era | 56.0 s |
| Phoenix Ocean. | 08_outro_C1 | 60.4 s (−8.8 dB, same level as the music) |
| Engineering the future. | 08_outro_C2 | 63.9 s (−11.5 dB, same level as the music) |
Main lines: high-pass 80 Hz, compressor (−18 dB, 2.5:1), +1 dB.

Sound
- Original sound effects: low-pass 3 kHz, compressed, −4 dB, ducked under the narrator, faded out 57–58 s (silent after 58 s).
- Soft music bed 0–59 s (`make_pad.py`): calm Cmaj9–Am9–Fmaj9–Gsus2 pad with sparse bells, −16 dB, light echo, fades 57.6–59.2 s.
- Closing "enigmatic sky" cue 57.5–70 s (`make_sky.py`), −5 dB: riser into a deep impact at 59.05 s (logo),
  shimmering sky chords (Dm9 → Bbmaj7 → Csus2 → Dm9), wind, low male choir, distant chimes,
  breathy bamboo-style flute, slow 68 bpm heartbeat drums, 5 s reverb; soft second boom at 63.9 s.
  Not ducked under the two closing lines.
- Final limiter at −0.7 dBFS.

## Pauses (the timing Roy approved)
Phoenix Ocean (60.4) → ~2.5 s music → Engineering the future (63.9) → ~5 s music → end (70.0).

## Lebanese version 78

Live file: `assets/phoenix-ocean-new-era-lebanese.mp4` (home page "Lebanese Play" button)
Published: 7 Dec 2026 · 70 s · same picture, music, effects and timing as English v78
Narrator: Roy Imad, recorded on an Infinix Note 50 (M4A, 44.1 kHz), one file per line, same file names.
Built with `build_dub.py`: high-pass 80 Hz, −2 dB at 250 Hz, +2 dB at 3.5 kHz, compressor 2.5:1,
silence trimmed (0.08 s before the first word, 0.30 s after the last), each line set to the English v78 loudness,
then −3.3 dB (lines 1–7) and −4.0 dB (lines 8–9) for mono-to-stereo, voice limiter at −6 dBFS.
Raw voice recordings are kept off this public repo.

| Line | Lebanese speech (s) | Ends at (s) | Must end by (s) |
|---|---|---|---|
| 01_intro | 5.00 | 6.00 | 8.3 |
| 02_data | 6.18 | 14.98 | 19.3 |
| 03_cloud | 6.46 | 26.26 | 28.7 |
| 04_ai | 5.34 | 34.54 | 37.7 |
| 05_security | 5.74 | 43.94 | 47.3 |
| 06_web_analytics | 3.82 | 51.62 | 55.5 |
| 07_new_era | 2.20 | 58.20 | 59.0 |
| 08_outro_C1 | 1.18 | 61.58 | 61.9 |
| 08_outro_C2 | 1.58 | 65.48 | 65.9 |

Loudness vs English v78 (LUFS): lines 1–7 within 0.3 dB; "Phoenix Ocean" −21.0 (EN −21.3); "Engineering the future" −24.3 (EN −24.4); whole film −20.0 (EN −20.0).
