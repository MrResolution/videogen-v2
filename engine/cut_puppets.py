"""Cut character sheets into jointed paper puppets:  python3 engine/cut_puppets.py episodes/ep03-slug
Reads episodes/<ep>/characters/puppets.json and the sheets beside it. Writes public/<id>/puppets/<name>_body.png (+ _head, _arm), rig.json and
episodes/<ep>/characters/preview.png. A sheet is one row of figures on flat grey (#A5A5A5), each with an unbroken white paper border.

puppets.json, all coordinates in sheet pixels:
{"sheet-ana.png": {"ana_stand": {"neck": 327, "pivot": [1132, 323]},        head turns: cut at the neck line, turn around the pivot
                   "ana_wave":  {"arm": [[532, 793], ...], "joint": [548, 809]},   arm swings: outline of the forearm, and its joint
                   "ana_sit":   {"dots": true}}}                              one piece; dots adds print texture to a smooth sheet
Figures are matched left to right. Run once with {} for each, read coordinates off the sheet, then add the joints.
"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
ep = sys.argv[1]; C = os.path.join(ep, "characters"); O = f"public/{json.load(open(os.path.join(ep, 'episode.json')))['id']}/puppets"; os.makedirs(O, exist_ok=True)
SHEETS = json.load(open(os.path.join(C, "puppets.json")))
rig = json.load(open(f"{O}/rig.json")) if os.path.exists(f"{O}/rig.json") else {}
edge = lambda m, r: np.asarray(Image.fromarray((m * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
for f, figs in SHEETS.items():
    a = np.asarray(Image.open(os.path.join(C, f)).convert("RGB")).astype(np.float32); g = a.mean(-1); sat = a.max(-1) - a.min(-1)
    bg = np.median(a[5:60, 5:-5].reshape(-1, 3), 0); near = np.abs(a - bg).max(-1) < 17
    flat = near & (ndi.uniform_filter(near.astype(np.float32), 7) > .97)
    lab, _ = ndi.label(flat); cnt = np.bincount(lab.ravel()); big = [i for i in range(1, len(cnt)) if cnt[i] > a.shape[0] * a.shape[1] * .0615]
    if not big: sys.exit(f"{f}: no flat background found. Use a plain mid-grey background.")
    far = np.isin(lab, big); out = ndi.binary_dilation(far, iterations=4) & (near | (g < 215) & (sat < 14) & ndi.binary_dilation(far, iterations=3))
    fig = ndi.binary_opening(ndi.binary_fill_holes(~out), iterations=3); fl, k = ndi.label(fig); fc = np.bincount(fl.ravel()); fc[0] = 0
    if k < len(figs): sys.exit(f"{f}: found {k} figures but puppets.json names {len(figs)}. Do any touch each other?")
    ids = sorted(np.argsort(fc)[-len(figs):], key=lambda i: ndi.center_of_mass(fl == i)[1])
    white = ndi.binary_dilation((g > 232) & (sat < 16), iterations=5)
    for (n, spec), i in zip(figs.items(), ids):
        m = fl == i; ys, xs = np.where(m); y0, y1, x0, x1 = max(0, ys.min() - 6), ys.max() + 7, max(0, xs.min() - 6), xs.max() + 7; m = m[y0:y1, x0:x1]
        hl, hk = ndi.label(flat[y0:y1, x0:x1] & m); hc = np.bincount(hl.ravel(), minlength=hk + 1)
        for h in range(1, hk + 1):   # flat grey ringed by the white border (between legs, under an arm) is background too
            if hc[h] < 1500: continue
            hm = hl == h; ring = ndi.binary_dilation(hm, iterations=9) & ~ndi.binary_dilation(hm, iterations=4)
            if white[y0:y1, x0:x1][ring].mean() > .8: m &= ~ndi.binary_dilation(hm, iterations=4)
        c = a[y0:y1, x0:x1].copy(); H, W = m.shape
        if spec.get("dots"):   # add printed halftone dots to the grey parts, for a sheet that came out too smooth
            dy, dx = np.mgrid[0:H, 0:W]; d = np.cos((dx + dy) * 2 * np.pi / 7.4) * np.cos((dx - dy) * 2 * np.pi / 7.4); L = c.mean(-1)
            k_ = np.clip(1 - (c.max(-1) - c.min(-1)) / 30, 0, 1) * np.clip((235 - L) / 60, 0, 1) * np.clip(L / 50, 0, 1); c = np.clip((c - 128) * 1.05 + 128 + (d * 13 * k_)[..., None], 0, 255)
        al = edge(ndi.binary_erosion(m, iterations=2), 1.3); P = lambda p: (p[0] - x0, p[1] - y0); yy, xx = np.mgrid[0:H, 0:W]
        parts, body, R = {}, np.ones((H, W), np.float32), {"w": W, "h": H}
        if "neck" in spec: cy = spec["neck"] - y0; parts["head"] = np.clip((cy + 34 - yy) / 3, 0, 1); body = np.clip((yy - cy) / 3, 0, 1); R["head"] = [round(float(v), 1) for v in P(spec["pivot"])]
        if "arm" in spec:
            pi = Image.new("L", (W, H), 0); ImageDraw.Draw(pi).polygon([P(p) for p in spec["arm"]], fill=255); am = np.asarray(pi) > 0; j = P(spec["joint"])
            parts["arm"] = edge(am, 1); body = body * (1 - edge(ndi.binary_erosion(am, iterations=2) & (np.hypot(xx - j[0], yy - j[1]) > 46), 1)); R["arm"] = [round(float(v), 1) for v in j]
        for p, v in {**parts, "body": body}.items(): Image.fromarray(np.dstack([c, al * v * 255]).clip(0, 255).astype("uint8")).save(f"{O}/{n}_{p}.png")
        rig[n] = R; print(f"{n}: {W} x {H}", *parts)
json.dump(rig, open(f"{O}/rig.json", "w"), indent=1)
S = Image.new("RGB", (2400, 620 * ((len(rig) + 3) // 4)), (52, 64, 84))
for j, n in enumerate(rig):
    i = Image.open(f"{O}/{n}_body.png")
    for p in ("head", "arm"):
        if p in rig[n]: i = Image.alpha_composite(Image.open(f"{O}/{n}_{p}.png"), i) if p == "head" else Image.alpha_composite(i, Image.open(f"{O}/{n}_{p}.png"))
    i.thumbnail((580, 600)); S.paste(i, (10 + (j % 4) * 598, 10 + (j // 4) * 618), i)
S.save(os.path.join(C, "preview.png")); print("look at", os.path.join(C, "preview.png"))
