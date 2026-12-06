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
