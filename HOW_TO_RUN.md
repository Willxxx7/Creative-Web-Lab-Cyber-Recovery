# Cyber Recovery V5
Training simulation only. No real system changes.
## Windows
Clone into ~/Development, then run:
```powershell
cd "$HOME\Development"
git clone https://github.com/Willxxx7/Creative-Web-Lab-Cyber-Recovery.git
cd Creative-Web-Lab-Cyber-Recovery
powershell -ExecutionPolicy Bypass -File .\build.ps1
Invoke-Item .\output\CreativeWebLab_Complete.mp4
```
Requires Python, FFmpeg and FFprobe on PATH. The existing 30-second cinematic is read from ~/NatronCyberLab/CinematicV4 by default. It is not modified. The first half remains silent; the recovery has original synthesised audio. If the earlier video is missing, open output/RecoveryV5.mp4 instead.
For a quick still preview, install requirements and run python generate_recovery.py --preview. For tests run python -m unittest discover -s tests.
Optional Natron: run natron_setup.py in the Script Editor after generating frames, adjusting root if cloned elsewhere. The script connects a reader and writer; add effects manually. The default build uses Pillow and FFmpeg, not Natron rendering.
