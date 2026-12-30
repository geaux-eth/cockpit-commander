# Sounds for the big power-ups (Dec 30): the electric shock is GEAUX's own file; the ray, the fire and the shock horn are made here  -> audio/sfx/power/*.mp3
import numpy as np, subprocess, os
from scipy.signal import butter,sosfilt
SR=44100; O='/home/claude/cockpit-commander/audio/sfx/power/'; os.makedirs(O,exist_ok=True); R=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
def flt(x,k,f): return sosfilt(butter(3,np.array(f)/(SR/2),k,output='sos'),x)
def env(x,i,o): x=x.copy(); a,b=int(i*SR),int(o*SR); x[:a]*=np.linspace(0,1,a); x[-b:]*=np.linspace(1,0,b)**1.6; return x
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','/home/claude/audio/sfx/src/'+f,'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).copy()
def save(x,k,p=.85): x=x/np.abs(x).max()*p; subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','1','-ar',str(SR),'-i','-','-b:a','96k',O+k+'.mp3'],input=x.astype(np.float32).tobytes(),check=True); print(k,round(len(x)/SR,2))
shock=load('shock.mp3'); shock/=np.abs(shock).max()
# the ray: half a second of charging up, then a heavy, tearing beam
t=T(.5); f=np.interp(t,[0,.5],[180,1500]); ch=np.sin(2*np.pi*np.cumsum(f)/SR)*.5+np.sin(4*np.pi*np.cumsum(f)/SR)*.25; ch=env(ch*np.linspace(.2,1,len(t))**2,.02,.02)
t=T(4.4); wob=1+.012*np.sin(2*np.pi*7*t)+.006*np.sin(2*np.pi*17*t); ph=np.cumsum(wob)/SR; b=sum(((ph*h*g)%1*2-1)*a for h,g,a in [(55,1,1),(55,1.006,.9),(110,.997,.7),(165,1.003,.4),(220,1.01,.35)]); b=np.tanh(flt(b,'low',2600)*1.6); n=flt(R.standard_normal(len(t)),'band',[1800,7500]); b=b*.8+n*(.22+.1*np.sin(2*np.pi*31*t)); hit=np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.25],[190,42]))/SR)*np.exp(-t*7)*1.6; b=env(b*.62+hit,.004,.35); save(np.concatenate([ch*.5,b]),'ray')
# lightning: three different bites out of his shock, with a crack on the front
for i,(a,d) in enumerate([(.05,.32),(.55,.36),(1.0,.34)]):
    a=min(a,len(shock)/SR-d-.01); x=shock[int(a*SR):int((a+d)*SR)].copy(); t=T(d)[:len(x)]; x=x*1.1+flt(R.standard_normal(len(x)),'high',2500)*np.exp(-t*55)*.8+np.sin(2*np.pi*70*t)*np.exp(-t*16)*.5; save(env(x,.002,.14),f'zap{i+1}')
# the shock horn: a deep blast that drops, with air pushed in front of it
t=T(.62); f=np.interp(t,[0,.08,.62],[150,96,48]); x=np.tanh(sum(np.sin(2*np.pi*np.cumsum(f)/SR*h)*a for h,a in [(1,1),(2,.55),(3,.35),(4.02,.2)])*2.2)*np.exp(-t*4.2)+flt(R.standard_normal(len(t)),'band',[250,1800])*np.exp(-t*8)*.9; save(env(x,.004,.2),'horn')
# fire: a roar that breathes and crackles
t=T(6.6); n=R.standard_normal(len(t)); lo=flt(n,'band',[60,420]); mid=flt(R.standard_normal(len(t)),'band',[420,2600]); fl=flt(R.standard_normal(len(t)),'low',9); fl=1+.55*fl/np.abs(fl).max(); x=(lo/lo.std()*.8+mid/mid.std()*.45)*fl; cr=np.zeros(len(t))
for p in R.integers(0,len(t)-900,190): cr[p:p+900]+=R.uniform(.5,2)*R.standard_normal(900)*np.exp(-np.arange(900)/120)
save(env(np.tanh((x+flt(cr,'high',1500)*1.6)*.42),.12,.5),'fire')
# picking one up: a quick rise that lands on a thump
t=T(.55); f=np.interp(t,[0,.4,.55],[140,880,880]); x=np.sin(2*np.pi*np.cumsum(f)/SR)+.4*np.sign(np.sin(2*np.pi*np.cumsum(f*.5)/SR)); x=flt(x,'low',3500)*np.interp(t,[0,.38,.4,.55],[.15,.9,1,0]); k=int(.38*SR); q=T(.17)[:len(x)-k]; x[k:]+=np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.12],[160,50]))/SR)*np.exp(-q*14)*1.5; save(env(x,.01,.06),'wpget',.8)
# lightning, held back: a heavy hum you feel, with the arc fizzing on top (GEAUX, Dec 30: "we just need a powerful hum")
t=T(7.3); a=.72+.28*np.sin(2*np.pi*7.5*t)*np.sin(2*np.pi*.9*t+1); x=sum(np.sin(2*np.pi*60*h*t+p)*g for h,g,p in [(1,1,0),(2,.95,.4),(3,.5,1.1),(4,.42,2),(6,.22,.7),(9,.12,.2)]); x=np.tanh(x*1.5)*a; fz=flt(R.standard_normal(len(t)),'band',[2600,8200]); sq=np.maximum(0,np.sin(2*np.pi*120*t))**6; g=flt(R.standard_normal(len(t)),'low',14); g=np.clip(g/g.std()*.5+.35,0,1.6)
save(env(x*.72+fz/fz.std()*sq*g*.34,.12,.35),'zhum',.8)
# the saw blades: steel spinning up and cutting air
t=T(.34); x=sum(np.sin(2*np.pi*f*t*(1+.03*np.exp(-t*9))+p)*g*np.exp(-t*d) for f,g,p,d in [(1870,.8,0,9),(2790,.6,1,11),(4130,.45,2,14),(5520,.3,.4,18)]); w=flt(R.standard_normal(len(t)),'band',[900,6000]); w=w/w.std()*(.5+.5*np.sin(2*np.pi*46*t))*np.exp(-t*7)*.55; save(env(x*.5+w,.003,.12),'saw',.75)
# a giant shell leaving the barrel: the crack, the thump and the roll after it
t=T(.85); x=np.tanh(np.sin(2*np.pi*np.cumsum(np.interp(t,[0,.05,.5],[210,70,34]))/SR)*np.exp(-t*4.6)*2.6)+flt(R.standard_normal(len(t)),'low',900)/.2*np.exp(-t*9)*.22+flt(R.standard_normal(len(t)),'high',1800)*np.exp(-t*60)*1.2; save(env(np.tanh(x*1.1),.001,.3),'bigshell',.9)
