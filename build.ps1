param([string]$Previous = "$HOME\NatronCyberLab\CinematicV4\CreativeWebLab_Cinematic.mp4")
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
function Check { if ($LASTEXITCODE -ne 0) { throw "External command failed: $LASTEXITCODE" } }
python -m pip install -r requirements.txt
Check
python generate_recovery.py
Check
python generate_audio.py
Check
ffmpeg -y -framerate 24 -start_number 1 -i "output/frames/source.%04d.png" -i "output/recovery.wav" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart -shortest "output/RecoveryV5.mp4"
Check
if (Test-Path $Previous) {
    ffmpeg -y -i $Previous -i "output/RecoveryV5.mp4" -f lavfi -t 30 -i "anullsrc=r=24000:cl=mono" -filter_complex "[0:v][2:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -movflags +faststart "output/CreativeWebLab_Complete.mp4"
    Check
    ffprobe -v error -show_entries format=duration -of default=noprint_wrappers=1 "output/CreativeWebLab_Complete.mp4"
    Check
} else { Write-Warning "Previous video not found; standalone recovery created." }
