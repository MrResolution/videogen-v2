"""Ep01 full soundtrack: the existing voiceover (untouched), an original code-made piano score, and foley.
Run from the project root:  python3 episodes/ep01-the-snowball/build/full/mix_full.py
Writes public/ep01/audio/ep01-full-mix.wav (48 kHz stereo, -16 LUFS). Cue times match story.tsx / explain.tsx."""
import json, numpy as np, scipy.signal as sig, subprocess as sp
from functools import lru_cache
from scipy.io.wavfile import write
S=json.load(open(__file__.replace("mix_full.py","speed.json")))["speed"]; TAG="" if S==1 else f"-{round(S*100)}" # pace; cues below stay in story seconds
R=48000; L=331.0/S; N=int(L*R); rng=np.random.default_rng(1)
VO="public/ep01/audio/ep01-vo-full.mp3"; OUT=f"public/ep01/audio/ep01-full-mix{TAG}.wav"
voice=np.frombuffer(sp.run(["ffmpeg","-loglevel","error","-i",VO,*([] if S==1 else ["-af",f"atempo={S}"]),"-ac","1","-ar",str(R),"-f","f32le","-"],stdout=sp.PIPE,check=True).stdout,"<f4").astype(np.float64)
voice=np.pad(voice,(0,max(0,N-len(voice))))[:N]; voice=voice/np.max(np.abs(voice))*.71
fx=np.zeros(N)
def add(arr,t,s,g=1.):
    i=round((t/S if arr is fx else t)*R)
    if 0<=i<len(arr): arr[i:i+len(s)]+=g*s[:len(arr)-i]
def noise(d,lo,hi):
    z=sig.sosfilt(sig.butter(2,[lo,hi],fs=R,btype="band",output="sos"),rng.normal(size=int(d*R))); return z/(z.std()+1e-9)
@lru_cache(None)
def piano(m,d):
    f=440*2**((m-69)/12); t=np.arange(int((d+1)*R))/R; w=0
    for i,a in enumerate([1,.37,.17,.098,.049,.043,.025],1):
        q=2*np.pi*f*i*(1+.00008*(i*i-1))*t
        w=w+a*(np.sin(q)+.46*np.sin(q*1.0016+.04)+.26*np.sin(q*.9989))*np.exp(-t*(.62+.65*(i-1))*(f/400)**.43)
    return (w+.12*noise(len(t)/R+.001,320,2200)[:len(t)]*np.exp(-t*52))*(1-np.exp(-t*160))*np.exp(-np.maximum(0,t-d)*9)
@lru_cache(None)
def bell(m,d=2.2):
    f=440*2**((m-69)/12); t=np.arange(int(d*R))/R
    return (np.sin(2*np.pi*f*t)+.3*np.sin(2*np.pi*f*4.01*t)*np.exp(-t*6))*np.exp(-t*2.2)*(1-np.exp(-t*400))
# ---------------- score: one theme, re-coloured per chapter (3/4, 76 bpm) ----------------
B=60/(76*S); MAJ=[(41,[65,69,72,77]),(40,[64,67,72,76]),(38,[62,65,69,74]),(34,[62,65,70,74]),(41,[65,69,72,77]),(36,[64,67,72,76]),(34,[62,65,70,74]),(41,[65,69,72,77])]
MIN=[(38,[62,65,69,74]),(34,[62,65,70,74]),(43,[62,67,70,74]),(33,[61,64,69,73])]
# (start, end, chords, level, bass, bells, pulse)
CH=[(23.9,31.1,MAJ,.95,1,0,0),(31.1,40.3,MAJ,.85,1,1,0),(40.3,61.8,MAJ,.7,.8,0,0),(61.8,66.4,MAJ,.6,.5,0,1),(67.6,74.7,MIN,.75,1,0,0),(74.7,79.4,MAJ,.65,.6,0,0),(79.4,88.9,MAJ,.55,.7,1,0),
    (88.9,106.9,MAJ,.75,1,0,1),(114.95,128.0,MAJ,1.0,1,1,0),(128.1,155.9,MAJ,.6,.5,0,1),(155.9,169.3,MAJ,.75,1,0,0),(169.3,186.9,MAJ,.55,.5,0,1),(186.9,196.6,MIN,.55,.8,0,0),(196.6,205.6,MAJ,.6,.6,0,1),
    (205.6,209.7,MAJ,.85,1,0,1),(209.7,219.8,MIN,.65,1,0,1),(219.8,247.2,MAJ,.6,.6,0,1),(247.2,259.1,MAJ,.7,.8,0,1),(259.1,276.6,MIN,.6,1,0,1),(276.6,283.6,MAJ,.65,.7,0,1),(287.4,293.9,MAJ,.8,1,0,1),(293.9,302.0,MAJ,.85,1,1,0),(302.0,330.4,MAJ,.75,.9,0,1)]
