#!/bin/zsh
set -eu
xcrun clang++ -O3 -fobjc-arc -std=c++17 -Wno-deprecated-declarations -framework Foundation -framework CoreText -framework CoreGraphics -framework CoreVideo -framework CoreMedia -framework AVFoundation -framework Metal -framework ImageIO render.mm -o "${1:-./rain}"
