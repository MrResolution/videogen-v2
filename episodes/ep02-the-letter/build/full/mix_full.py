"""Ep02 full soundtrack: the recorded voice (sped up, pitch kept), the original score "Pencil Marks", and foley.
Run from the project root: python3 episodes/ep02-the-letter/build/full/mix_full.py -> public/ep02/audio/ep02-full-mix.wav
Cues are story seconds (words.json); everything is placed at t / S."""
import json, os, re, numpy as np, scipy.signal as sig, subprocess as sp
from functools import lru_cache
from scipy.io.wavfile import write
HERE=os.path.dirname(os.path.abspath(__file__)); S=json.load(open(HERE+"/speed.json"))["speed"]; R=48000; END=408.; L=END/S; N=int(L*R); T=np.arange(N)/R; TS=T*S; rng=np.random.default_rng(7)
VO="public/ep02/audio/ep02-vo-full.mp3"; OUT="public/ep02/audio/ep02-full-mix"+("" if S==1.15 else f"-{round(S*100)}")+".wav"
voice=np.frombuffer(sp.run(["ffmpeg","-loglevel","error","-i",VO,"-af",f"atempo={S}","-ac","1","-ar",str(R),"-f","f32le","-"],stdout=sp.PIPE,check=True).stdout,"<f4").astype(float)
voice=np.pad(voice,(0,max(0,N-len(voice))))[:N]
# even out his quietest lines a little, so the soft story parts stay audible on a phone
e=np.sqrt(sig.fftconvolve(voice**2,np.ones(int(.4*R))/int(.4*R),mode="same").clip(0)+1e-9); ref=np.percentile(e[e>.01],70); g=np.clip((ref/np.maximum(e,.012))**.35,.8,1.7); voice=voice*sig.sosfiltfilt(sig.butter(1,1.5,fs=R,output="sos"),g); voice=np.tanh(voice/np.abs(voice).max()*1.35)/np.tanh(1.35)*.71
hz=lambda m:440*2**((m-69)/12)
def add(a,t,s,g=1.): # t in real seconds
    i=round(t*R)
    if 0<=i<len(a): a[i:i+len(s)]+=g*s[:len(a)-i]
def noise(d,lo,hi): z=sig.sosfilt(sig.butter(2,[lo,hi],fs=R,btype="band",output="sos"),rng.normal(size=int(d*R))); return z/(z.std()+1e-9)
@lru_cache(None)
def felt(m,d):
    f=hz(m); t=np.arange(int((d+1.6)*R))/R; w=0
    for i,a in enumerate([1,.3,.11,.05,.022],1):
        q=2*np.pi*f*i*(1+.00007*(i*i-1))*t; w=w+a*(np.sin(q)+.4*np.sin(q*1.0013+.05))*np.exp(-t*(.55+.75*(i-1))*(f/400)**.4)
    return (w+.05*noise(len(t)/R+.001,200,1400)[:len(t)]*np.exp(-t*45))*(1-np.exp(-t*95))*np.exp(-np.maximum(0,t-d)*4)
@lru_cache(None)
def box(m,d=2.8):
    f=hz(m); t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f*t)*np.exp(-t*2.1)+.35*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.16*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*13))*(1-np.exp(-t*900))
@lru_cache(None)
def strings(m,d,att=.8,rel=1.1,bright=1500):
    f=hz(m); n=int((d+rel)*R); t=np.arange(n)/R; w=np.zeros(n)
    for k in range(4):
        vib=1+.0032*np.sin(2*np.pi*(4.9+.25*k)*t+k*1.7)*np.clip(t,0,1); ph=2*np.pi*np.cumsum(f*(1+(k-1.5)*.002)*vib)/R+k*2.1
        for h in range(1,8): w+=np.sin(ph*h)/h*(.92**h)
    return sig.sosfilt(sig.butter(2,bright,fs=R,output="sos"),w)/4*np.minimum(1,t/att)**1.3*np.where(t>d,np.exp(-(t-d)*3.2/rel),1)
