#!/bin/bash
# Render "Inside the Keyboard" -> inside_the_keyboard.mp4 (2160x3840, 30 fps, 30 s loop). AUDIO=1: stop after the sound, final.wav
set -e; cd "$(dirname "$0")"; OUT=${OUT:-out}; mkdir -p $OUT/stems
python3 sound.py
python3 ../../../skills/fine-family-studio/tools/episode_mix.py cues.json $OUT/mix.wav --sheet $OUT/audio_sheet.md --stems $OUT/stems
python3 sound.py $OUT/mix.wav   # warm start for the loop
python3 ../cues.py $OUT/mix.wav   # trim the mixer's lead-in so the loop joins
G=$(ffmpeg -hide_banner -nostats -i $OUT/mix.wav -af ebur128=peak=true -f null - 2>&1 | awk '/I:/{i=$2} END{printf "%.2f", -14 - i}')
AF=volume=${G}dB,alimiter=limit=0.7:level=0:attack=1:release=30:latency=1   # latency=1: no 1 ms hole at the loop point
if [ -n "$AUDIO" ]; then ffmpeg -v error -y -i $OUT/mix.wav -af $AF -ar 48000 $OUT/final.wav; echo "gain $G, sound only: $OUT/final.wav"; exit; fi
PAGE=keyboard/keyboard.html NODE_NO_WARNINGS=1 node ../cap.js $OUT/frames
ffmpeg -v error -y -framerate 30 -i $OUT/frames/f_%05d.png -i $OUT/mix.wav -map 0:v -map 1:a -c:v libx264 -crf 15 -preset veryfast -tune animation -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf scale=out_color_matrix=bt709 \
  -af $AF -ar 48000 -c:a aac -b:a 192k -t 30 -movflags +faststart $OUT/inside_the_keyboard.mp4
echo "done: $OUT/inside_the_keyboard.mp4"
