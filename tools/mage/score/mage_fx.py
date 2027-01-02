# the sound effects of the Dark Mage's opening: recordings only (GEAUX's own files and the CC0 library), plus wind, steam and a turbine made from noise. Writes fx.wav
import sys; from orch import *; import json
from scipy.signal import sosfiltfilt
T=json.load(open('/home/claude/mage/tl.json')); A0,C0,END=T['A0'],T['C0'],T['END']; L=[A0+q['t'] for q in T['TL']]; at=lambda x:C0+x
U='/mnt/user-data/uploads/'; GA='/home/claude/cockpit-commander/audio/sfx/'; M1='Miscellania Raw/Misc 1/'; PC='Percussion/'; G='VSCO 1 Percussion/varMetal/Gong/'; import os,subprocess,hashlib
def up(k): f=sorted(glob.glob(U+'*'+k+'*'))[0]; o='/tmp/fx_'+hashlib.md5(f.encode()).hexdigest()[:8]+'.wav'; os.path.exists(o) or subprocess.run(['ffmpeg','-v','error','-i',f,'-ar','44100','-ac','2',o]); return o
def ga(k): o='/tmp/ga_'+k.replace('/','_')+'.wav'; os.path.exists(o) or subprocess.run(['ffmpeg','-v','error','-i',GA+k+'.mp3','-ar','44100','-ac','2',o]); return o
m=Mix(END+.05); R=np.random.RandomState(5); sm=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x,axis=0)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x,axis=0)
def noise(d): return R.randn(int(d*SR),2).astype(np.float32)
def n1(x): return (x/(np.abs(x).max()+1e-9)*.5).astype(np.float32)
def put(a,t,g,pan=0,w=.7,wet=.25): m.put(a.astype(np.float32),t,g,pan,w,wet)
def iron(t,g,k,rate,pan=0): put(one(f'{M1}metal_hit{k}.wav',None,rate),t,g,pan,.7,.4)
def thump(t,g,f=46,d=.5): x=np.arange(int(d*SR))/SR; a=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*26)))/SR)*np.exp(-x*7/d*.9); put(np.stack([a,a],1)*.5,t,g,0,0,.1)
def steam(t,d,g,pan=0,f=(1800,8500),att=.03): x=np.arange(int(d*SR))/SR; a=bp(noise(d),*f)*(np.minimum(1,x/att)*np.exp(-x*2.6/d))[:,None]; a*=(1+.25*lp(noise(d),9)[:len(a)]/.02*.1); put(n1(a),t,g,pan,.9,.3)
# ---- the flight in, and the magic
a=one(ga('../eng_fighter') if os.path.exists(GA+'../eng_fighter.mp3') else up('propellerwav'),A0+.15,1.,.25); 'noeng' in sys.argv or put(a*np.linspace(.5,1,len(a))[:,None],0,.42,.15)
x=np.arange(int(1.1*SR))/SR; w=bp(noise(1.1),300,5200)*(sm(0,1.,x)**3)[:,None]; put(n1(w),A0-1.08,.45,0,1.)   # the air pulled in
put(one(ga('power/zap1'),1.6,.75,.6),A0-.02,.6); put(one(up('large-explosion'),3.2,.8,1.6),A0,.85); thump(A0,1.2,38,.9); put(n1(bp(noise(1.6),250,3800)*np.exp(-np.arange(int(1.6*SR))/SR*3.4)[:,None]),A0,.55,0,1.)
def magic(a,b,g0,g1,f=1.):   # the ball turning in his hands: a low electric churn that flickers, never a tune
    d=b-a; n=int(d*SR); x=np.arange(n)/SR; z=one(ga('power/zhum'),None,.62*f); z=np.tile(z,(int(n/len(z))+1,1))[:n]; nn=noise(d); fl=.7+.3*np.sin(2*np.pi*(5.5*x+1.2*np.sin(x*2.3)))*np.sin(2*np.pi*1.7*x); h=n1(bp(nn,140,900))*.55+n1(bp(nn,2200,6000))*.14; e=np.minimum(1,np.minimum(x/.08,(d-x)/.04)).clip(0)*(g0+(g1-g0)*(x/d)**1.6); put((z*.8+h)*(fl*e)[:,None],a,1.,0,.9,.15)