@lru_cache(None)
def pluck(m,d=.5): f=hz(m); t=np.arange(int(d*R))/R; return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.12*np.sin(6*np.pi*f*t))*np.exp(-t*8.5)*(1-np.exp(-t*500))
pno,mb,st=np.zeros(N),np.zeros(N),np.zeros(N); b=.84/S # one bar follows the pace, so the five height marks stay on the beat
D,A_,Bm,G_,Em,Fs=(38,(62,66,69,74)),(37,(61,64,69,73)),(35,(62,66,71,74)),(43,(62,67,71,74)),(40,(64,67,71,76)),(42,(61,66,70,73))
MAJ=[D,A_,Bm,G_]; MIN=[Bm,G_,Em,Fs]; EXP=[D,Bm,G_,A_]
def bed(a,z,chords,lv=1.,pulse=0.,pad=.6,dens=8,beats=4):
    """chords over [a,z] in story seconds; dens = arpeggio notes per bar, pulse = light plucked eighths"""
    t,z=a/S,z/S; k=0
    while t<z-.5:
        root,c=chords[k%len(chords)]; d=min(beats*b,z-t)
        add(pno,t,felt(root,d),.36*lv); add(pno,t,felt(root+12,d),.16*lv)
        for i in range(dens):
            tt=t+i*beats*b/dens
            if tt<z-.2: add(pno,tt+rng.uniform(0,.012),felt(c[(0,1,2,3,2,1,2,1)[i%8]],1.1),.15*lv*rng.uniform(.85,1.05))
        if pulse:
            for i in range(beats*2):
                if t+i*b/2<z-.15: add(pno,t+i*b/2,pluck(c[(0,2,1,3)[i%4]]+12),.085*pulse*(1 if i%2==0 else .6))
        if pad: [add(st,max(0,t-.12),strings(m,round(d,2),.7),q*pad*lv) for m,q in ((root+12,.07),(c[0],.045),(c[2],.045))]
        t+=beats*b; k+=1
MEL=[(0,78,1),(1,81,1),(2,86,1.5),(3.5,85,.5),(4,85,1),(5,81,2),(7,76,1),(8,78,1),(9,83,1),(10,86,1),(11,85,.5),(11.5,83,.5),(12,83,1.5),(13.5,81,.5),(14,79,2)]
def theme(a,lv=1.,upto=16,line=1.,sh=0):
    for p,m,d in MEL:
        if p<upto: add(mb,a/S+p*b,box(m+sh),.155*lv); add(st,a/S+p*b-.06,strings(m-12+sh,round(d*b,2),.22,.5,2300),.05*lv*line)
def night(a,notes,lv=1.,low=(47,54,62),d=None,pad=1.):
    for dt,m,g in notes: add(pno,a/S+dt,felt(m,2.8),g*lv)
    if d: [add(st,a/S,strings(m,round(d/S,2),1.5,1.2,750),.045*lv*pad) for m in low]
