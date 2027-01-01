# a small orchestra to write with: real recordings (VSCO 2 Community Edition, CC0, github.com/sgossner/VSCO-2-CE), placed on a stage, one hall round them
import numpy as np,soundfile as sf,glob,re,functools
from scipy.signal import fftconvolve,butter,sosfilt,resample_poly
V='/home/claude/vsco/'; SR=44100; NN={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}
@functools.lru_cache(400)
def load(f):
    a,r=sf.read(f,always_2d=True,dtype='float32'); a=a[:,:2] if a.shape[1]>1 else np.repeat(a,2,1)
    if r!=SR: a=resample_poly(a,SR,r,axis=0).astype(np.float32)
    m=np.abs(a).max(1); p=m.max(); i=int(np.argmax(m>p*.06)); return a[max(0,i-int(.012*SR)):]
def f0(a):
    x=a[int(.25*SR):int(.25*SR)+32768].mean(1)
    if len(x)<8192: x=a[:32768].mean(1)
    x=x*np.hanning(len(x)); S=np.abs(np.fft.rfft(x,1<<18)); ac=np.fft.irfft(S**2); lo,hi=int(SR/1400),int(SR/28); k=lo+int(np.argmax(ac[lo:hi]/ac[0]*(1-np.arange(lo,hi)/hi*.12))); return SR/k
def rms(a): x=a[:int(1.2*SR)]; e=np.sqrt((x**2).mean(1)+1e-12); return float(np.sqrt((x[e>e.max()*.1]**2).mean())+1e-9)
class I:
    def __init__(s,pat,off=None,pan=0,w=.6,wet=.3,gain=1.,at=.0):
        s.n={}; s.pan,s.w,s.wet,s.g,s.at=pan,w,wet,gain,at
        for f in sorted(glob.glob(V+pat)):
            m=re.search(r'_([A-G])(#?)(-?\d)(?:_|\.)(?:v(\d))?',f.split('/')[-1]); 
            if not m: continue
            k=NN[m[1]]+bool(m[2])+12*(int(m[3])+1); s.n.setdefault(k,{}).setdefault(int(m[4] or 1),[]).append(f)
        if off is None:
            D=[]
            for k in list(s.n)[:14]:
                f=f0(load(s.n[k][max(s.n[k])][0])); D.append(round((69+12*np.log2(f/440)-k)/12)*12)
            off=int(np.median(D)); s.D=D
        s.off=off; s.n={k+off:v for k,v in s.n.items()}; s.rr=0
    def get(s,m,vel):   # nearest recorded note, at the nearest loudness
        k=min(s.n,key=lambda q:(abs(q-m),q)); L=sorted(s.n[k]); l=L[min(len(L)-1,int(vel*len(L)))]; F=s.n[k][l]; s.rr+=1; a=load(F[s.rr%len(F)]); r=2**((m-k)/12); 
        if r!=1: n=int(len(a)/r); x=np.arange(n)*r; i=x.astype(int).clip(0,len(a)-2); u=(x-i)[:,None].astype(np.float32); a=a[i]*(1-u)+a[i+1]*u
        return a/rms(a)*.1
def st(a,pan,w):
    m=a.mean(1); d=(a[:,0]-a[:,1])/2; L,R=m+d*w,m-d*w; g=(pan+1)*np.pi/4; return np.stack([L*np.cos(g)*1.41,R*np.sin(g)*1.41],1)
def long(a,n):   # hold a note longer than it was recorded, crossfading over itself
    if len(a)>=n: return a[:n]
    s=int(len(a)*.28); e=int(len(a)*.82); x=int(min(.35*SR,(e-s)*.4)); seg=a[s:e]; o=a[:e].copy(); f=np.sin(np.linspace(0,np.pi/2,x))[:,None].astype(np.float32)
    while len(o)<n: o=np.concatenate([o[:-x],o[-x:]*f[::-1]+seg[:x]*f,seg[x:]])
    return o[:n]
