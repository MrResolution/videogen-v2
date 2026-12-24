"""Cut the five figures out of the original character sheet.  python3 cut_hi.py <sheet.png> <preview.png>"""
import sys
from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as ndi
im=Image.open(sys.argv[1]).convert("RGB")
a=np.asarray(im).astype(int); mx,mn=a.max(2),a.min(2)
bgc=np.median(np.r_[a[:40].reshape(-1,3),a[:,:40].reshape(-1,3)],axis=0)
bg=ndi.binary_opening(np.abs(a-bgc).max(2)<16,iterations=2)   # flood only through true background grey
lab,_=ndi.label(bg)
edge=np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]); edge=edge[edge>0]
out=np.isin(lab,edge)
big=ndi.sum(bg,lab,range(1,lab.max()+1))
fig=~ndi.binary_dilation(out,iterations=2)
fig=ndi.binary_opening(ndi.binary_erosion(fig,iterations=1),iterations=4)
print("background",bgc)
lab,n=ndi.label(fig); sz=ndi.sum(fig,lab,range(1,n+1)); keep=np.argsort(sz)[-5:]+1
objs=ndi.find_objects(lab)
boxes=sorted(((objs[k-1],k) for k in keep),key=lambda t:t[0][1].start)
names=["young_maya","young_dev","grandma","maya_22","dev_22"]; outs=[]
for (sl,k),n in zip(boxes,names):
    m=ndi.binary_fill_holes(lab==k)
    al=Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.GaussianBlur(1.2))
    r=im.convert("RGBA"); r.putalpha(al)
    y,x=sl; c=r.crop((max(0,x.start-4),max(0,y.start-4),x.stop+4,y.stop+4)); c.save(f"hi/{n}.png"); outs.append(c); print(n,c.size)
W=sum(o.width for o in outs)+240; H=max(o.height for o in outs)+60
s=Image.new("RGBA",(W,H),(30,60,90,255)); x=40
for o in outs: s.alpha_composite(o,(x,H-30-o.height)); x+=o.width+40
s.convert("RGB").resize((W*2//3,H*2//3)).save(sys.argv[2])
