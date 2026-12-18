#!/bin/bash
# build_cuts.sh (added 2026-12-04, video 017) — render one cut fast: 4 parallel frame chunks -> concat -> audio2 -> mux.
# usage: bash build_cuts.sh <workdir> <out.mp4> <render_NNN.py> [transpose] [bpm]
# Run once on the full work dir and once on the short work dir (kept l*.wav renumbered + "orig" in meta.json).
# ~2 min for a 52 s cut instead of ~6 min single-threaded.
set -e
cd "$1"; OUT="$2"; R="$(cd "$(dirname "$3")" && pwd)/$(basename "$3")"; TR=${4:-0}; BPM=${5:-100}
P="$(dirname "$R")"
# 2026-12-18 (031): match '^TOTAL ' only — a caption containing TOTALLY also matched /TOTAL/ and broke N
T=$(python3 "$R" beats | awk '/^TOTAL /{print $2}'); N=$(python3 -c "import math;print(math.ceil($T*30))")
python3 "$R" full 0 1 _ev.mp4 >/dev/null; rm -f _ev.mp4          # writes events.json
Q=$(( (N+3)/4 )); pids=""
for k in 0 1 2 3; do a=$((k*Q)); b=$(( (k+1)*Q<N ? (k+1)*Q : N )); python3 "$R" full $a $b part$k.mp4 > part$k.log 2>&1 & pids="$pids $!"; done
wait $pids
for k in 0 1 2 3; do grep -q "^frames" part$k.log || { echo "chunk $k FAILED (see part$k.log)"; tail -3 part$k.log; exit 1; }; done   # 2026-12-07: a crashed chunk made a short video
printf "file part0.mp4\nfile part1.mp4\nfile part2.mp4\nfile part3.mp4\n" > parts.txt
ffmpeg -v error -y -f concat -safe 0 -i parts.txt -c copy video.mp4
python3 "$P/audio2.py" 0 "$TR" "$BPM" | tail -3
ffmpeg -v error -y -i video.mp4 -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