magic(A0+.3,L[1],.16,.16); magic(L[1],L[2]-.05,.16,.62,1.12); magic(L[3]-.05,L[4]-.06,.20,.42)
put(one(ga('power/zap2'),.35,1.,.25),L[2]-.05,.30); put(one(ga('power/zap2'),.8,.85,.4),L[3]-.05,.34)
thump(L[5]-.05,1.0,44,.6); put(one(up('large-explosion'),1.6,1.15,1.),L[5]-.05,.45); magic(L[5]-.05,L[6]-.6,.30,.16,.9)
# the radio
put(one(ga('sfx_ratchet'),.3,1.35),L[6]-.60,.20,-.2); put(one(ga('sfx_radioOn')),L[6]-.38,.55,-.2); a=one(ga('sfx_static')); a=np.tile(a,(3,1))[:int((C0-.75-L[6]+.25)*SR)]; put(a,L[6]-.25,.17,-.2); put(one(ga('sfx_radioOff')),C0-.75,.62,-.2,.5,.45)
# ---- lights out: three breakers thrown, each further off, and the hum of the place dying with them
n=int(3.0*SR); x=np.arange(n)/SR; f=100*(1-.62*sm(1.0,2.6,x)); ph=2*np.pi*np.cumsum(f)/SR; h=sum(np.sin(ph*k)/k**1.1 for k in (1,2,3,4,6)); lev=.5*np.ones(n); 
for s in (.55,.81,1.07): lev*=1-.45*sm(s,s+.05,x)
lev*=(1-sm(1.5,2.9,x))*sm(0,.25,x); h=lp(np.stack([h,np.roll(h,90)],1),700)*lev[:,None]; put(n1(h),C0-.1,.20)
for i,s in enumerate((.55,.81,1.07)): put(one(up('toggle-button'),.5,.7),at(s),.42-.05*i,(-.5,.5,0)[i],.6,.55); iron(at(s)+.01,.34-.05*i,(4,2,5)[i],.55,(-.5,.5,0)[i])
# the ground: a deep shake that swells, loose grit ticking down
d=8.2; n=int(d*SR); x=np.arange(n)/SR; g=lp(noise(d),62,3); g=n1(g)*(1+.35*np.sin(x*9.1)*np.sin(x*2.7))[:,None]; put(g*(sm(0,2.2,x)*(.35+.65*sm(3.4,7.5,x))*(1-sm(7.7,8.15,x)))[:,None],at(1.5),1.15,0,.8,.1)
for i in range(26): s=1.9+R.rand()*3.4+(3.1 if i>17 else 0); put(one(f'{M1}brick_scrape{"2" if i%2 else ""}.wav',.16,1.4+R.rand()*.9,.1),at(s),.05+.07*R.rand(),R.rand()*1.6-.8,.5,.4)
# the latches: the spring, the swing, iron on iron, and the chain behind it
for i,s in enumerate((3.05,3.65,4.15,4.55,4.85)):
    p=(-.5,.4,-.25,.3,0)[i]; z=s+.14; put(one(PC+'Ratchet1-Crank_v1_rr1_Sum.wav',.16,.55,.05),at(s-.05),.28,p); iron(at(z),.62+.13*i,(6,8,10,11,13)[i],(.62,.58,.55,.5,.44)[i],p); iron(at(z)+.012,.32+.07*i,(1,9,3,7,14)[i],.8,p); put(one(M1+'chain_grind.wav',.5,.8,.35),at(z)+.05,.20+.05*i,p); thump(at(z),.6+.16*i,56-3*i,.4)
