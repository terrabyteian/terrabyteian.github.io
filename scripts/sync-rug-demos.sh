#!/usr/bin/env bash
#
# sync-rug-demos.sh — copy rug's demo recordings into this site.
#
# rug's scripts/record-demos.sh writes an MP4 per demo to target/demos/ in
# the rug checkout. This copies them to docs/assets/rug/ and cuts a poster
# frame from each, which is what a page shows before the video is played.
#
# Usage: scripts/sync-rug-demos.sh [path-to-rug-checkout]   (default: ../rug)
# Needs ffmpeg.

set -euo pipefail
cd "$(dirname "$0")/.."

RUG="${1:-../rug}"
SRC="$RUG/target/demos"
DEST=docs/assets/rug

[ -d "$SRC" ] || {
  echo "error: $SRC not found — run scripts/record-demos.sh in the rug checkout first" >&2
  exit 1
}

# How far into each recording its poster frame is taken, as a fraction of
# the duration: a moment that shows what the demo is about.
poster_at() {
  case "$1" in
    demo-hero) echo 0.60 ;;
    demo-select) echo 0.30 ;;
    demo-run) echo 0.30 ;;
    demo-cached-plan) echo 0.60 ;;
    demo-explorer) echo 0.30 ;;
    demo-targeted) echo 0.22 ;;
    demo-headless) echo 0.92 ;;
    demo-agent) echo 0.74 ;;
    demo-ctl) echo 0.74 ;;
    *) echo 0.50 ;;
  esac
}

mkdir -p "$DEST"
for mp4 in "$SRC"/demo-*.mp4; do
  name=$(basename "$mp4" .mp4)
  cp "$mp4" "$DEST/$name.mp4"
  duration=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$mp4")
  at=$(awk -v d="$duration" -v f="$(poster_at "$name")" 'BEGIN { printf "%.2f", d * f }')
  ffmpeg -v error -y -ss "$at" -i "$mp4" -frames:v 1 -update 1 -q:v 3 "$DEST/$name.jpg"
  echo "  $name  poster at ${at}s"
done
