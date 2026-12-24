"""Turn the colour set renders into the black-and-white newsprint look once, so no per-frame filters are needed.
python3 bake.py [source_dir]   writes public/ep01/full/bw"""
import sys, glob, os, shutil
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageFilter
SRC=sys.argv[1] if len(sys.argv)>1 else "../../../../public/ep01/full"; OUT="../../../../public/ep01/full/bw"; os.makedirs(OUT,exist_ok=True)
def bake(f):
    n=os.path.basename(f)[:-4]; im=Image.open(f).convert("RGBA")
    a=np.asarray(im).astype(np.float32)/255; L=a[...,:3]@np.array([.2126,.7152,.0722],np.float32)
    c=1.30 if n.startswith("ball") else 1.24
    L=np.clip((L-.5)*c+.55,0,1)
    if n.startswith("ball"):
        i=n.split("_")[1]
        for tag,v in (("bw",np.clip(L*1.03,0,1)),("dk",np.clip(L*.36-.02,0,1))):
            Image.fromarray((np.dstack([v,v,v,a[...,3]])*255).astype("uint8")).save(f"{OUT}/ball{tag}_{i}.png")
        return
    o=Image.fromarray((np.dstack([L,L,L,a[...,3]])*255).astype("uint8"))
    if n.endswith("_fg") and n!="kitchen_fg": # foreground sits out of focus (premultiplied blur, so no dark fringes)
        p=np.asarray(o).astype(np.float32); p[...,:3]*=p[...,3:]/255
        q=np.dstack([np.asarray(Image.fromarray(p[...,k].astype("uint8")).filter(ImageFilter.GaussianBlur(3.2))) for k in range(4)]).astype(np.float32)
        q[...,:3]=np.clip(q[...,:3]/np.maximum(q[...,3:],1)*255,0,255); o=Image.fromarray(q.astype("uint8"))
    o.save(f"{OUT}/{n}.png")
fs=[f for f in glob.glob(SRC+"/*.png") if "sheet" not in f]
with ThreadPoolExecutor(4) as ex: list(ex.map(bake,fs))
print(len(fs),"baked")
