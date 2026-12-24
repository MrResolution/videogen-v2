"""Cut the two ep02 character sheets into puppets: python3 episodes/ep02-the-letter/characters/cut.py <preview.png>   (from the project root)
Writes public/ep02/puppets/<name>_body.png (+ _head / _arm) and rig.json. Coordinates are in 2688 x 1512 sheet pixels."""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
C="episodes/ep02-the-letter/characters/"; O="public/ep02/puppets/"; os.makedirs(O,exist_ok=True)
K=1.344 # the coordinates below were read off the 2000 px view
SHEETS={"sheet-nadia.png":["nadia_look_down","nadia_look_up","nadia_phone","nadia_pencil"],"sheet-dad-sofia.png":["dad_kneel","dad_stand","sofia3","sofia8"]}
HEAD={"nadia_look_down":(358,(312,352)),"nadia_look_up":(352,(765,348)),"nadia_phone":(243,(1240,240)),"dad_stand":(243,(842,240)),"sofia3":(572,(1255,568))} # neck line y, pivot
ARM=[(396,590),(392,552),(404,520),(428,482),(420,395),(590,385),(590,470),(470,610),(425,640),(392,622)] # Dad's drawing forearm
rig=json.load(open(O+"rig.json")) if os.path.exists(O+"rig.json") else {} # keeps nadia_smile, which was made by hand from nadia_pencil
def edge(m,r): return np.asarray(Image.fromarray((m*255).astype("uint8")).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)/255
for f,names in SHEETS.items():
    im=Image.open(C+f).convert("RGB"); a=np.asarray(im).astype(np.float32); g=a.mean(-1); sat=a.max(-1)-a.min(-1)
    bg=np.median(a[5:60,5:-5].reshape(-1,3),0); near=(np.abs(a-bg).max(-1)<17)
    flat=near&(ndi.uniform_filter(near.astype(np.float32),7)>.97)
    lab,_=ndi.label(flat); cnt=np.bincount(lab.ravel()); big=[i for i in range(1,len(cnt)) if cnt[i]>250000]; out=ndi.binary_dilation(np.isin(lab,big),iterations=4)&(near|(g<215)&(sat<14)&ndi.binary_dilation(np.isin(lab,big),iterations=3))
    fig=ndi.binary_opening(ndi.binary_fill_holes(~out),iterations=3); fl,_=ndi.label(fig); fc=np.bincount(fl.ravel()); fc[0]=0
    ids=sorted(np.argsort(fc)[-4:],key=lambda i:ndi.center_of_mass(fl==i)[1])
    # grey left inside an outline (between legs, under an arm) is background too, when it is flat and touches the white border
    white=ndi.binary_dilation((g>232)&(sat<16),iterations=5)
    for n,i in zip(names,ids):
        m=fl==i; ys,xs=np.where(m); y0,y1,x0,x1=ys.min()-6,ys.max()+7,xs.min()-6,xs.max()+7; m=m[y0:y1,x0:x1]
        hl,hk=ndi.label(flat[y0:y1,x0:x1]&m); hc=np.bincount(hl.ravel(),minlength=hk+1)
        for h in range(1,hk+1):
            if hc[h]<1500: continue
            hm=hl==h; ring=ndi.binary_dilation(hm,iterations=9)&~ndi.binary_dilation(hm,iterations=4); wr=white[y0:y1,x0:x1][ring].mean()
            if wr>.8: m&=~ndi.binary_dilation(hm,iterations=4); print(f"  {n}: opened a gap of {hc[h]} px (white ring {wr:.2f})")
        c=a[y0:y1,x0:x1].copy(); H,W=m.shape
        if "dad" in f: # match Nadia's printed dot texture on the grey parts
            yy,xx=np.mgrid[0:H,0:W]; d=(np.cos((xx+yy)*2*np.pi/7.4)*np.cos((xx-yy)*2*np.pi/7.4)); L=c.mean(-1); s=np.clip(1-(c.max(-1)-c.min(-1))/30,0,1)*np.clip((235-L)/60,0,1)*np.clip(L/50,0,1); c=np.clip((c-128)*1.05+128+(d*13*s)[...,None],0,255)
        al=edge(ndi.binary_erosion(m,iterations=2),1.3); P=lambda p:(p[0]*K-x0,p[1]*K-y0)
        yy,xx=np.mgrid[0:H,0:W]; parts={}; body=np.ones((H,W),np.float32); R={"w":W,"h":H}
        if n in HEAD:
            cut,pv=HEAD[n]; cy=cut*K-y0; parts["head"]=np.clip((cy+34-yy)/3,0,1); body=np.clip((yy-cy)/3,0,1); R["head"]=[round(v,1) for v in P(pv)]
        if n=="dad_kneel":
            pi=Image.new("L",(W,H),0); ImageDraw.Draw(pi).polygon([P(p) for p in ARM],fill=255); am=np.asarray(pi)>0; parts["arm"]=edge(am,1); body=1-edge(ndi.binary_erosion(am,iterations=2)&(np.hypot(xx-P((408,602))[0],yy-P((408,602))[1])>46),1); R["arm"]=[round(v,1) for v in P((408,602))]
        for k,v in {**parts,"body":body}.items(): Image.fromarray(np.dstack([c,al*v*255]).clip(0,255).astype("uint8")).save(f"{O}{n}_{k}.png")
        Image.fromarray(np.dstack([c,al*255]).clip(0,255).astype("uint8")).save(f"{O}{n}.png")
        R["at"]=[int(x0),int(y0)]; rig[n]=R; print(n,W,H,"filled",round(m.mean(),2))
json.dump(rig,open(O+"rig.json","w"),indent=1)
S=Image.new("RGB",(2400,1240),(52,64,84)); x=10
for j,n in enumerate(rig):
    i=Image.open(f"{O}{n}.png"); i.thumbnail((580,600)); S.paste(i,(10+(j%4)*598,10+(j//4)*618),i)
S.save(sys.argv[1])