music=np.zeros(N); PAT=[0,1,2,3,2,1]
for a,b,pr,lv,bs,bl,pu in CH:
    a/=S; b/=S
    seg=np.zeros(N); t=a+.05; k=0
    while t<b-.4:
        root,c=pr[k%len(pr)]
        add(seg,t,piano(root,B*3),.55*bs); add(seg,t,piano(root+12,B*3),.25*bs)
        for i,j in enumerate(PAT):
            if t+i*B/2<b-.15: add(seg,t+i*B/2+rng.uniform(0,.008),piano(c[j]+(12 if pu and i%2==0 else 0),B*1.4),(.42 if i==0 else .3)*rng.uniform(.88,1.04))
        if bl:
            for i,n in enumerate((c[3]+12,c[2]+12,c[3]+12)): add(seg,t+i*B,bell(n),.12)
        if pu:
            for i in range(3): add(seg,t+i*B,noise(.05,3000,9000)*np.exp(-np.arange(int(.05*R))/R*90),.012)
        t+=B*3; k+=1
    i0,i1=int(a*R),min(N,int((b+.9)*R)); e=np.zeros(N); e[i0:i1]=1; n=int(.9*R); e[i1-n:i1]=np.linspace(1,0,n); e[i0:i0+int(.04*R)]=np.linspace(0,1,int(.04*R))
    music+=seg*e*lv
def spatial(s,decay=3.3,length=2.4):
    ir=noise(length,180,5200)*np.exp(-np.arange(int(length*R))/R*decay); return sig.fftconvolve(s,ir/np.linalg.norm(ir))[:len(s)]
music+=.4*spatial(music)
# ---------------- foley ----------------
T=np.arange(N)/R
wind=noise(L,90,900)[:N]*.010+noise(L,1500,4200)[:N]*.0016; env=np.zeros(N)
for a,b,g in [(0,16.4,1),(16.4,18.2,.35),(18.2,19,.8),(23.6,31.1,.75),(31.1,40.2,.35),(40.2,45.2,.45),(155.9,160.4,.7),(293.9,303.2,.4)]: env[int(a*R/S):int(b*R/S)]=g
fx+=wind*(.65+.35*np.sin(T*.69)*np.sin(T*.23+1))*sig.sosfiltfilt(sig.butter(1,1.2,fs=R,output="sos"),env)
def tick(t,g=.08,f=1650):
    x=np.arange(int(.35*R))/R; add(fx,t,(np.sin(2*np.pi*f*x)*np.exp(-x*30)+.5*np.sin(2*np.pi*f*2.01*x)*np.exp(-x*45))*g)
def slap(t,g=1.): # paper landing on a table
    x=np.arange(int(.16*R))/R; add(fx,t,(noise(.16,250,2600)*np.exp(-x*46)*.034+np.sin(2*np.pi*95*x)*np.exp(-x*34)*.055)*g)
