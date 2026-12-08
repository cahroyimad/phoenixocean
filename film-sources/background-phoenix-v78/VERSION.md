# BackgroundPhoenix Version78 (locked 2026-12-08)
The standard moving background for all Phoenix Ocean films. Do not change without Roy's approval.
- Real-time ocean + sky shader (WebGL): background-phoenix-v78.html, render(t) draws frame at time t
- Ocean: 26 directional deep-water waves (w = sqrt(g k)) with sharpened crests, fine ripples, Fresnel sky reflection,
  moon specular path, light foam near camera, horizon haze; camera at 2.6 m drifting forward 0.6 m/s
- Sky: blue-hour gradient (zenith #030B21 -> horizon #5C8FCC), moon at (-0.15, 0.156, 1) ~ screen x 700, y 420,
  drifting fbm clouds, faint twinkling stars
- Horizon at y = 690 of 1080 (all overlays — stars, logo, tutor, board — are laid out to this)
- Output 1920x1080, 30 fps; render any length: python3 render2.py background-phoenix-v78.html outdir full SECONDS
  (about 2–3 s per frame on this machine), then encode with ffmpeg -framerate 30 ... -crf 18
- Ambience: ocean.wav (soft swell + wash)
- Pairs with: ../icons-compliance-v78 (Icons compliance version78) and ../brandinglogo-v78 (Display Video BrandingLogo version 78)
- Preview: "BackgroundPhoenix Version78 - preview.mp4" (15 s; light copy for the repo)
