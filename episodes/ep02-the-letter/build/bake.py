"""Black-and-white look for the ep02 sets: python3 bake.py <raw dir> <out dir>"""
import sys, glob, os, json, shutil, numpy as np
from PIL import Image, ImageFilter
S,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
BL={"door_hall":3.5,"door_boxes":2.2,"marks_day_hall":9,"marks_night_hall":9,"night_hall":1.6,"market_bg":2.6,"street_bg":2,"street_fg":4.5,"house_bg":2,"hallway_hall":3,"morning_hall":1.6}
for f in sorted(glob.glob(S+"/*_*.png")):
    n=os.path.basename(f)[:-4]; a=np.asarray(Image.open(f).convert("RGBA")).astype(np.float32)/255; L=a[...,:3]@np.array([.2126,.7152,.0722],np.float32)
    if n=="market_toms": g=np.clip(L/.36,0,1.7)[...,None]; c=np.clip(np.array([236,88,56])/255*g+np.maximum(0,g-1.15)*.8,0,1)
    else:
        L=np.clip((L**.84)*1.1-.016,0,1) if any(k in n for k in ("night","street","hallway")) else np.clip((L-.5)*1.2+.55,0,1); c=np.dstack([L]*3)
    o=np.dstack([c*a[...,3:],a[...,3]])*255; r=BL.get(n,0)*a.shape[1]/1920; o=np.dstack([np.asarray(Image.fromarray(o[...,k].astype("uint8")).filter(ImageFilter.GaussianBlur(r))) for k in range(4)]).astype(np.float32) if r else o
    o[...,:3]=np.clip(o[...,:3]/np.maximum(o[...,3:],1)*255,0,255); Image.fromarray(o.astype("uint8")).save(f"{O}/{n}.png")
for f in glob.glob(S+"/*_points.json"): shutil.copy(f,O)
print("baked",len(glob.glob(O+"/*.png")))