Q=[(0,47,.3),(.75,66,.26),(1.5,74,.26),(2.25,43,.3),(3.0,66,.24),(3.75,73,.24)]
night(.5,Q,1,d=7.4); night(5.9,[(0,47,.26),(.8,69,.2),(1.6,66,.18)],.9)
night(8.9,[(0,35,.34),(0,47,.2),(2.0,62,.16),(3.0,61,.16)],1,(35,47,54),8.0,.9); add(st,13.5/S,strings(58,2.2,.05,1.4,1600),.05)
bed(17.3,28.3,[Bm,G_,D,A_],.62,.35,.6); [add(mb,17.9/S+i*.42*3/S,box(m),.07) for i,m in enumerate((78,81,86,85,81,78,83))]
for m,g in ((26,.5),(38,.45),(50,.25),(57,.2),(62,.2)): add(pno,28.5/S,felt(m,2.4),g)
night(30.1,[(0,47,.26),(.6,66,.2),(1.2,74,.2)],.9); [add(mb,32.2/S+i*.16,box(m),.05+.012*i) for i,m in enumerate((62,66,69,73,74,78,81))]; [add(st,31.6/S,strings(m,1.7,1.6,.5,1800),.06) for m in (57,64)]
# the memory
bed(33.75,52.4,MAJ,1.,0,.95); theme(33.75,.8); theme(33.75+16*b*S,1.,6)
for m,g in ((43,.36),(58,.2),(62,.2),(67,.2)): add(pno,52.65/S,felt(m,2.2),g)
[add(st,52.6/S,strings(m,1.7,.6,.9,1300),.065) for m in (55,58,62)]; add(mb,52.75/S,box(82),.12); add(mb,53.7/S,box(79),.09)
UP=(74,76,78,81,86); GB=.42/S
for i,m in enumerate(UP): t=55.1/S+i*GB; add(mb,t,box(m),.2); add(mb,t,box(m+12),.05); add(pno,t,felt(m-12,1.2),.24)
[add(st,54.9/S,strings(m,2.0,.8,.8,2300),.065) for m in (54,62,69)]
HOME=[(0,35,.32),(0,47,.18),(.73,78,.25),(1.46,81,.23),(2.19,86,.23)]
night(57.4,HOME+[(3.0,38,.34),(3.0,50,.18),(3.03,66,.18),(3.06,69,.18),(3.1,74,.22)],1,(47,54,61),4.2)
bed(62.2,72.6,[Bm,Em],.55,.3,.8,4); add(st,66.8/S,strings(58,1.4,.05,1.4,1700),.05)
bed(72.9,81.7,[Bm,G_,Em,Fs],.72,0,.9,8)
night(82.1,[(0,62,.2),(.9,66,.18),(2.0,69,.18),(3.2,74,.16)],.9,(50,57,62),5.2,.6); [add(mb,x/S,box(m),.07) for x,m in ((89.2,78),(89.9,81),(90.6,86),(91.6,85))]; night(89.0,[(0,50,.24),(0,57,.16)],.9,(50,57),2.8,.6)
night(92.0,[(0,47,.24),(1.4,54,.16)],.9); night(93.9,[(0,35,.32),(1.0,62,.16),(1.9,61,.16),(2.8,59,.16)],1,(35,42,47),5.0)
add(st,97.6/S,strings(47,2.4,2.2,.25,900),.07); add(st,97.6/S,strings(48,2.4,2.2,.25,900),.04)
night(101.0,[(0,66,.18),(.7,69,.18),(1.4,74,.18)],1,(50,57,62),2.6,.7)
bed(104.0,108.9,[D,A_],.75,0,.9); theme(104.0,.75,6,.8); [add(st,108.9/S,strings(m,2.6,.6,1.0,1700),.05) for m in (50,57,66)]; add(mb,109.2/S,box(78),.1); add(mb,111.5/S,box(86),.12)
add(pno,112.5/S,felt(38,2.2),.3); add(pno,113.4/S,felt(74,1.4),.16)
bed(114.6,123.3,[D,G_],.62,.6,.55); bed(123.5,131.4,[Bm,Em],.55,.75,.8,4)
# hold music: the same tune through a telephone
hm=np.zeros(N); a0=131.75/S
for i in range(18): add(hm,a0+i*b/2.6,pluck((62,66,69,74,69,66)[i%6]),.5); add(hm,a0+i*b/2.6,pluck((50,57)[i%2]),.4) if i%3==0 else None
for p,m,d in MEL[:9]: add(hm,a0+p*b/1.3,pluck(m,.7),.6)
hm*=np.interp(TS,[131.6,131.8,135.2,135.45],[0,1,1,0]); hm=np.tanh(sig.sosfilt(sig.butter(4,[380,2700],fs=R,btype="band",output="sos"),hm)*2.2)*.16
for m,g in ((38,.4),(50,.22),(57,.2),(62,.2),(66,.2),(74,.2)): add(pno,136.75/S,felt(m,2.4),g)
[add(st,136.7/S,strings(m,2.0,.5,1.0,2000),.06) for m in (50,57,62,66)]
bed(139.0,150.1,MAJ,.85,.35,.85); theme(139.0,.85,16)
for m,g in ((38,.44),(50,.26),(57,.22),(66,.22),(74,.22)): add(pno,150.5/S,felt(m,2.8),g)
night(152.9,[(0,35,.3),(.8,66,.18),(1.6,74,.16)],.9,(47,54),3.0)
bed(155.9,197.0,EXP,.5,.75,.4,4); [add(pno,197.1/S,felt(m,2.0),.24) for m in (35,47,54,62)]
bed(198.3,203.4,[G_,D],.7,0,.9); [add(mb,(201.6+.35*i)/S,box(m),.09) for i,m in enumerate((74,78,81,86))]
bed(203.5,220.6,[Bm,G_,Em,Fs],.5,.7,.5,4); bed(220.8,240.5,EXP,.52,.8,.4,4); bed(240.8,246.0,[D,G_],.6,.9,.4)
bed(246.4,257.5,[Bm,G_,D,A_],.62,0,.8); bed(257.7,306.0,EXP,.52,.8,.4,4); bed(306.3,327.5,[Bm,Em,G_,Fs],.52,.7,.55,4); bed(327.8,330.4,[D],.55,.4,.5)
# Sofia's birthday, and home
bed(330.7,342.4,MAJ,.9,0,1.); theme(330.7,.95,16); [add(st,342.5/S,strings(m,1.6,.4,1.2,2100),.07) for m in (50,57,62,66)]; add(pno,342.75/S,felt(38,2.4),.36); add(mb,342.75/S,box(86),.14)
bed(344.0,349.4,[Bm,G_],.6,0,.8); bed(349.8,353.2,[D],.7,0,1.); [add(mb,x/S,box(m),.13) for x,m in ((349.9,78),(350.7,81),(351.5,86))]
bed(353.7,381.0,EXP,.72,.8,.6); theme(368.2,.55,14,.6)
bed(381.6,403.0,[G_,D],.5,0,.8,4); [add(pno,403.4/S,felt(m,3.0),.2) for m in (38,50,57,66,74)]
# ---------------- foley ----------------
fx=np.zeros(N); env=lambda *p:np.interp(TS,[x for x,_ in p],[y for _,y in p]); at=lambda t:t/S
def gate(spans,ed=.35):
    o=np.zeros(N)
    for a,z in spans: o=np.maximum(o,np.clip(np.minimum((TS-a)/ed,(z-TS)/ed),0,1))
    return o
