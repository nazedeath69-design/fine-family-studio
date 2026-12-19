#!/bin/bash
# render.sh NN [NN...]: scenes/scNN.js -> frames in $FF_WORK/scNN -> $FF_OUT/scNN.mp4 (1080p, picture only), plus the motion check
HERE=$(cd "$(dirname "$0")" && pwd); TOOLS=$HERE/../../../skills/fine-family-studio/tools
WORK=${FF_WORK:-/tmp/vid/ep}; OUT=${FF_OUT:-$HERE/out}; PAGE=${FF_PAGE:-$TOOLS/../assets/fine_family_pixel.html}
mkdir -p "$OUT"
for n in "$@"; do
  d=$WORK/sc$n; rm -rf "$d"; mkdir -p "$d"
  ( cd "$d" && FF_PAGE=$PAGE node "$TOOLS/fight_cap.js" . "$HERE/sc$n.js" 2>&1 | grep -E "PAGEERR|Error|frames " )
  [ -e "$d/f00000.jpg" ] || [ -e "$d/f00001.jpg" ] || { echo "sc$n: RENDER FAILED"; continue; }
  mkdir -p "$HERE/events"; node -e "const fs=require('fs'),e=JSON.parse(fs.readFileSync('$d/fight_events.json'));e.T0=require('$HERE/sc$n.js').T0;delete e.adj;fs.writeFileSync('$HERE/events/sc$n.json',JSON.stringify(e))" 2>/dev/null   # hit times for part1_audio_cues.py
  ffmpeg -v error -y -framerate 30 -i "$d/f%05d.jpg" -vf scale=1920:1080:flags=neighbor -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p "$OUT/sc$n.mp4"
  F=$(grep -qE "strike\(|knockFly|clash\(" "$HERE/sc$n.js" && echo --fight); python3 "$TOOLS/motion_check.py" "$d" -v $F 2>&1 | grep -E "TELEPORT|JITTER|flags|motion" | head -8
  [ -n "$FF_KEEP" ] || rm -rf "$d"   # frames are big; review stills come from the mp4
done
