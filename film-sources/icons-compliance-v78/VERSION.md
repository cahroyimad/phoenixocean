# Icons compliance version78 (locked 2026-12-08)
Approved star display for the Compliance Readiness film. Do not change without Roy's approval.
- Six stars: SOC 2 (shield+check), FedRAMP (capitol dome), ISO 27001 (globe), PCI-DSS (card), HIPAA (heart+pulse), GDPR (ring of 12 stars + lock)
- Each star: glowing halo, 4-point flare, navy disc (rgba 8,30,70,.78) with light-blue ring, white line icon, bold label (Inter 700) + subtitle
- Sky phase 0-4.3 s: wide arc, stars ignite one by one every 0.45 s with a chime; dotted constellation line
- Rise 4.3-6.0 s: move to a top row (x 780..1705, y 150, scale 0.78), subtitles fade
- Active topic: star turns gold (#ffe7a8 ring/icon) and casts a beam to the board
Code: functions icon(), starPos(), compStars() in scene-icons-compliance-v78.html