def whoosh(t,d=.6,g=.026,lo=400,hi=4200): z=noise(d,lo,hi); v=np.arange(len(z))/len(z); add(fx,t,z*g*np.sin(v**.7*np.pi)**2)
def coin(t,g=.03):
    x=np.arange(int(.3*R))/R; add(fx,t,sum(np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,d in ((3150,24),(4720,30),(6890,40)))*g*.5)
def pluck(t,m=84,g=.035): add(fx,t,piano(m,.5),g)
def boom(t,g=.12): x=np.arange(int(1.6*R))/R; add(fx,t,np.sin(2*np.pi*(38+26*np.exp(-x*9))*x)*np.exp(-x*3.2)*g)
def rumble(a,b,g=.012,up=True):
    d=(b-a)/S; x=np.arange(int(d*R))/R; z=noise(d,60,500)*(.5+.5*np.abs(np.sin(x*14.5)))*g+noise(d,900,3000)*g*.1; e=(x/d)**.8 if up else np.ones_like(x); add(fx,a,z*e*np.clip((d-x)/.25,0,1))
def shimmer(a,b,g=.005): x=np.linspace(0,1,int((b-a)/S*R)); add(fx,a,noise((b-a)/S,2500,9000)[:len(x)]*g*x**2)
for t0 in (1.6,3.0):
    for h,g in ((0,.05),(.06,.03),(.13,.04)): add(fx,t0+h,noise(.05,1800,7000)*np.exp(-np.arange(int(.05*R))/R*120),g)
