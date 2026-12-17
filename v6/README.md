# V6 Mission Control
Requires Node.js 20.19+ or 22.12+ (modern LTS recommended).
From repository root in PowerShell:
```powershell
cd v6
npm.cmd install
New-Item -ItemType Directory -Force public
Copy-Item ..\output\CreativeWebLab_Enhanced.mp4 public\cinematic.mp4
npm.cmd run dev -- --port 5176
```
Open http://localhost:5176. The copy is optional; local file selection works too. Click Play cinematic to start with sound (browser autoplay policies apply).
Drag the globe to orbit; scroll to zoom. Manual and automatic recovery are simulated. Export produces JSON evidence. The globe is a geometric network sphere, not a geographically accurate Earth map. WebGL failure leaves controls usable.
Tests: npx.cmd playwright install chromium then npm.cmd test. Production: npm.cmd run build.
V5 and existing video production remain unchanged. V6 uses Three.js, bloom, GSAP, Anime.js, Web Audio and Canvas telemetry.
