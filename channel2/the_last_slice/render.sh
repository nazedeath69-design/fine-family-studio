#!/bin/bash
# Render "The Last Slice": picture (bean engine) + sound (studio mixer) -> the_last_slice.mp4 (1080x1920, 30 fps)
set -e; cd "$(dirname "$0")"; OUT=${OUT:-out}; mkdir -p $OUT
[ -f music/day_theme.wav ] || python3 ../tools/music.py music   # music is rebuilt, not stored
[ -f words.json ] || /opt/cbx/bin/python ../tools/words.py voice.json words.json   # caption word timings
python3 build.py
python3 ../../skills/fine-family-studio/tools/episode_mix.py cues.json $OUT/mix.wav --sheet $OUT/audio_sheet.md
# measured gain to -14 LUFS (single-pass loudnorm misses on a clip this short)
G=$(ffmpeg -hide_banner -nostats -i $OUT/mix.wav -af ebur128=peak=true -f null - 2>&1 | awk '/I:/{i=$2} END{printf "%.2f", -14 - i}')
echo "mix gain to -14 LUFS: ${G} dB"
rm -rf $OUT/frames; NODE_NO_WARNINGS=1 node ../engine/cap.js timeline.json $OUT/frames
ffmpeg -v error -y -framerate 30 -i $OUT/frames/f_%05d.png -i $OUT/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p \
  -af volume=$(echo "$G + 1.8" | bc)dB,alimiter=limit=0.56:level=0:attack=1:release=30 -ar 48000 -c:a aac -b:a 192k -shortest -movflags +faststart $OUT/the_last_slice.mp4
echo "done: $OUT/the_last_slice.mp4"
