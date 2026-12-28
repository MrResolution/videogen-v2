"""Save an approved ElevenLabs picture into an episode. Never overwrites a file, because each one was paid for.

  python3 engine/save_image.py episodes/ep03-slug sheet-ana "<link>"     -> episodes/ep03-slug/characters/sheet-ana.png
(The voice has its own command: engine/voice.py save.)
"""
import os, re, shutil, sys, tempfile, urllib.parse, urllib.request
if len(sys.argv) != 4 or not re.fullmatch(r"[a-z0-9-]+", sys.argv[2]): sys.exit(__doc__)
ep, name, link = sys.argv[1:]
if not os.path.exists(os.path.join(ep, "episode.json")): sys.exit(f"{ep} isn't an episode folder")
folder = os.path.join(ep, "characters"); dest = os.path.join(folder, name + ".png")
if os.path.exists(dest): sys.exit(f"Already there, nothing changed: {dest}. Use another name for a new version")
u = urllib.parse.urlparse(link); host = u.hostname or ""
if u.scheme != "https" or not any(host == h or host.endswith("." + h) for h in ("elevenlabsusercontent.com", "elevenlabs.io")): sys.exit("That isn't an ElevenLabs link")
from PIL import Image
os.makedirs(folder, exist_ok=True); tmp = tempfile.mkdtemp(dir=folder); raw, out = os.path.join(tmp, "raw"), os.path.join(tmp, "out.png"); again = "It's still in ElevenLabs: ask for a fresh link, don't generate again"
try:
    with urllib.request.urlopen(link, timeout=120) as r, open(raw, "wb") as f: shutil.copyfileobj(r, f)
    try: im = Image.open(raw); im.load()
    except Exception: sys.exit("The link didn't give a picture. " + again)
    im.convert("RGB" if im.mode != "RGBA" or im.getchannel("A").getextrema()[0] == 255 else "RGBA").save(out); os.chmod(out, 0o644); os.rename(out, dest)
    print(f"WROTE {dest}: {im.width} x {im.height}")
    if im.width < 2000: print("CHECK: under 2000 px wide, so the cut-outs may look soft. Sheets should be 2K")
except OSError as e: sys.exit(f"Couldn't download it ({e}). " + again)
finally: shutil.rmtree(tmp, ignore_errors=True)
