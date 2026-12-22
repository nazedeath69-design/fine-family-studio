#!/bin/bash
# Render "Inside a cavity": picture (inside.html) + sound (studio mixer) -> inside_a_cavity.mp4 (2160x3840, 30 fps, 30 s loop)
set -e; cd "$(dirname "$0")"; OUT=${OUT:-out}; mkdir -p $OUT
python3 phonk_theme.py   # music and beats.js are rebuilt, not stored
python3 cues.py
python3 ../../skills/fine-family-studio/tools/episode_mix.py cues.json $OUT/mix.wav --sheet $OUT/audio_sheet.md
python3 cues.py $OUT/mix.wav   # trim the mixer's 14 ms lead-in so the loop joins
G=$(ffmpeg -hide_banner -nostats -i $OUT/mix.wav -af ebur128=peak=true -f null - 2>&1 | awk '/I:/{i=$2} END{printf "%.2f", -14 - i}')
echo "mix gain to -14 LUFS: ${G} dB"
rm -rf $OUT/frames; NODE_NO_WARNINGS=1 node cap.js $OUT/frames
ffmpeg -v error -y -framerate 30 -i $OUT/frames/f_%05d.png -i $OUT/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 15 -preset veryfast -tune animation -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 \
  -af volume=${G}dB,alimiter=limit=0.7:level=0:attack=1:release=30:latency=1 -ar 48000 -c:a aac -b:a 192k -t 30 -movflags +faststart $OUT/inside_a_cavity.mp4
echo "done: $OUT/inside_a_cavity.mp4"