class Mix:
    def __init__(s,sec): s.N=int(sec*SR); s.d=np.zeros((s.N,2),np.float32); s.r=np.zeros((s.N,2),np.float32)
    def put(s,a,t,g=1.,pan=0,w=.6,wet=.3):
        i=int(t*SR); a=st(a,pan,w)*g
        if i<0: a=a[-i:]; i=0
        n=min(len(a),s.N-i); 
        if n>0: s.d[i:i+n]+=a[:n]; s.r[i:i+n]+=a[:n]*wet
    # a note: when, pitch, how long, loudness; swell=(from,to) for a crescendo
    def note(s,ins,t,m,d,v=.6,swell=None,att=.01,rel=.18,g=1.):
        n=int((d+rel)*SR); a=long(ins.get(m,v),n).copy(); k=len(a); e=np.ones(k,np.float32); x=max(1,int(att*SR)); e[:x]=np.linspace(0,1,x); r=int(rel*SR); q=max(0,int(d*SR)); 
        if q<k: e[q:]*=np.linspace(1,0,k-q)**1.6
        if swell: z=np.linspace(0,1,max(1,min(q,k))); c=swell[0]+(swell[1]-swell[0])*z**1.8; e[:len(c)]*=c; e[len(c):]*=swell[1]
        s.put(a*e[:,None],t-ins.at,g*ins.g*(.25+.95*v**1.5),ins.pan,ins.w,ins.wet)
    def chord(s,ins,t,ms,d,v=.6,**k): [s.note(ins,t+.006*i,m,d,v,**k) for i,m in enumerate(ms)]
    def cut(s,t,fade=.03):   # everything stops here, hall included
        for b in (s.d,s.r): i=int(t*SR); n=int(fade*SR); b[i:i+n]*=np.linspace(1,0,n)[:,None]; 
    def hall(s,cuts=(),T=2.3,g=.9,seed=3):
        r=np.random.RandomState(seed); n=int(T*1.25*SR); t=np.arange(n)/SR; out=s.d.copy()
        for c in (0,1):
            x=r.randn(n); lo=sosfilt(butter(2,900,'low',fs=SR,output='sos'),x)*1.6; hi=sosfilt(butter(1,[900,5200],'band',fs=SR,output='sos'),x); ir=(lo*np.exp(-6.9*t/T)+hi*np.exp(-6.9*t/(T*.62)))*np.minimum(1,t/.018); ir[:int(.014*SR)]=0
            for k,(a,z) in enumerate([(.011,.5),(.019,.42),(.029,.36),(.041,.28)]): ir[int((a+c*.003)*SR)]+=z*14
            ir/=np.sqrt((ir**2).sum()); w=fftconvolve(s.r[:,c],ir)[:s.N]
            w=sosfilt(butter(2,110,'high',fs=SR,output='sos'),w)
            for q,f in cuts: i=int(q*SR); m=int(f*SR); w[i:i+m]*=np.linspace(1,0,m); j=min(s.N,i+int(T*SR)); k0=i+m; w[k0:j]*=np.linspace(0,1,j-k0)**3 if j>k0 else 1
            out[:,c]+=(w*g).astype(np.float32)
        return out
def one(f,dur=None,rate=1.,fade=.2):
    a=load(f if f[0]=='/' else V+f)
    if rate!=1: n=int(len(a)/rate); x=np.arange(n)*rate; i=x.astype(int).clip(0,len(a)-2); u=(x-i)[:,None].astype(np.float32); a=a[i]*(1-u)+a[i+1]*u
    a=a/(np.abs(a).max()+1e-9)*.5
    if dur: a=a[:int(dur*SR)].copy(); k=min(len(a),int(fade*SR)); a[-k:]*=np.linspace(1,0,k)[:,None]
    return a
def master(x,ceil=.9,drive=1.):
    x=x*drive; e=np.abs(x).max(1); from scipy.ndimage import maximum_filter1d,uniform_filter1d
    g=np.minimum(1,ceil/np.maximum(maximum_filter1d(e,int(.01*SR)),1e-6)); g=uniform_filter1d(g,int(.008*SR)); return np.clip(x*g[:,None],-ceil,ceil)
