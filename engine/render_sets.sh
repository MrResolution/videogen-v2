#!/usr/bin/env bash
# Render an episode's 3D sets:  engine/render_sets.sh episodes/ep03-slug scene [scene ...]
# Preview first: SAMPLES=8 PCT=35. Full quality is SAMPLES=24 (default), a few minutes a layer. CPU only.
set -uo pipefail
cd "$(dirname "$(readlink -f "$0")")/.."
EP=$(readlink -f "$1"); shift
ID=$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1]))["id"])' "$EP/episode.json")
OUT="$PWD/public/$ID/raw"; mkdir -p "$OUT"
if [ -n "${BLENDER:-}" ]; then B=($BLENDER); elif command -v blender >/dev/null; then B=(blender); elif flatpak info org.blender.Blender >/dev/null 2>&1; then B=(flatpak run org.blender.Blender); else echo "Blender not found. Install it, or set BLENDER=/path/to/blender"; exit 1; fi
fail=0
for s in "$@"; do
  log=$(mktemp); SAMPLES=${SAMPLES:-24} PCT=${PCT:-100} "${B[@]}" -b -t "${THREADS:-0}" --python "$EP/sets.py" -- "$OUT" "$s" >"$log" 2>&1
  n=$(grep -c WROTE "$log"); echo "$s: $n layers"
  if [ "$n" = 0 ] || grep -qE "Traceback|Error:" "$log"; then grep -A12 -E "Traceback|Error:" "$log" | tail -15; echo "log: $log"; fail=1; else rm -f "$log"; fi
done
exit $fail
