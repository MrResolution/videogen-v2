#!/bin/bash
# Full-quality sets: three Blender processes, 4 CPU threads each.
cd "$(dirname "$(readlink -f "$0")")"; OUT=$(readlink -f ../../..)/public/ep02/raw; mkdir -p "$OUT"; LOG=${1:-/tmp}
run(){ for s in "$@"; do SAMPLES=28 flatpak run org.blender.Blender -b -t 4 --python "$PWD/scenes.py" -- "$OUT" $s > "$LOG/ep02_$s.log" 2>&1; echo "$s $(grep -c WROTE "$LOG/ep02_$s.log") layers $(date +%T)"; grep -E "Traceback|Error" "$LOG/ep02_$s.log"; done; }
run night marks_night & run door & run market marks_day & wait
