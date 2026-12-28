#!/bin/bash
set -euo pipefail
for n in w p; do
 if [[ $n == w ]]; then dir=B站; file=trial-voyage-v01-bilibili-120s-4k; else dir=小红书; file=trial-voyage-v01-xiaohongshu-120s-portrait; fi
 node film.cjs "$n" cover "../$dir/cover.png"
 bash export.sh "$n" "../$dir/$file.mp4"
done