NIGHT=[(0,8.6),(23.3,28.4),(30,32.6),(57.3,62),(72.9,87.4),(89,97.6),(100.8,103.9)]; OUTS=[(17.2,23.5),(198.2,203.5)]; MEM=[(33.6,57.2),(103.9,112.1)]
fx+=noise(L,90,500)[:N]*.010*(.7+.3*np.sin(T*.7))*gate(NIGHT)+np.sin(2*np.pi*60*T)*.0035*gate(NIGHT)
fx+=(noise(L,90,900)[:N]*.013+noise(L,1500,4200)[:N]*.002)*(.65+.35*np.sin(T*.69)*np.sin(T*.23+1))*gate(OUTS)
fx+=noise(L,1500,7000)[:N]*.0019*gate(MEM)*(.6+.4*(np.sin(2*np.pi*16*T)>.3))
mk=gate([(48.5,52.8),(104.0,109.0)],.6); fx+=sum(noise(L,f*.8,f*1.25)[:N]*np.clip(sig.sosfiltfilt(sig.butter(1,3.3,fs=R,output="sos"),rng.normal(size=N))*90,0,1.6) for f in (320,520,900))*.0040*mk
def clock(t,g=.026): x=np.arange(int(.05*R))/R; add(fx,t,(noise(.05,1800,6000)*np.exp(-x*170)+np.sin(2*np.pi*1150*x)*np.exp(-x*120))*g)
for a,z in NIGHT+[(97.6,100.7)]:
    for i,t in enumerate(np.arange(a/S+.5,z/S-.2,1.)): clock(t,.03 if i%2 else .022)
