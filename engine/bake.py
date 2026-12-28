"""Finish the 3D set renders in the episode's look, black-and-white newsprint or graded colour:  python3 engine/bake.py episodes/ep03-slug
Reads public/<id>/raw, writes public/<id>/bw. The folder is called bw in both looks, so switching needs no other change.
"look" in episode.json: "mono" (default, the house style) or "colour" (House style in colour). Options sit under "bake":
  dark        scene names lit at night (lifts the shadows instead of adding contrast)
  blur        {"street_fg": 4.5}: how far out of focus a layer sits, in px at 1920 wide
  keepColour  {"market_toms": [236, 88, 56]}: the one layer that stays in colour, tinted with this RGB
"""
import sys, glob, os, json, shutil
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFilter
ep = json.load(open(os.path.join(sys.argv[1], "episode.json"))); B = ep.get("bake", {}); S, O = f"public/{ep['id']}/raw", f"public/{ep['id']}/bw"; os.makedirs(O, exist_ok=True)
colour = ep.get("look") == "colour"
blur, keep, dark = B.get("blur", {}), B.get("keepColour", {}), B.get("dark", [])
def grade(rgb, L, night):
    """Colour look: open up the night, keep hues rich but softer than the characters' accent colours, cool shadows, warm lights."""
    N = np.clip((L ** .80) * 1.12 - .012, 0, 1) if night else np.clip((L - .5) * 1.12 + .54, 0, 1)
    c = rgb * (N / np.maximum(L, 1e-3))[..., None]; g = N[..., None]
    c = g + (c - g) * (1.0 if night else 1.1)
    tint = np.array([-.018, .000, .034], np.float32) * (1 - g) ** 2 + np.array([.022, .010, -.020], np.float32) * g ** 2
    return np.clip(c + tint, 0, 1)
def bake(f):
    n = os.path.basename(f)[:-4]; a = np.asarray(Image.open(f).convert("RGBA")).astype(np.float32) / 255; L = a[..., :3] @ np.array([.2126, .7152, .0722], np.float32)
    night = any(n.startswith(k + "_") for k in dark)
    if colour: c = grade(a[..., :3], L, night)
    elif n in keep: g = np.clip(L / .36, 0, 1.7)[..., None]; c = np.clip(np.array(keep[n]) / 255 * g + np.maximum(0, g - 1.15) * .8, 0, 1)
    else: L = np.clip((L ** .84) * 1.1 - .016, 0, 1) if night else np.clip((L - .5) * 1.2 + .55, 0, 1); c = np.dstack([L] * 3)
    o = np.dstack([c * a[..., 3:], a[..., 3]]) * 255; r = blur.get(n, 0) * a.shape[1] / 1920   # premultiplied, so blurring leaves no dark fringe
    if r: o = np.dstack([np.asarray(Image.fromarray(o[..., k].astype("uint8")).filter(ImageFilter.GaussianBlur(r))) for k in range(4)]).astype(np.float32)
    o[..., :3] = np.clip(o[..., :3] / np.maximum(o[..., 3:], 1) * 255, 0, 255); Image.fromarray(o.astype("uint8")).save(f"{O}/{n}.png")
fs = [f for f in sorted(glob.glob(S + "/*_*.png"))]
with ThreadPoolExecutor(4) as ex: list(ex.map(bake, fs))
for f in glob.glob(S + "/*_points.json"): shutil.copy(f, O)
print("baked", len(fs), "layers into", O)
