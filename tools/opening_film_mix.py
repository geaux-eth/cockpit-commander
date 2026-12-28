# sound for the opening movie (Dec 27: nine worlds, and the cut on "No apples,")
import numpy as np, subprocess, re, sys
from scipy.signal import butter,sosfilt
SR=44100; A='/home/claude/cockpit-commander/audio/'; S='/home/claude/audio/sfx/src/'; rng=np.random.default_rng(4)
def L(f,ss=0,af=None): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-i',f]+(['-af',af] if af else [])+['-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
D=[6.0,4.3,4.0,4.2,4.4,4.7,4.2,4.3,5.6,2.7,10.6,3.8,3.7,4.9,3.8]; T=np.cumsum([0]+D); FR,PO,ME,PI,AG,CA,GL,DA,LA,AP,GN,FO,AR,FL,TR,TOT=T; CUT,EYES,NOM,END=GN+5.75,GN+7.55,GN+8.15,GN+10.6
m=np.zeros((int((TOT+.6)*SR),2),np.float32)
def add(y,at,d,g,fi=.02,fo=.1):
    n=min(int(d*SR),len(y),len(m)-int(at*SR)); y=y[:n].copy(); y/=max(1e-6,np.sqrt((y**2).mean())); a,b=max(1,int(fi*SR)),max(1,int(fo*SR)); y[:a]*=np.linspace(0,1,a)[:,None]; y[-b:]*=np.linspace(1,0,b)[:,None]; i=int(at*SR); m[i:i+n]+=y*g
def air(d,lo,hi,rate=.5,depth=.6,o=2):   # moving air or water: shaped noise that swells and falls
    n=int(d*SR); x=rng.normal(0,1,(n,2)); x=sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x,axis=0); k=np.interp(np.arange(n),np.linspace(0,n,max(3,int(d*rate*2)+2)),1-depth*rng.random(max(3,int(d*rate*2)+2))); return (x*k[:,None]).astype(np.float32)