# the split: a crack of brick and iron, the pressure let go
put(one(M1+'brick_scrape.wav',None,.5),at(5.17),.55,0,.8,.4); iron(at(5.18),.75,11,.40); thump(at(5.18),.9,40,.6); steam(at(5.2),1.5,.40,-.3); steam(at(5.24),1.7,.36,.35,(1200,6500))
# the halves going up: chain over sprockets, a tired motor, hinges groaning
def haul(a,b,g,r0,r1):
    d=b-a; n=int(d*SR); x=np.arange(n)/SR; e=np.minimum(1,np.minimum(x/.12,(d-x)/.05)).clip(0)[:,None]; c=one(M1+'chaingrindLoop.wav',None,r0); c=np.tile(c,(3,1)); i=np.cumsum(1+(r1/r0-1)*x/d); i=i.clip(0,len(c)-2).astype(int); put(c[i]*e,at(a),g,-.15,.9,.3); c=one(M1+'chain_loop.wav',None,r0*.7); c=np.tile(c,(4,1)); put(c[i.clip(0,len(c)-2)]*e,at(a),g*.55,.3,.9,.3)
    mo=one(up('stationary-petrol'),None,.5); mo=lp(mo,520); put(n1(mo[int(2*SR):int(2*SR)+n][:n])*e[:len(mo[int(2*SR):int(2*SR)+n])],at(a),g*.75,0,.6,.2)
