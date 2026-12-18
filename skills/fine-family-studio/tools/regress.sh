#!/bin/bash
# Regression over every fight_demo*.js: render, page errors, frame count, motion check, visual diff vs baseline.
# usage: regress.sh [page.html] [out dir] [baseline dir]   (first run, or REBASE=1, stores the baseline)
T=$(cd "$(dirname "$0")" && pwd); PAGE=${1:-$T/../assets/fine_family_pixel.html}; OUT=${2:-/tmp/ff_regress}; BASE=${3:-$OUT.baseline}
rm -rf "$OUT"; mkdir -p "$OUT" "$BASE"
for f in "$T"/fight_demo*.js; do n=$(basename "$f" .js); mkdir -p "$OUT/$n"; cd "$OUT/$n" || exit 1
  err=$(timeout 900 env FF_PAGE="$PAGE" node "$T/fight_cap.js" . "$f" 2>&1 | tee log.txt | grep -ci "pageerr\|error")
  cam=$(grep -c "^camera:" log.txt)
  mo=$(python3 "$T/motion_check.py" . --fight 2>&1 | tail -1)
  if [ -d "$BASE/$n" ] && [ -z "$REBASE" ]; then vi=$(python3 "$T/visual_diff.py" "$BASE/$n" . --every 1 --sheet diff.jpg 2>&1 | tail -1)
  else rm -rf "$BASE/$n"; mkdir -p "$BASE/$n"; ls f*.jpg | awk 'NR%60==1' | xargs -I{} cp {} "$BASE/$n/"; vi="visual: baseline stored"; fi
  echo "$n err=$err frames=$(ls f*.jpg 2>/dev/null | wc -l) cam_warn=$cam | $mo | $vi"
done