for t in (18.95,23.6,45.2,61.6,66.25,74.7,79.3,88.8,106.8,117.4,133.8,155.9,169.2,186.8,196.6,205.5,223.6,247.2,287.35,315.9): whoosh(t-.05)         # paper wipes
for t in (8.12,12.3,19.18,20.5,22.84,89.8,94.08,101.6,104.8,110.98,114.94,134.5,135.74,138.06,141.68,143.72,151.35,155.0,170.14,176.72,180.9,182.1,198.4,203.44,204.5,206.5,206.86,207.22,207.58,209.75,215.3,216.14,223.8,233.02,235.7,244.8,247.35,255.2,259.25,265.02,269.8,279.76,287.74,289.04,290.22,291.18): slap(t)
for t in (8.12,12.3,51.28,89.8,101.6,104.8,138.06,143.72,151.35,255.2,303.72,319.0): tick(t+.03)
for t in (19.86,19.98,21.08,21.2,85.7,85.82): whoosh(t,.16,.05,900,7000)                                  # marker strikes
for t in (21.72,31.82,32.6,34.18,40.55,41.0,45.42,61.92,100.74,103.5,235.0,238.5,263.6,275.55,294.3,295.6,297.0,316.3,316.7): slap(t+.12,.6)  # puppets landing
for t in (36.35,36.8,37.25): boom(t+.2,.05)
shimmer(16.6,18.25); [add(fx,18.22,piano(m,2.4),.05) for m in (41,48,57)]; tick(18.22,.1,1320)
slap(24.22,1.4); rumble(24.0,31.0,.014); whoosh(30.4,.9,.04); whoosh(35.2,.7,.03)
for t in (46.1,46.45,46.9): pluck(t,79+int((t-46)*6))
for i in range(5): coin(51.5+.8*i+.5)
for i in range(13): pluck(57.0+.14*i,72+[0,2,4,7,9][i%5]+12*(i//5),.014)
for i,t in enumerate(np.cumsum([.62,.55,.48,.4,.33,.27,.22,.18,.15,.12,.1,.09,.08,.07,.07,.06,.06])+61.95): tick(t,.022,900 if i%2 else 1100)
boom(67.72,.17); boom(283.65,.14); [whoosh(t,1.1,.02,900,6000) for t in (70.9,71.5,72.2,284.3,307.3,307.9)]; x=np.arange(int(1.3*R))/R; add(fx,67.7,np.sin(2*np.pi*np.cumsum(520*np.exp(-x*1.5))/R)*np.exp(-x*1.6)*.022)
boom(69.6,.07)
for i in range(3): coin(75.7+.84*i)
for i in range(5): coin(77.7+.42*i)
slap(77.75); [slap(t+.15) for t in (82.68,83.5,84.36)]; whoosh(87.2,.7,.02)
for i in range(33): coin(94.2+((i+1)/33.99)*5.3+.2,.016)
for i in range(10): coin(101.3+.09*i,.018)
for i in range(33): coin(103.8+.0515*i,.013)
shimmer(110.98,112.3,.004); shimmer(114.94,116.1,.006); [add(fx,116.15,piano(m,2.6),.055) for m in (41,53,60,65,69)]; tick(116.15,.1,1320)
shimmer(118,121.3,.004); boom(126.62,.09); tick(126.62,.06,900)
shimmer(130.3,131.3,.005); shimmer(131.9,133.1,.007)
for i in range(30): pluck(148.2+3.1*(i+1)/30.99,60+[0,2,4,5,7,9,11][i%7]+12*(i//7)//2,.012)
rumble(155.9,160.5,.016); rumble(166.3,167.5,.014); rumble(167.5,169.3,.016)
for i in range(3): slap(180.4+.13*i,.7)
for i in range(10): pluck(187.1+.13*i,69+[3,10,6,1,9,0,11,8,2,10][i],.014)
pluck(202.3,81); pluck(202.45,86)
rumble(210.6,217.0,.02); boom(217.1,.14); whoosh(219.85,.35,.05,1200,8000); boom(219.95,.1); pluck(221.2,77); pluck(221.32,84)
for i in range(9): tick(228.37+.24*i,.02,2100)
whoosh(230.2,.5,.02); shimmer(235.6,236.8,.004)
for i in range(3): coin(239.5+.22*i); coin(242.6+.4*i)
coin(244.9,.05); coin(245.0,.04)
for i in range(3): coin(251.05+1.5*i)
rumble(248,254.7,.004,False)
for i in range(15): tick(256.95+.113*i,.018,1400+40*i)
rumble(268.9,272.8,.008,False); [add(fx,268.9+.2*i,noise(.15,1500,6000)*np.hanning(int(.15*R)),.012) for i in range(19)]; boom(274.2,.1); shimmer(278.2,281.6,.004)
whoosh(303.05,.9,.03); [add(fx,303.75,piano(m,2.6),.045) for m in (53,60,65,69,72)]; pluck(313.6,84); pluck(318.02,79); tick(319.0,.07,2400); pluck(319.1,86,.04); pluck(323.5,81)
# ---------------- mix ----------------
duck=np.clip(sig.fftconvolve(np.abs(voice),np.ones(R//2)/(R//2),mode="same")*21,0,1)
bed=music*.05*(1-.45*duck); fxs=fx*(1-.25*duck); wet=.18*spatial(fxs,4,1.4)
st=np.stack([voice+bed+fxs+wet,voice+np.roll(bed,int(.012*R))+fxs+np.roll(wet,int(.009*R))],1); fo=int(.8*R); st[-fo:]*=np.linspace(1,0,fo)[:,None]
RAW=OUT.replace(".wav","-raw.wav"); write(RAW,R,(st/np.max(np.abs(st))*.9).astype("f"))
sp.run(["ffmpeg","-y","-loglevel","error","-i",RAW,"-af","loudnorm=I=-16:TP=-1.8:LRA=9","-ar","48000",OUT],check=True)
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); sp_=duck>.6
print(f"while speaking: voice {db(voice[sp_]):.1f} dB, music {db(bed[sp_]):.1f} dB, effects {db(fxs[sp_]):.1f} dB; effects peak {20*np.log10(np.abs(fxs).max()):.1f}, voice peak {20*np.log10(np.abs(voice).max()):.1f}")
for n,t0,t1 in (("before statements",109.0,110.0),("pause before Maya",112.6,113.0),("nothing",286.6,287.3)): i=slice(int(t0*R/S),int(t1*R/S)); print(f"{n}: music {db(bed[i]):.0f} dB")