# the march on Franky's radio, left behind as the news travels: it thins out land by land and is gone before the apple
rad=L(A+'radio.mp3'); add(rad,.1,6.4,.07,.3,.7); add(L(A+'radio.mp3',6.0,'highpass=f=350,lowpass=f=2600'),PO-.1,AG-PO+.5,.045,.5,2.5); add(L(A+'radio.mp3',19.2,'highpass=f=500,lowpass=f=1700'),AG-1.2,LA-AG+1.5,.02,1.5,3.0)
add(L(S+'radio_chatter.mp3',28),ME+.3,11.5,.030,1.0,3.0); add(L(S+'radio_chatter.mp3',12,'lowpass=f=2200'),CA+1,11.6,.022,2.0,2.6)      # word of it, passed along
st=np.tile(L(A+'sfx/sfx_static.mp3'),(8,1)); add(st,PO,AP-PO,.007,.6,1.4); add(st,AP,GN-AP,.006,.3,.3)
# each land has its own air
add(air(4.6,250,1500,.9,.75),PO-.1,4.6,.030,.25,.35); 
for t_ in(.5,1.6,2.7,3.6): add(L(S+'splash_s.mp3',0,'lowpass=f=1500'),PO+t_,.6,.012,.05,.4)
add(air(4.4,500,3200,.6,.5),ME-.1,4.4,.020,.25,.35)
add(air(4.6,120,700,.45,.4),PI-.1,4.6,.034,.25,.4)
add(air(4.8,300,1100,.4,.6),AG-.1,4.8,.024,.3,.4)
f_=air(5.1,180,3600,1.2,.12); f_*=np.linspace(.12,1,len(f_))[:,None]**1.4; add(f_,CA-.1,5.1,.055,.2,.3)                                 # the two falls, louder as you reach them
add(air(4.6,50,240,.4,.3),GL-.1,4.6,.040,.2,.4)
for t_ in(.55,1.85,3.3): add(L(S+'splash_s.mp3',0,'asetrate=30000,aresample=44100,lowpass=f=1200'),GL+t_,.8,.018,.01,.6)
w=air(4.7,420,900,1.4,.8,3)+.6*air(4.7,900,1500,1.1,.9,3); add(w,DA-.1,4.7,.058,.2,.5)                                                  # wind through the blades
add(air(6.0,140,1200,.4,.4),LA-.1,6.0,.036,.4,1.6)
for t_ in(PO,ME,PI,AG,CA,GL,DA,LA): add(L(S+'whoosh_b.mp3',0,'lowpass=f=900'),max(0,t_-.22),.5,.012,.18,.25)                              # one breath of air on each cut
# power: it hums, it climbs, and it is cut
thud=L(A+'sfx/sfx_thud.mp3'); add(thud,GN+.05,.8,.13,.002,.4)
hum=L(A+'eng_bomber.mp3',0,'asetrate=15000,aresample=44100,lowpass=f=420'); n=int((CUT-GN-.1)*SR); h=np.tile(hum,(2,1))[:n]; u=np.linspace(0,1,n)
add(h*(.55+.45*u**2)[:,None],GN+.1,CUT-GN-.1,.045,.7,.003)
ph=2*np.pi*np.cumsum(np.interp(u,[0,.45,1],[92,98,196]))/SR; tn=sum(np.sin(ph*k_+.3*k_)*a for k_,a in((1,1),(2,.5),(3,.32),(4.01,.2),(6.02,.12)))*np.clip((u-.42)/.58,0,1)**2.2*(1+.25*np.sin(2*np.pi*9*u*(CUT-GN))); add(np.stack([tn,np.roll(tn,220)],1).astype(np.float32),GN+.1,CUT-GN-.1,.028,.5,.003)
r_=air(2.2,900,6000,1,.2)*np.linspace(0,1,int(2.2*SR))[:,None]**2.5; add(r_,CUT-2.2,2.2,.040,.2,.002)
low=L(S+'exp_huge.mp3',0,'lowpass=f=160'); add(low,CUT,1.5,.24,.002,1.2); add(L(S+'toggle.mp3',0,'asetrate=26000,aresample=44100,lowpass=f=2400'),CUT,.16,.10,.001,.1)   # one blow, like a breaker thrown
hrt=L(A+'sfx/sfx_thud.mp3',0,'lowpass=f=170')
for t_,g_ in((CUT+1.0,.075),(CUT+1.24,.05)): add(hrt,t_,.4,g_,.004,.28)                                                                   # his heart, once
# then nothing at all from EYES to NOM, one low note under "no magic.", and nothing again
add(L(A+'sfx/sfx_thud.mp3',0,'asetrate=26000,aresample=44100,lowpass=f=120'),NOM,1.3,.15,.003,1.1)
# the suspense track GEAUX sent (kaazoom, Undercurrent; Dec 27, 4:55 pm), cut into two pieces. One: its swell starts under the apple and is at its loudest when the light is cut, and the cut takes it too.
SU='/home/claude/audio/music_src/suspense.mp3'; add(L(SU,38.62-(CUT-AP)),AP,CUT-AP,.135,.5,.003)
# Two: its hard hit lands on the mysterious force, it swells under the army, and its last blow falls on "Franky's apples."
add(L(SU,97.45-(TR+.8-FO)),FO,TOT-.3-FO,.15,.004,.7)
# the mysterious force
add(L(S+'exp_huge.mp3',0,'lowpass=f=700'),FO,2.4,.12,.002,1.9); add(L(S+'exp_large.mp3',0,'lowpass=f=900'),FO+2.35,1.8,.13,.002,1.4)
sw=air(4.3,70,420,1.8,.5); add(sw,FO,4.3,.06,.1,.7); q=air(4.1,350,1300,2.6,.7,3); add(q,FO+.1,4.0,.045,.6,.8)
wh=L(S+'whoosh.mp3',124.2,'atrim=0:1.6')[::-1].copy(); add(wh,AR-1.75,1.7,.055,.5,.05)
# gathering
lb=L(A+'sfx/sfx_thud.mp3',0,'lowpass=f=300')
for k in range(9): add(lb,AR+.1+k*.46,.4,.05+.006*k,.002,.2)                                                                              # boots
bom=L(A+'eng_bomber.mp3'); add(bom,AR+.3,4.6,.035,2.0,.8); add(bom,FL-.5,6.6,.09,1.0,1.8)
add(L(S+'fly2.mp3',3.5),FL-.2,5.4,.10,.7,1.4); add(L(S+'fly3.mp3',4.5,'asetrate=36000,aresample=44100'),FL+1.4,4.2,.10,.8,1.6)
add(L(S+'paper.mp3',12.2),TR+.4,1.0,.07,.02,.3); add(thud,TR+.95,.9,.14,.002,.4); add(st,TR+.1,3.4,.0045,.3,.3)
m=np.tanh(m*1.15); m[int((TOT-.35)*SR):int(TOT*SR)]*=np.linspace(1,0,int(TOT*SR)-int((TOT-.35)*SR))[:,None]; m[int(TOT*SR):]=0
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-c:a','pcm_s16le','mix.wav'],input=m.astype(np.float32).tobytes(),check=True)
w=int(.5*SR); db=lambda a,b:round(float(20*np.log10(np.sqrt((m[int(a*SR):int(b*SR)]**2).mean())+1e-6)),1)
print('total',round(TOT,2)); print({n:db(a,b) for n,a,b in[('Franky',0,PO),('water',PO,ME),('meadow',ME,PI),('woods',PI,AG),('Agarica',AG,CA),('canyon',CA,GL),('swamp',GL,DA),('ice',DA,LA),('land',LA,AP),('apple',AP,GN),('power',GN,GN+2.5),('magic',CUT-2,CUT),('cut',CUT,CUT+.6),('eyes',CUT+1.5,EYES),('SILENCE',EYES+.05,NOM-.02),('no magic',NOM,NOM+.6),('after',NOM+1.4,END-.05),('force',FO,AR),('army',AR,FL),('fleet',FL,TR),('tree',TR,TOT-.4)]})
