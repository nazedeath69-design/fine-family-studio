#!/bin/sh
# The 3D draft: sh three/make.sh out.mp4 (from episodes/sweeper; first: python3 pilot.py mix $SW_TMP/pilot.wav, npm i three@0.170 esbuild in $SW_NODE)
set -e; h=$(dirname "$0"); python3 $h/export.py $SW_DATA; for k in 0 1 2 3; do node $h/render.mjs part $k 4 $SW_TMP/three$k.mp4 & p="$p $!"; done; for q in $p; do wait $q; done
for k in 0 1 2 3; do echo "file '$SW_TMP/three$k.mp4'"; done > $SW_TMP/three.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $SW_TMP/three.txt -ss 5.4 -i $SW_TMP/pilot.wav -map 0:v -map 1:a -c:v copy -af "afade=t=in:d=0.1,afade=t=out:st=30.8:d=0.5" -c:a aac -b:a 256k -shortest -movflags +faststart "$1"