def slap(t,g=1.): x=np.arange(int(.16*R))/R; add(fx,at(t),(noise(.16,250,2600)*np.exp(-x*46)*.032+np.sin(2*np.pi*95*x)*np.exp(-x*34)*.052)*g)
def whoosh(t,d=.6,g=.024,lo=400,hi=4200): z=noise(d,lo,hi); v=np.arange(len(z))/len(z); add(fx,at(t),z*g*np.sin(v**.7*np.pi)**2)
def tick(t,g=.07,f=1650): x=np.arange(int(.35*R))/R; add(fx,at(t),(np.sin(2*np.pi*f*x)*np.exp(-x*30)+.5*np.sin(2*np.pi*f*2.01*x)*np.exp(-x*45))*g)
def coin(t,g=.028): x=np.arange(int(.3*R))/R; add(fx,at(t),sum(np.sin(2*np.pi*f*x)*np.exp(-x*d) for f,d in ((3150,24),(4720,30),(6890,40)))*g*.5)
def boom(t,g=.12): x=np.arange(int(1.6*R))/R; add(fx,at(t),np.sin(2*np.pi*(38+26*np.exp(-x*9))*x)*np.exp(-x*3.2)*g)
def scratch(t,d,g=.024): d/=S; x=np.arange(int(d*R))/R; add(fx,at(t),noise(d,2400,8500)[:len(x)]*(.55+.45*np.abs(np.sin(x*41)))*np.sin(np.clip(x/d,0,1)*np.pi)**.5*g)
def paper(t,d=.5,g=.03): x=np.linspace(0,1,int(d*R)); add(fx,at(t),noise(d,900,7500)[:len(x)]*(.6+.4*np.abs(np.sin(x*38)))*np.sin(np.pi*x**.7)**1.5*g)
def click(t): x=np.arange(int(.06*R))/R; add(fx,at(t),(noise(.06,1500,7000)[:len(x)]*np.exp(-x*190)*.5+np.sin(2*np.pi*210*x)*np.exp(-x*90)*.5)*.17)
def ding(t,f,g,d=2.2): x=np.arange(int(d*R))/R; add(fx,at(t),sum(k*np.sin(2*np.pi*f*m*x)*np.exp(-x*q) for k,m,q in ((1,1,2.4),(.42,2.0,3.6),(.3,2.99,6),(.16,5.2,13)))*(1-np.exp(-x*1500))*g)
def creak(t,d=.6,g=.028):
    n=int(d*R); x=np.arange(n)/R; p=(np.diff(np.floor(np.cumsum(38+46*np.sin(x/d*np.pi))/R),prepend=0)>0)*rng.uniform(.4,1,n); y=sum(sig.sosfilt(sig.butter(2,[f*.93,f*1.07],fs=R,btype="band",output="sos"),p) for f in (430,790,1330)); add(fx,at(t),y/np.abs(y).max()*np.sin(x/d*np.pi)**.6*g)
src=open(HERE+"/story.tsx").read()+open(HERE+"/explain.tsx").read(); auto=0
for m in re.finditer(r'<Item[^<]*?at=\{([\d.]+)\}([^<>]*)',src):
    t=float(m[1]); k=m[2]
    if t>1: (slap(t) if 'slap' in k else slap(t+.15,.6)); auto+=1
for m in re.finditer(r'<Lab n="[^"]+" at=\{([\d.]+)\}',src): slap(float(m[1]))
for m in re.finditer(r'<Pup[^<]*? at=\{([\d.]+)\}',src): slap(float(m[1])+.15,.55)
for m in re.finditer(r'\[([\d.]+), "wipe"',src): whoosh(float(m[1])-.05)
for t in (13.55,150.45,184.5,197.1,325.45): tick(t+.03); boom(t,.1)
boom(28.5,.15); boom(66.75,.1); boom(98.9,.08)
creak(36.9); creak(37.5,.4,.018); [creak(92.0+i*.42,.3,.02) for i in range(4)]; click(93.5)
for i in range(7): paper(17.6+i*.42,.35,.016)
paper(21.9,1.2,.05); whoosh(22.6,.8,.05); [tick(18.0+i*.42,.018,1100) for i in range(7)]
[slap(26.75+i*.16) for i in range(4)]; [scratch(32.35+i*.17,.12,.012) for i in range(6)]
y=noise(1.5,350,6000); add(fx,32.2/S,y*(np.linspace(0,1,len(y))**3)*.045)
scratch(43.95,.9,.032); [scratch(55.05+i*.42,.22,.024) for i in range(5)]; [whoosh(t-.3,1.0,.022,300,3000) for t in (33.55,57.2,103.9,112.05)]
[coin(68.6+i*.11) for i in range(6)]; [tick(71.9+i*.25,.05,900) for i in range(3)]; [whoosh(t+1.5,.7,.02) for t in (75.2,76.8,78.0)]
paper(87.75,.6,.045); slap(113.3,1.2); [tick(131.9+i*.5,.02,1900) for i in range(7)]; ding(136.8,1174.66,.05)
scratch(153.0,1.5,.026); scratch(162.0,1.2,.026); [tick(168.3+i*.068,.012,1500+20*i) for i in range(25)]; whoosh(174.6,.7); slap(176.1)
[tick(182.2+i*.056,.01,2200) for i in range(25)]; coin(184.4,.06); [slap(195.05+i*.13) for i in range(1,5)]; [tick(201.6+i*.35,.03,1100) for i in range(4)]
[slap(203.7+i*.13,.6) for i in range(8)]; boom(216.3,.08); boom(219.6,.08); whoosh(225.8,.6,.03); slap(226.4,.8); whoosh(229.8,1.6,.02); ding(236.7,1567.98,.05); [tick(238.4+i*.2,.03,1300-60*i) for i in range(6)]
for a_,c_,b_,o_ in ((240.9,242.95,244.15,245.75),(368.5,370.8,371.9,None)):
    paper(a_+.02,.5,.03); paper(a_+.28,.65,.036); click(c_); click(b_); ding(b_+.03,1174.66,.12); ding(b_+.19,1567.98,.095); paper(o_,.55,.032) if o_ else None
