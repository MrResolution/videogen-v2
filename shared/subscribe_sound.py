"""Sound for the subscribe pop-up (7.4 s). Matches at=0.4, click=2.5, bell=3.9, off=6.2. Run from the project root."""
import numpy as np, scipy.signal as sig
from scipy.io.wavfile import write
R=48000; a=np.zeros(int(7.4*R)); rng=np.random.default_rng(3)
def add(t,s): i=int(t*R); a[i:i+len(s)]+=s[:len(a)-i]
nz=lambda d,lo,hi:(lambda z:z/z.std())(sig.sosfilt(sig.butter(2,[lo,hi],fs=R,btype="band",output="sos"),rng.normal(size=int(d*R))))
def paper(t,d,g): x=np.linspace(0,1,int(d*R)); add(t,nz(d,900,7500)[:len(x)]*(.6+.4*np.abs(np.sin(x*38)))*np.sin(np.pi*x**.7)**1.5*g)
def click(t): x=np.arange(int(.06*R))/R; add(t,(nz(.06,1500,7000)[:len(x)]*np.exp(-x*190)*.5+np.sin(2*np.pi*210*x)*np.exp(-x*90)*.5)*.22)
def ding(t,f,g,d=2.2): x=np.arange(int(d*R))/R; add(t,sum(k*np.sin(2*np.pi*f*m*x)*np.exp(-x*q) for k,m,q in ((1,1,2.4),(.42,2.0,3.6),(.3,2.99,6),(.16,5.2,13)))*(1-np.exp(-x*1500))*g)
paper(.42,.55,.030); paper(.66,.75,.036); click(2.5); add(2.5,np.zeros(1)); click(3.9); ding(3.93,1174.66,.15); ding(4.08,1567.98,.12); paper(6.18,.6,.034)
a=np.tanh(a*1.1)*.8; write("public/shared/subscribe.wav",R,np.stack([a,a],1).astype("f")); print("peak dB",round(20*np.log10(np.abs(a).max()),1))
