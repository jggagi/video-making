#!/bin/bash
set -euo pipefail
layout=$1
out=$2
a=${3:-0}
b=${4:-2880}
size=3840x2160
if [[ $layout = p ]]; then size=2160x3840; fi
if [[ -e "$out" ]]; then echo "Choose a fresh output name"; exit 1; fi
node film.cjs "$layout" raw "$a" "$b" | ffmpeg -v error -n -f rawvideo -pix_fmt rgba -s "$size" -r 24 -i - -ss "$(awk -v x="$a" 'BEGIN {print x/24}')" -i public/audio/shared.m4a -map 0:v -map 1:a -vf 'scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p' -color_primaries bt709 -colorspace bt709 -color_trc bt709 -c:v h264_videotoolbox -b:v 29M -profile:v high -g 48 -pix_fmt yuv420p -c:a copy -t "$(awk -v x="$b" -v y="$a" 'BEGIN {print (x-y)/24}')" -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -movflags +faststart "$out"