haul(5.35,6.99,.42,.62,.70); haul(7.47,9.33,.55,.66,.86)
for s,r,g,p in ((5.5,.42,.20,-.4),(6.3,.36,.24,.4),(7.55,.38,.30,-.3),(8.45,.32,.34,.35)): put(bp(one(G+'gong_scrape_2.wav',2.0,r,.9),90,1900),at(s),g,p,.9,.4)
for s in (6.99,7.45): iron(at(s),.85 if s<7 else .5,13,.42,.1); thump(at(s),.95 if s<7 else .6,42,.55)
for i in range(7): steam(at(5.8+i*.5+R.rand()*.15),.9,.13,(-.7,.7)[i%2],(1500,7000))
iron(at(9.34),1.05,11,.34); iron(at(9.35),.8,6,.46,-.4); iron(at(9.38),.7,8,.43,.4); thump(at(9.35),1.5,34,1.1); put(one(up('boom-copyright'),1.3,.7,.9),at(9.34),.85,0,.8,.3); steam(at(9.36),1.4,.34)
# in the dark: the lift, far down, then it stops
d=1.6; n=int(d*SR); c=lp(one(M1+'chaingrindLoop.wav',None,.42),1100)[:n]; x=np.arange(n)/SR; put(c*(sm(0,.3,x)*(1-sm(1.5,1.6,x)))[:,None],at(9.9),.15,0,.6,.7); iron(at(11.48),.42,13,.38); thump(at(11.48),.6,40,.5); steam(at(11.52),.35,.10)
# the eyes: power going into something
thump(at(12.6),1.5,36,1.0); put(one(ga('sfx_shock'),.45,.8,.3),at(12.58),.48); put(one(up('boom-copyright'),1.2,.55,.9),at(12.6),.7); n=int(1.0*SR); x=np.arange(n)/SR; h=np.sign(np.sin(2*np.pi*np.cumsum(38+30*sm(0,.7,x))/SR)); put(n1(lp(np.stack([h,np.roll(h,60)],1),420))*(sm(0,.05,x)*(1-sm(.75,1.,x)))[:,None],at(12.6),.22)
# ---- the engines: a turbine winding up, the fuel catching, the roar
for s in (13.5,14.12): iron(at(s),.4,13,.5)   # the cradle tips it up
d=END-C0-12.95; n=int(d*SR); x=np.arange(n)/SR+12.95; go=14.5; near=16.05; rel=(x-near); dist=np.where(x<go,1.,np.maximum(.0,1-(x-go)/(near-go))*.9+.1); dist=np.where(x>near,.1+(x-near)*1.5,dist); loud=np.clip(.30/(dist+.18),0,1.55); dop=1+.16*(1-sm(near-.12,near+.14,x))*sm(go,go+.5,x)-.20*sm(near-.12,near+.14,x)
rpm=(.06+.46*sm(12.95,14.3,x)+.48*sm(14.2,14.9,x)); f=(90+2250*rpm**1.3)*dop; ph=2*np.pi*np.cumsum(f)/SR; wh=np.sin(ph+.5*np.sin(ph*.5))+.55*np.sin(ph*1.498)+.3*np.sin(ph*2.01); wh=np.stack([wh,np.sin(ph*1.003)+.5*np.sin(ph*1.507)],1); put(n1(bp(wh,140,7000))*(sm(12.95,13.5,x)*(.45+.55*sm(13.5,14.4,x))*np.where(x<go,.55,loud)*(1-.9*sm(near+.05,near+.5,x)))[:,None],at(12.95),.17,0,.9,.15)
nz=noise(d); body=n1(lp(nz,190,2)); mid=n1(bp(nz,160,1500)); hi=n1(bp(nz,1500,7500)); cr=noise(d)[:,:1]; cr=(np.abs(cr)>3.35)*cr; cr=n1(bp(np.repeat(cr,2,1),500,5000)); on=sm(13.75,13.95,x); th=.30*on+.70*sm(go-.03,go+.10,x)
ro=(body*1.25+mid*.85+hi*.35*np.clip(loud,0,1.4)[:,None]+cr*.7)*(th*np.where(x<go,.75,.55+.6*loud)*(1+.10*np.sin(x*57)*np.sin(x*13)))[:,None]; ro*=(1-.72*sm(near+.1,near+.95,x))[:,None]; put(ro,at(12.95),1.15,0,.9,.15)
put(lp(one(up('large-explosion'),1.6,.9,1.),1400),at(13.74),.7); thump(at(13.75),1.1,40,.8)
put(one(up('huge-explosion'),2.5,.95,1.2),at(14.47),1.15,0,1.); put(one(up('large-explosion'),2.4,.75,1.4),at(14.49),.95,.2); thump(at(14.5),1.7,33,1.3)
w=np.arange(int(1.1*SR))/SR; put(n1(bp(noise(1.1),180,3200))*(np.exp(-((w-.55)/.17)**2))[:,None],at(near-.55),.95,0,1.)   # the air it drags over you
# the tape's own alarm, his pick
a=one("/tmp/alarm.wav") if os.path.exists('/tmp/alarm.wav') else None
if a is None: subprocess.run(['ffmpeg','-v','error','-i','/home/claude/cockpit-commander/audio/boss_alarm/B-back-and-forth.mp3','-ar','44100','-ac','2','/tmp/alarm.wav']); a=one('/tmp/alarm.wav')
put(a[:int((END-C0-15.5)*SR)],at(15.5),.85,0,.6,.1)
if __name__=='__main__':
    for b in (m.d,m.r): i=int((C0+11.9)*SR); b[i-int(.05*SR):i]*=np.linspace(1,0,int(.05*SR))[:,None]; b[i:int((C0+12.1)*SR)]=0
    x=m.hall([(L[2]-.02,.2),(C0+11.72,.3)],T=1.7,g=.8,seed=9); x=sosfilt(butter(2,26,'high',fs=SR,output='sos'),x,axis=0); x=master(x*.80,.92); sf.write('fx.wav',x,SR)
    s,_=sf.read('score.wav'); n=min(len(s),len(x)); y=master(s[:n]*.80+x[:n]*.82,.93); k=int(.12*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; sf.write('mage_noeng.wav' if 'noeng' in sys.argv else 'mage.wav',y,SR); e=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-9)
    for n_,a,b in (('works',0,A0-.5),('burst',A0,A0+1),('line 1',A0+1.3,L[1]),('I am',L[1],L[2]-.1),('Unimpressed',L[2]+.15,L[2]+1.2),('every clan',L[3],L[4]-.1),('no matter',L[4]+.2,L[5]-.1),('time to',L[5],L[5]+1.8),('send out',L[6],C0-.8),('quiet',C0-.1,C0+.5),('lights',C0+.5,C0+1.5),('heart',C0+1.6,C0+3),('latches',C0+3.1,C0+5.1),('roof',C0+5.3,C0+7),('roof 2',C0+7.5,C0+9.3),('slam',C0+9.34,C0+9.8),('dark',C0+10.2,C0+11.4),('silence',C0+11.9,C0+12.12),('stone',C0+12.15,C0+12.55),('eyes',C0+12.6,C0+13.1),('engines',C0+13.7,C0+14.4),('away',C0+14.5,C0+15.5),('overhead',C0+15.7,C0+16.4),('end',C0+16.5,END)): print(f'{n_:12s} music{e(s,a,b):6.1f} fx{e(x,a,b):6.1f} all{e(y,a,b):6.1f}')
