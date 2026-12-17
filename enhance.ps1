$ErrorActionPreference="Stop"
Set-Location $PSScriptRoot
if (!(Test-Path "output/CreativeWebLab_Complete.mp4")) { throw "Run build.ps1 first." }
python generate_cinematic_audio.py
if ($LASTEXITCODE -ne 0) { throw "Audio generation failed" }
ffmpeg -y -i "output/CreativeWebLab_Complete.mp4" -i "output/cinematic.wav" -filter_complex "[0:v]split[a][b];[b]gblur=sigma=8[glow];[a][glow]blend=all_mode=screen:all_opacity=0.16,eq=contrast=1.04:saturation=1.08[v]" -map "[v]" -map 1:a -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart "output/CreativeWebLab_Enhanced.mp4"
if ($LASTEXITCODE -ne 0) { throw "Enhanced encoding failed" }
