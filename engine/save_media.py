"""Save an approved ElevenLabs picture or clip into an episode. Never overwrites a file, because each one was paid for.

  python3 engine/save_media.py image episodes/ep03-slug sheet-ana "<link>"     -> episodes/ep03-slug/characters/sheet-ana.png
  python3 engine/save_media.py clip  episodes/ep03-slug snow-window "<link>"   -> public/ep03/clips/snow-window.mp4, used as <Clip n="snow-window" />
(The voice has its own command: engine/voice.py save.)
"""
import json, os, re, shutil, subprocess, sys, tempfile, urllib.parse, urllib.request
if len(sys.argv) != 5 or sys.argv[1] not in ("image", "clip") or not re.fullmatch(r"[a-z0-9-]+", sys.argv[3]): sys.exit(__doc__)
kind, ep, name, link = sys.argv[1:]; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); ID = json.load(open(os.path.join(ep, "episode.json")))["id"]
dest = os.path.join(os.path.abspath(ep), "characters", name + ".png") if kind == "image" else os.path.join(ROOT, "public", ID, "clips", name + ".mp4")
if os.path.exists(dest): sys.exit(f"Already there, nothing changed: {os.path.relpath(dest, ROOT)}. Use another name for a new version")
u = urllib.parse.urlparse(link); host = u.hostname or ""
if u.scheme != "https" or not any(host == h or host.endswith("." + h) for h in ("elevenlabsusercontent.com", "elevenlabs.io")): sys.exit("That isn't an ElevenLabs link")
os.makedirs(os.path.dirname(dest), exist_ok=True); tmp = tempfile.mkdtemp(dir=os.path.dirname(dest)); raw = os.path.join(tmp, "raw"); again = "It's still in ElevenLabs: ask for a fresh link, don't generate again"
try:
    with urllib.request.urlopen(link, timeout=120) as r, open(raw, "wb") as f: shutil.copyfileobj(r, f)
    if kind == "image":
        from PIL import Image
        try: im = Image.open(raw); im.load()
        except Exception: sys.exit("The link didn't give a picture. " + again)
        out = os.path.join(tmp, "out.png"); im.convert("RGB" if im.mode != "RGBA" or im.getchannel("A").getextrema()[0] == 255 else "RGBA").save(out); w, h = im.size; info = f"{w} x {h}"
        warn = "" if w >= 2000 else "CHECK: under 2000 px wide, so the cut-outs may look soft. Sheets should be 2K"
    else:
        p = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate:format=duration", "-of", "json", raw], capture_output=True, text=True)
        try: j = json.loads(p.stdout); s = j["streams"][0]; info = f"{s['width']} x {s['height']}, {float(j['format']['duration']):.1f} s"; w, h = s["width"], s["height"]
        except Exception: sys.exit("The link didn't give a playable clip. " + again)
        out = raw; warn = "" if abs(w / h - 16 / 9) < .02 else "CHECK: not 16:9, so the sides or top will be cropped"
    os.chmod(out, 0o644); os.rename(out, dest); print(f"WROTE {os.path.relpath(dest, ROOT)}: {info}"); print(warn) if warn else None
except OSError as e: sys.exit(f"Couldn't download it ({e}). " + again)
finally: shutil.rmtree(tmp, ignore_errors=True)
