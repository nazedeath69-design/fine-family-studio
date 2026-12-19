#!/bin/bash
# assemble.sh: out/sc*.mp4 in story order + the 4 s title card -> ../part1_full.mp4 with part1_audio_mix.mp3.
# Gate: every scene present, each scene's length matches its Shot List window (+-1 frame), picture length = mix length.
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$HERE/out; EP=$HERE/..; cd "$OUT" || exit 1
ORDER="01 02 03 04 05 06 07 08a 08m 08b 09 10 11 12 13 14 15 16 17 18 19 20 21"
fail=0; : > list.txt
for n in $ORDER; do
  [ -e sc$n.mp4 ] || { echo "MISSING sc$n.mp4"; fail=1; continue; }
  want=$(cd "$HERE" && node -e "const m=require('./sc$n.js');console.log((m.FRAMES/30).toFixed(3))" 2>/dev/null)
  got=$(ffprobe -v error -count_frames -select_streams v -show_entries stream=nb_read_frames -of csv=p=0 sc$n.mp4)
  awk -v g="$got" -v w="$want" -v n="$n" 'BEGIN{d=g/30-w;if(d<0)d=-d;if(d>1/30+1e-6){print "LENGTH sc" n ": " g/30 " s, want " w;exit 1}}' || fail=1
  echo "file 'sc$n.mp4'" >> list.txt
done
ffmpeg -v error -y -f lavfi -i color=c=0x0b0d14:s=1920x1080:r=30:d=4 -vf "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf:text='Part 2\: The Other Sky':fontcolor=0xe6c06a:fontsize=84:x=(w-tw)/2:y=(h-th)/2" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p card.mp4
echo "file 'card.mp4'" >> list.txt
[ $fail = 0 ] || { echo "GATE FAILED: not assembling"; exit 1; }
# R7 continuous flow: drop the dead time listed in ../cuts.json (scenes/cutplan.js); the mix is already on the cut clock
SEL=$(python3 -c "import json,os;c=json.load(open('$EP/cuts.json')) if os.path.exists('$EP/cuts.json') else [];print('+'.join(f'between(t,{x[\"t0\"]-1/60:.4f},{x[\"t1\"]-1/60:.4f})' for x in c) or '0')")
if [ "$SEL" = "0" ]; then ffmpeg -v error -y -f concat -safe 0 -i list.txt -i "$EP/part1_audio_mix.mp3" -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest "$EP/part1_full.mp4"
else ffmpeg -v error -y -f concat -safe 0 -i list.txt -i "$EP/part1_audio_mix.mp3" -filter_complex "[0:v]select='not($SEL)',setpts=N/30/TB[v]" -map "[v]" -map 1:a -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -shortest "$EP/part1_full.mp4"; fi
v=$(ffprobe -v error -select_streams v -show_entries stream=duration -of csv=p=0 "$EP/part1_full.mp4"); a=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$EP/part1_audio_mix.mp3")
echo "picture $v s, mix $a s"; awk -v v="$v" -v a="$a" 'BEGIN{d=v-a;if(d<0)d=-d;exit !(d<0.1)}' && echo "assemble: OK" || echo "assemble: LENGTH MISMATCH"
