#!/usr/bin/env bash
# Install what the studio needs, then say what's missing. Safe to run again.
set -euo pipefail
cd "$(dirname "$(readlink -f "$0")")"
miss=0; need() { command -v "$1" >/dev/null || { echo "MISSING: $1 ($2)"; miss=1; }; }
need node "https://nodejs.org, version 22 or newer"; need python3 "version 3.10 or newer"; need ffmpeg "https://ffmpeg.org"
[ "$miss" = 0 ] || exit 1
npm ci --no-audit --no-fund
[ -d .venv ] || python3 -m venv .venv
.venv/bin/pip install -q -r requirements.txt
npx remotion browser ensure
npx tsc --noEmit
if command -v blender >/dev/null || [ -n "${BLENDER:-}" ] || flatpak info org.blender.Blender >/dev/null 2>&1; then echo "Blender: found"; else echo "Blender: not found. Only needed to build new 3D places."; fi
echo
echo "Ready. Next:  source .venv/bin/activate   then   npm run render -- episodes/_template"
echo "For word timings from a voiceover, also run:  pip install faster-whisper"
echo "For the free local voice (about 1 GB), also run:  python3 engine/kokoro_voice.py setup"
