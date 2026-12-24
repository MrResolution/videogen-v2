"""Split the cut-outs into jointed paper puppets and make the age-65 versions.
python3 rig.py <preview.png>   writes public/ep01/puppets/*.png and rig.json"""
import sys, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
OUT="../../../../public/ep01/puppets"; os.makedirs(OUT,exist_ok=True)
CYAN=np.array([5,191,246])/255.
def poly(size,pts,blur=0):
    m=Image.new("L",size,0); ImageDraw.Draw(m).polygon(pts,fill=255)
    return np.asarray(m.filter(ImageFilter.GaussianBlur(blur)) if blur else m)/255.
def load(n): return np.asarray(Image.open(f"hi/{n}.png").convert("RGBA")).astype(float)/255.
def save(a,n): Image.fromarray((np.clip(a,0,1)*255).round().astype("uint8")).save(f"{OUT}/{n}.png",optimize=True)
fig={n:load(n) for n in ("young_maya","young_dev","grandma","maya_22","dev_22")}
size=lambda a:(a.shape[1],a.shape[0])

# --- Maya at 65: the grandmother's portrait with Maya's cyan scarf (family resemblance is the point)
g=fig["grandma"].copy(); L=g[...,:3].mean(2)
loop=poly(size(g),[(199,236),(228,248),(262,243),(305,208),(334,176),(348,157),(388,163),(432,192),(456,238),(436,236),(396,232),(352,262),(300,293),(262,298),(226,280)])>.5
hang=poly(size(g),[(276,290),(352,258),(351,476),(330,486),(300,500),(268,508),(271,400)])>.5
tail=poly(size(g),[(268,560),(300,562),(330,556),(357,556),(362,600),(372,648),(300,656),(268,650)])>.5
dark=ndi.gaussian_filter(L,2.2)
m=loop|(hang&(dark>.47))|(tail&(dark>.52))
m=ndi.binary_opening(ndi.binary_closing(m,iterations=5),iterations=2)
m=ndi.gaussian_filter(m.astype(float),1.0)[...,None]
tint=(L[...,None]**1.25)*(CYAN*.92+.08)*1.04
g[...,:3]=g[...,:3]*(1-m)+tint*m; fig["maya_65"]=g
# --- Dev at 65: silver hair and reading glasses
d=fig["dev_22"].copy(); L=d[...,:3].mean(2)
hair=poly(size(d),[(100,118),(112,58),(150,18),(210,6),(272,28),(297,80),(292,150),(270,150),(262,172),(248,158),(230,150),(228,102),(200,100),(152,104),(136,140),(118,128)],1.5)
brow=np.maximum(poly(size(d),[(132,140),(136,126),(162,128),(164,140)],1.5),poly(size(d),[(170,142),(180,130),(225,136),(230,150)],1.5))
k=np.maximum(hair,brow*.8)*(L<.8)
new=.36+.60*np.clip(L*1.5,0,1)
d[...,:3]=d[...,:3]*(1-k[...,None])+new[...,None]*k[...,None]
im=Image.fromarray((d*255).astype("uint8")).resize((size(d)[0]*4,size(d)[1]*4),Image.LANCZOS); dr=ImageDraw.Draw(im)
E=lambda cx,cy,rx,ry:dr.ellipse([4*(cx-rx),4*(cy-ry),4*(cx+rx),4*(cy+ry)],outline=(24,24,24,255),width=11)
E(152,154,20,16); E(204,160,24,18); dr.arc([4*168,4*146,4*184,4*160],190,350,fill=(24,24,24,255),width=10); dr.line([4*227,4*155,4*264,4*142],fill=(24,24,24,255),width=10)
fig["dev_65"]=np.asarray(im.resize(size(d),Image.LANCZOS)).astype(float)/255.
# --- the grandkid: the same drawing, hat and scarf in plain grey
c=fig["young_maya"].copy(); L=c[...,:3]@np.array([.3,.59,.11]); c[...,:3]=np.clip(L*1.12,0,1)[...,None]; fig["grandkid"]=c

DEVH=[(85,0),(312,0),(312,165),(285,172),(268,186),(262,210),(238,238),(212,248),(186,238),(162,206),(140,216),(118,216),(85,150)]
GRH=[(110,0),(395,0),(395,135),(352,150),(332,180),(302,210),(262,240),(228,246),(202,236),(172,242),(110,205)]
GRA=[(0,480),(92,438),(205,500),(205,520),(168,580),(168,690),(0,690)]
RIG={"young_dev":{"head":([(160,0),(405,0),(405,150),(364,178),(354,214),(326,242),(286,250),(242,232),(214,206),(186,206),(160,150)],(290,235)),
                  "arm":([(0,120),(166,120),(166,255),(182,290),(188,400),(178,445),(0,445)],(190,340))},
     "grandma":{"head":(GRH,(270,225)),"arm":(GRA,(150,470))},"maya_65":{"head":(GRH,(270,225)),"arm":(GRA,(150,470))},
     "maya_22":{"head":([(95,0),(352,0),(352,192),(302,186),(262,176),(252,205),(236,232),(200,238),(166,212),(150,196),(134,208),(95,206)],(215,220))},
     "dev_22":{"head":(DEVH,(215,225))},"dev_65":{"head":(DEVH,(215,225))},"young_maya":{},"grandkid":{}}
meta={}
for n,parts in RIG.items():
    a=fig[n]; body=a.copy(); meta[n]={"w":a.shape[1],"h":a.shape[0],"parts":{}}
    for p,(pts,pv) in parts.items():
        cut=poly(size(a),pts,1)
        ext=np.asarray(Image.fromarray(((cut>.5)*255).astype("uint8")).filter(ImageFilter.MaxFilter(37 if p=="head" else 45)))/255.
        if p=="arm":  # no stray border strip below the joint
            yy=np.arange(a.shape[0])[:,None]; lo,hi=(275,395) if n=="young_dev" else (425,505); ext=np.maximum(cut,ext*(yy<hi)*(yy>lo))
        piece=a.copy(); piece[...,3]*=ext; save(piece,f"{n}_{p}"); body[...,3]*=1-cut; meta[n]["parts"][p]=list(pv)
    save(body,f"{n}_body"); save(a,n)
json.dump(meta,open(f"{OUT}/rig.json","w"))
# preview: exaggerated poses to check the joints
cells=[]
for n in RIG:
    w,h=meta[n]["w"],meta[n]["h"]; cv=Image.new("RGBA",(w+60,h+40),(30,60,90,255))
    for p in ("arm","head","body"):
        f=f"{OUT}/{n}_{p}.png"
        if p!="body" and p not in meta[n]["parts"]: continue
        L_=Image.new("RGBA",cv.size,(0,0,0,0)); L_.paste(Image.open(f),(30,20))
        if p!="body": x,y=meta[n]["parts"][p]; L_=L_.rotate({"head":5,"arm":-9}[p],center=(x+30,y+20),resample=Image.BICUBIC)
        cv.alpha_composite(L_)
    cells.append(cv)
W=sum(c.width for c in cells); s=Image.new("RGB",(W,1345),(30,60,90)); x=0
for c in cells: s.paste(c.convert("RGB"),(x,1345-c.height)); x+=c.width
s.resize((W//2,672)).save(sys.argv[1]); print(s.size)
