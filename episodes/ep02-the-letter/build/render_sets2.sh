#!/bin/bash
cd "$(dirname "$(readlink -f "$0")")"; OUT=$(readlink -f ../../..)/public/ep02/raw; LOG=$1
run(){ for s in "$@"; do SAMPLES=26 flatpak run org.blender.Blender -b -t 4 --python "$PWD/scenes.py" -- "$OUT" $s > "$LOG/ep02_$s.log" 2>&1; echo "$s $(grep -c WROTE "$LOG/ep02_$s.log") $(date +%T)"; grep -E "Traceback|Error" "$LOG/ep02_$s.log"; done; }
run street birthday & run house & run morning hallway & wait
