#!/bin/bash
# Render the 3D sets at full quality, two Blender processes at a time (5 threads each, CPU only).
cd "$(dirname "$(readlink -f "$0")")"
OUT=$(readlink -f ../../../../public/ep01/full); LOG=${1:-/tmp}
run(){ for s in "$@"; do SAMPLES=24 flatpak run org.blender.Blender -b -t 5 --python "$PWD/scenes.py" -- "$OUT" $s > "$LOG/full_$s.log" 2>&1; echo "$s finished $(date +%T)"; done; }
run street_dusk living backyard hill &
run street_morning office kitchen ball &
wait