[slap(258.35+i*.22) for i in range(4)]; [slap(261.0+i*.14,.6) for i in range(4)]; scratch(267.1,.6,.03); click(270.0); whoosh(272.6,1.2,.02); whoosh(274.9,1.1,.02)
for t in (260.0,277.6,292.0,306.5): slap(t,1.3); tick(t+.05,.05,1320)
scratch(279.8,.8,.026); [coin(290.7+i*.22,.035) for i in range(5)]; [click(295.7+i*.38) for i in range(4)]; [coin(299.9+i*.62,.03) for i in range(9)]
[add(fx,at(308.8+i*.55),sum(np.sin(2*np.pi*f*np.arange(int(.32*R))/R) for f in (440,480))*np.hanning(int(.32*R))*.018) for i in range(2)]; [tick(317.7+i*.2,.04,900) for i in range(5)]
scratch(337.6,.9,.034); [scratch(t,.12,.01) for t in (337.2,)]; slap(346.0,1.1); ding(348.5,1174.66,.05); [slap(t+.15,.5) for t in (359.7,361.35,361.95,363.1)]
def hall(s,decay=2.3,d=3.0,lo=180,hi=5200):
    o=[]
    for _ in range(2): ir=noise(d,lo,hi)*np.exp(-np.arange(int(d*R))/R*decay); o.append(sig.fftconvolve(s,ir/np.linalg.norm(ir))[:N])
    return np.stack(o,1)
# ---------------- mix ----------------
duck=np.clip(sig.fftconvolve(np.abs(voice),np.ones(R//2)/(R//2),mode="same")*17,0,1)
mus=np.stack([pno+mb*.75+st*.95,pno*.9+mb+st*1.05],1)+hall(pno*.5+mb*.8+st*.7)*.42+hm[:,None]*2.1; lead=gate([(30.9,34),(53.4,59.5),(330.6,331.4),(342.8,344.0)],.5)
bed_=mus*.185*(1-.50*duck)[:,None]*(1+.25*lead)[:,None]; fxs=1.35*(fx[:,None]+hall(fx,5,1.0)*.18)*(1-.25*duck)[:,None]
mx=voice[:,None]+bed_+fxs; mx*=np.interp(TS,[0,.3,405.4,407.9],[0,1,1,0])[:,None]; RAW=OUT.replace(".wav","-raw.wav"); write(RAW,R,(mx/np.abs(mx).max()*.9).astype("f"))
sp.run(["ffmpeg","-y","-loglevel","error","-i",RAW,"-af","loudnorm=I=-16:TP=-1.8:LRA=11","-ar","48000",OUT],check=True); os.remove(RAW)
db=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); sp_=duck>.55
print(f"length {L:.2f} s, {auto} prop sounds; while speaking: voice {db(voice[sp_]):.1f}, music {db(bed_[sp_]):.1f}, effects {db(fxs[sp_]):.1f} dB")
for n,a,z in (("kitchen at night",1,8),("memory",34,52),("he's gone",52.6,54.5),("bill",97.8,100.5),("first price is just hello",109.3,111.6),("hold music",132,135),("explainer",165,195),("birthday",331,342),("disclaimer",382,396)):
    i=slice(int(a/S*R),int(z/S*R)); print(f"  {n}: voice {db(voice[i]):.0f}, music {db(bed_[i]):.0f}, effects {db(fxs[i]):.0f}")
