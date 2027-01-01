# THE SECRET WEAPON changes shape, twice: music (his war tune, in pieces that lock together with him) and effects. Times = CT and GT in tools/worlds/transvid.js
from bosses import *; from mage_fx import up,ga,bp,lp,n1,sm,noise
import sys
C=dict(crash=1.55,up=2.55,out=3.85,leg=(4.35,4.62),sh=4.98,arm=5.26,wing=5.54,gun=5.72,hat=6.02,seat=6.98,eyes=7.28,fall=7.72,land=8.38,aim=9.35,END=10.2)
D=dict(bang=(.25,.62,.95),knee=1.45,out=1.95,gem=3.0,eyes=3.35,ring=(4.05,4.28),legs=(4.52,4.86,5.18),rise=(5.34,5.8),bar=(5.98,6.22),split=6.98,tube=(7.5,7.76,8.02),aim=(8.9,9.6),white=10.38,END=11.1)
def stab(s,t,ch,v=1.,g=.8,d=.3,low=None):   # the brass locks on with the iron
    s.line(tbs,t,f"{ch}:{d}'",v,.75*g); s.line(hns,t,f"{ch}:{d}'",v,.7*g,1); s.line(tps,t,f"{ch}:{d}'",v,.42*g,1); low and s.line(tus,t,f"{low}:{d}'",v,.95*g); s.bd(t,.9*g); s.iron(t,.26*g,.5)
def finish(s,T=2.0): x=s.m.hall((),T=T,g=.9); return sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0)
def mus1():
    s=Song(60,C['END'],.05); m=s.m
    s.line(vn,0,"Ab5+D6:1.5",.8,.34,swell=(1.,.6),att=.03); [s.line(vns,.05+i*.125,f"{k}:.12'",.85,.34) for i,k in enumerate("D6 C#6 C6 B5 Bb5 A5 G#5 G5 F#5 F5 E5 Eb5".split())]; s.line(vcs,0,"D3:.125 "*12,.85,.5); s.line(tb,.1,"Ab3:.7~ G3:.7",.8,.45); s.roll(0,1.5,'D',.1,.6)
    s.bd(1.55,1.1); s.big(1.55,1.); s.line(tu,1.55,"D1:.9'",.9,.8); s.one(G+'gong_hit_f.wav' if os.path.exists(V+G+'gong_hit_f.wav') else G+'gong_hit_ff.wav',1.55,.35,-.3,.8,.5,1.,.6,.6)
    s.cym(1.95,.6,.5); s.crash(2.55,.5); s.bd(2.55,1.1); s.big(2.55,.9); s.timp(2.55,'D',1.); rn="D3 Eb3 F3 G3 Ab3 A3 B3 C4 D4 Eb4 F4".split(); [s.line(vcs,2.55+i*.115,f"{k}:.11'",.9,.55) or s.line(vas,2.55+i*.115,f"{k}:.11'",.85,.45,1) for i,k in enumerate(rn)]; s.line(tb,2.6,"D3+Ab3:1.15",.9,.6,swell=(.6,1.2)); s.line(hn,2.6,"D4:.6~ Eb4:.6",.9,.6); s.snr(2.7,1.1,.05,.35)
    for b in (m.d,m.r): i=int(3.80*SR); j=int(3.90*SR); b[i:j]*=np.linspace(1,.0,j-i)[:,None]; b[j:int(3.96*SR)]=0
    s.line(vn,3.95,"D6:2.9",.35,.16,att=.25); s.line(cb,3.95,"D2:1.2",.4,.35,att=.2)
    seq=[(C['leg'][0]+.2,'D2+A2','D1',.75),(C['leg'][1]+.2,'Eb2+Bb2','D#1',.8),(C['sh']+.2,'F2+C3','F1',.95),(C['arm']+.2,'F#2+C#3','F#1',.9),(C['wing']+.18,'G2+D3','G1',.85),(C['gun']+.2,'Ab2+D3','G#1',1.)]
    for i,(t,c,l,g) in enumerate(seq): stab(s,t,c,1.,g,.2,l); s.timp(t,c[0],.8*g); s.line(vcs,t+.06,' '.join([c.split('+')[0]+':.07']*3),.8,.35,1)
    s.line(hn,C['hat'],"D4+Ab4:.95",.85,.62,swell=(.4,1.25),att=.05); s.line(tb,C['hat'],"D3+Ab3:.95",.85,.5,swell=(.4,1.25),att=.05); s.cym(C['hat'],.95,.7); s.roll(C['hat'],.95,'D',.03,.6)
    for b in (m.d,m.r): i=int(6.93*SR); j=int(6.99*SR); b[i:j]*=np.linspace(1,0,j-i)[:,None]; b[j:int(7.0*SR)]=0
    s.big(6.99,.5); s.iron(6.99,.3,.5)
    s.org(7.28,'D2',.5,.6,True); stab(s,7.28,'D2+Ab2+D3',1.,.9,.4,'D1'); s.line(vn,7.28,"D5+Eb5:.5",.9,.3); s.one(G+'gong_hit_ff.wav',7.28,.45,-.3,.9,.4,1.5,.8,1.)
    [s.line(vns,7.72+i*.055,f"{k}:.06",.8,.3) for i,k in enumerate("D6 C6 Ab5 F5 D5 C5 Ab4 F4 D4 C4 Ab3".split())]
    s.crash(8.38,.8); s.bd(8.38,1.2); s.big(8.38,1.2); s.timp(8.38,'D',1.); s.org(8.38,'D2',1.8,.9,True); s.org(8.38,'D3+Ab3+D4',1.7,.22); s.line(tb,8.38,"D3:.9~' Eb3:.3 D3:.5'",1.,.9); s.line(hn,8.38,"D4:.9~' Eb4:.3 D4:.5'",1.,.95); s.line(tp,8.38,"D5:.9~' Eb5:.3 D5:.5'",.95,.5); s.line(tu,8.38,"D1:1.6'",1.,1.); s.line(vcs,8.38,"D2:.1 "*9,.9,.5)
    stab(s,9.55,'D2+A2',1.,.9,.2,'D1'); stab(s,9.75,'D2+A2',1.,.85,.12,'D1'); stab(s,9.95,'D2+Ab2+D3',1.,1.15,.24,'D1'); s.timp(9.95,'D',1.); s.crash(9.95,.4)
    return finish(s)
def mus2():
    s=Song(60,D['END'],.05); m=s.m
    for t,c in zip(D['bang'],('Ab2+D3','G2+C#3','F#2+C3')): stab(s,t,c,.95,.7,.18); 
    s.line(vc,0,"D2+Ab2:1.4",.8,.5,att=.02); s.line(hn,.2,"Ab4:.5~ G4:.4~ F4:.4~ D4:.7",.8,.5); s.bd(1.45,1.); s.big(1.45,.8); s.timp(1.45,'D',.9); s.line(tu,1.45,"D1:.8",.8,.8); s.line(cb,1.45,"D2:1.2~ C2:.5",.6,.5)
    s.line(vn,2.1,"D6:1.15",.3,.12,att=.3); s.big(2.55,.16,True); s.big(3.0,.22,True); s.line(vc,2.95,"D2+Eb2:.38",.7,.4,swell=(.3,1.4),att=.05)
    s.org(3.35,'D2',.55,.7,True); stab(s,3.35,'D2+Ab2+D3',1.,1.,.45,'D1'); s.line(tp,3.35,"D5+Eb5:.45'",.9,.35); s.one(G+'gong_hit_ff.wav',3.35,.5,-.3,.9,.4,1.5,.7,1.)
    # the machine starts up under him: the pulse of his tune, and a blow for every leg
    s.line(vcs,3.9,"D2:.115 "*13,.8,.45); s.line(cbs,3.9,"D2:.23 "*6,.8,.5)
    for t,c,l,g in ((D['ring'][0]+.14,'D2+A2','D1',.7),(D['ring'][1]+.14,'Eb2+Bb2','D#1',.75),(D['legs'][0]+.16,'F2+C3','F1',1.),(D['legs'][1]+.16,'F#2+C#3','F#1',1.05),(D['legs'][2]+.16,'G2+D3','G1',1.1)): stab(s,t,c,1.,g,.2,l); s.timp(t,c[0],g*.9); s.big(t,.7*g)
    s.line(hn,5.38,"Ab4:.42~ A4:.3",1.,.75,swell=(.5,1.2)); s.line(tb,5.38,"Ab3:.42~ A3:.3",1.,.6,swell=(.5,1.2)); s.cym(5.3,.55,.6); s.crash(5.8,.5); s.bd(5.8,1.); s.org(5.8,'D2',1.1,.6,True); s.line(vcs,5.8,"D2:.11' D2:.11 D2:.11 F2:.11' E2:.11 D2:.11 Eb2:.11' D2:.11 D2:.11 Ab2:.11'",.9,.6)
    stab(s,6.08,'D2+A2',1.,.8,.12,'D1'); stab(s,6.32,'Ab2+D3',1.,.9,.16,'G#1')
    s.line(hn,6.7,"D4:.6~ Eb4:.4",.85,.6,swell=(.5,1.2)); s.line(vn,6.7,"D5+Ab5:.7",.8,.3,swell=(.4,1.2)); stab(s,7.36,'F2+B2',1.,.8,.16,'F1')
    for t,c,l in zip(D['tube'],('D3+F3+Ab3','F3+Ab3+B3','Ab3+B3+D4'),('D1','F1','G#1')): stab(s,t+.14,c,1.,.95,.18,l); s.timp(t+.14,c[0],.9)
    s.line(tp,8.18,"B4+D5+F5:.5",.95,.4,swell=(.6,1.2)); s.line(hn,8.18,"D4+Ab4:.5",.95,.6,swell=(.6,1.2)); s.crash(8.6,.5); s.bd(8.6,1.); s.org(8.6,'D2',.5,.6,True); s.line(tb,8.6,"D3:.3'",1.,.7)
    s.line(vcs,8.75,"D2:.1 "*9,.85,.5); s.line(vas,8.75,"Ab3:.1 "*9,.8,.4); [s.line(tp,8.9+i*.115,f"{k}:.12~",.85,.28+.03*i) or s.line(tb,8.9+i*.115,f"{k}:.12~",.9,.45+.04*i,-1) for i,k in enumerate("D4 Eb4 F4 F#4 G4 Ab4".split())]; stab(s,9.6,'D2+Ab2+D3',1.,1.,.2,'D1')
    s.line(vn,9.72,"D6+Eb6+Ab6:.64",.85,.36,swell=(.25,1.4)); s.cym(9.66,.7,.9); s.roll(9.66,.7,'D',.05,.9); s.line(tu,9.7,"D1:.64",.9,.7,swell=(.3,1.3))
    for b in (m.d,m.r): i=int(10.33*SR); j=int(10.38*SR); b[i:j]*=np.linspace(1,.05,j-i)[:,None]
    f=10.38; s.bd(f,1.2); s.big(f,1.2); s.crash(f,.8); s.org(f,'D2',.7,1.,True); s.line(tb,f,"D2+Ab2+D3:.7'",1.,.95); s.line(hn,f,"D4+Ab4:.7'",1.,.8); s.line(tu,f,"D1:.7'",1.,1.1); s.timp(f,'D',1.)
    return finish(s)
class FX:
    def __init__(s,END): s.m=Mix(END+.05); s.R=np.random.RandomState(6); s.E=END
    def put(s,a,t,g,pan=0,w=.7,wet=.25): s.m.put(a.astype(np.float32),t,g,pan,w,wet)
    def iron(s,t,g,k,r,pan=0): s.put(one(f'{M1}metal_hit{k}.wav',None,r),t,g,pan,.7,.4)
    def thump(s,t,g,f=46,d=.5): x=np.arange(int(d*SR))/SR; a=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*26)))/SR)*np.exp(-x*7/d*.9); s.put(np.stack([a,a],1)*.5,t,g,0,0,.1)
    def steam(s,t,d,g,pan=0,f=(1800,8500)): x=np.arange(int(d*SR))/SR; a=bp(noise(d),*f)*(np.minimum(1,x/.03)*np.exp(-x*2.6/d))[:,None]; s.put(n1(a),t,g,pan,.9,.3)
    def clank(s,t,g,i,pan=0):   # a piece of him arriving: two irons, the weight, the pressure let go
        s.iron(t,.8*g,(6,11,8,13,10,5,9)[i%7],(.55,.48,.5,.42,.46,.6,.52)[i%7],pan); s.iron(t+.014,.42*g,(1,3,9,7,2,14,4)[i%7],.8,-pan); s.thump(t,.9*g,48-2*(i%4),.4); s.steam(t+.02,.5,.18*g,pan)
    def motor(s,a,b,g,r0=.62,r1=.9,pan=0):   # gears between one place and the next
        d=b-a; n=int(d*SR); x=np.arange(n)/SR; e=np.minimum(1,np.minimum(x/.02,(d-x)/.02)).clip(0)[:,None]; c=np.tile(one(M1+'chaingrindLoop.wav',None,r0),(3,1)); i=np.cumsum(1+(r1/r0-1)*x/d).clip(0,len(c)-2).astype(int); s.put(c[i]*e,a,g,pan,.9,.25); y=np.sin(2*np.pi*np.cumsum(150+260*(x/d))/SR); y=np.sign(y)*np.abs(y)**.6; s.put(n1(lp(np.stack([y,np.roll(y,40)],1),1500))*e,a,g*.16,pan,.5,.2)
    def turbine(s,a,b,rpm,lev,g):
        d=b-a; n=int(d*SR); x=np.arange(n)/SR; r=rpm(x); f=90+2250*r**1.3; ph=2*np.pi*np.cumsum(f)/SR; w=np.sin(ph+.5*np.sin(ph*.5))+.55*np.sin(ph*1.498)+.3*np.sin(ph*2.01); w=np.stack([w,np.sin(ph*1.003)+.5*np.sin(ph*1.507)],1); L=lev(x)[:,None]; s.put(n1(bp(w,140,7000))*L,a,g*.16,0,.9,.15); nz=noise(d); s.put((n1(lp(nz,190,2))*1.25+n1(bp(nz,160,1500))*.85+n1(bp(nz,1500,7500))*.3)*L*(1+.1*np.sin(x*57)*np.sin(x*13))[:,None],a,g,0,.9,.15)
    def boom(s,t,g,big=True,r=.8): s.put(one(up('huge-explosion' if big else 'small-explosion'),1.9,r,1.),t,g,0,1.); big and s.put(one(up('large-explosion'),1.9,r*.9,1.),t+.02,g*.8,.3); s.thump(t,1.3*g,34 if big else 48,1.1 if big else .5)
    def wind(s,a,b,g): d=b-a; n=int(d*SR); x=np.arange(n)/SR; s.put(n1(bp(noise(d),240,1300))*((.6+.3*np.sin(x*2.1))*sm(0,.15,x)*(1-sm(d-.15,d,x)))[:,None],a,g,0,1.)
    def whoosh(s,t,g,d=.6): x=np.arange(int(d*SR))/SR; s.put(n1(bp(noise(d),180,3000))*(np.exp(-((x-d*.6)/(d*.22))**2))[:,None],t,g,0,1.)
    def feet(s,t,g): s.boom(t,.55*g,True,1.0); s.put(one(M1+'brick_scrape.wav',None,.5),t,.5*g,0,.9,.4); s.iron(t,.9*g,13,.36); s.thump(t,1.5*g,32,1.)
    def eyes(s,t): s.thump(t,1.5,36,1.); s.put(one(ga('sfx_shock'),.45,.8,.3),t-.02,.48); s.put(one(up('boom-copyright'),1.2,.55,.9),t,.6)
    def out(s,T=1.8): x=s.m.hall((),T=T,g=.8,seed=9); return sosfilt(butter(2,26,'high',fs=SR,output='sos'),x,axis=0)
def fx1():
    f=FX(C['END']); lev=lambda x:(1.1-.75*sm(0,1.55,x))*(.45+.55*(np.sin(x*23)*np.sin(x*9)>-.1))
    f.turbine(0,1.6,lambda x:.95-.5*sm(0,1.6,x),lev,.85)
    for t in (.35,.8,1.15): f.boom(t,.45,False); 
    f.boom(1.55,.95,True,.7); f.put(one(up('falling'),1.,1.,.6),1.62,.35) if glob.glob('/mnt/user-data/uploads/*falling-metal*') else None
    f.wind(1.9,2.6,.08); n=int(.7*SR); x=np.arange(n)/SR; f.put(n1(lp(noise(.7),80,3))*(sm(0,.65,x)**2)[:,None],1.9,1.1,0,.8,.1)
    f.boom(2.55,.9,True,1.); f.turbine(2.45,3.95,lambda x:.35+.65*sm(0,.5,x)-.55*sm(1.25,1.5,x),lambda x:sm(0,.15,x)*(1.15-.5*sm(.3,1.3,x))*(1-sm(1.36,1.46,x)),1.15); f.whoosh(2.75,.7,.7)
    f.iron(3.9,.3,13,.5); f.wind(3.9,8.35,.10)
    for i,(a,b,p) in enumerate(((C['leg'][0],.2,-.4),(C['leg'][1],.2,.4),(C['sh'],.22,0),(C['arm'],.22,-.3),(C['wing'],.18,.5),(C['gun'],.2,.1))): f.motor(a,a+b,.5,.7,1.05,p); f.clank(a+b,(.8,.85,1.05,.95,.75,1.)[i],i,p); f.steam(a,.45,.22,-p)
    f.motor(C['hat'],C['hat']+.34,.5,.6,1.1); f.iron(C['hat']+.34,.5,6,.6); f.steam(6.1,.8,.25,-.5); f.steam(6.14,.8,.22,.5); f.clank(6.98,.75,1)
    f.eyes(7.28); f.whoosh(7.75,.9,.66); f.feet(8.38,1.1); [f.put(one(f'{M1}brick_scrape{"2" if i%2 else ""}.wav',.16,1.2+f.R.rand(),.1),8.5+i*.07,.10*(1-i/14),f.R.uniform(-.8,.8)) for i in range(12)]
    f.motor(8.95,9.3,.28,.5,.6); f.motor(9.35,9.55,.5,.7,1.1); f.clank(9.55,.95,3); f.iron(9.57,.5,8,.6,.4); return f.out()
def fx2():
    f=FX(D['END']); 
    for t in D['bang']: f.boom(t,.62,False,.9); f.iron(t+.03,.5,5,.5,f.R.uniform(-.6,.6))
    mo=lp(one(up('stationary-petrol'),None,.55),600)[int(2*SR):]; n=int(1.95*SR); x=np.arange(n)/SR; i=np.cumsum(1-.75*sm(1.2,1.95,x)).astype(int).clip(0,len(mo)-1); f.put(mo[i]*(1-sm(1.7,1.95,x))[:,None],0,.7); f.motor(1.27,1.45,.4,.9,.5); f.feet(1.45,.8)
    for t,g in ((1.95,.35),): f.iron(t,g,4,.45); f.put(one(up('toggle-button'),.5,.6),t,.4)
    f.wind(1.5,3.4,.12); [f.put(one(ga('power/zap2'),.18,1.2+.3*k,.1),t,.14,p) for k,(t,p) in enumerate(((2.3,-.4),(2.62,.5)))]; n=int(.5*SR); x=np.arange(n)/SR; h=np.sin(2*np.pi*np.cumsum(70+60*sm(0,.5,x))/SR); f.put(n1(np.stack([h,np.roll(h,60)],1))*(sm(0,.4,x))[:,None],2.97,.35,0,.5,.3)
    f.eyes(3.35)
    for i,t in enumerate(D['ring']): f.motor(t,t+.15,.45,.6,.9); f.clank(t+.15,.8,i)
    for i,t in enumerate(D['legs']): f.motor(t,t+.16,.55,.7,1.2,(-.4,.5,0)[i]); f.steam(t,.5,.3); f.feet(t+.16,.72+.08*i); f.clank(t+.17,.6,i+2,(-.4,.5,0)[i])
    f.motor(5.34,5.8,.7,.5,.95); f.steam(5.34,1.2,.45,-.3); f.steam(5.38,1.2,.40,.4,(1200,6500)); f.clank(5.8,1.05,3)
    for i,t in enumerate(D['bar']): f.motor(t,t+.11,.4,.9,1.2); [f.clank(t+.1+.02*k,.55,i+k+1,(-.6,.6)[k]) for k in (0,1)]
    f.put(one(M1+'brick_scrape.wav',None,.6),6.97,.3); f.iron(6.98,.55,11,.45); f.motor(7.0,7.36,.5,.55,.9); f.steam(6.98,1.0,.40,-.5); f.steam(7.0,1.0,.36,.5); f.clank(7.36,.8,4)
    for i,t in enumerate(D['tube']): f.motor(t,t+.14,.55,.8+.15*i,1.2+.2*i); f.clank(t+.14,.85+.1*i,i*2,(-.3,.3,0)[i])
    f.motor(8.9,9.6,1.5,.5,.7); f.put(bp(one(G+'gong_scrape_2.wav',1.2,.32,.5),90,1900),8.9,.3); f.clank(9.6,1.15,1)
    n=int(.78*SR); x=np.arange(n)/SR; u=x/.78; h=np.sin(2*np.pi*np.cumsum(60+900*u**2.4)/SR)+.5*np.sin(2*np.pi*np.cumsum(90+1350*u**2.4)/SR); f.put(n1(np.stack([h,np.roll(h,50)],1))*(u**1.5)[:,None],9.6,.45,0,.6,.3); z=one(ga('power/zhum'),None,.7); z=np.tile(z,(3,1))[:n]; f.put(z*(u**1.3)[:,None],9.6,.9); f.put(n1(bp(noise(.78),300,5200))*(u**3)[:,None],9.6,.5,0,1.)
    f.put(one(up('cannon_shot'),2.,.55,1.),10.38,1.2); f.boom(10.38,1.15,True,.75); return f.out()
def done(a,b,name,END,ga_=.60,gb=.95):
    n=min(len(a),len(b)); y=master(a[:n]*ga_+b[:n]*gb,.93); k=int(.15*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; sf.write(f'/home/claude/tr/{name}.wav',y,SR); e=lambda z,p,q:round(float(20*np.log10(np.sqrt((z[int(p*SR):int(q*SR)]**2).mean())+1e-9)),1); print(name,len(y)/SR); [print(f'{t:5.1f} mus {e(a*ga_,t,t+.5)} fx {e(b*gb,t,t+.5)} all {e(y,t,t+.5)}') for t in np.arange(0,END-.5,.5)]
if __name__=='__main__':
    w=sys.argv[1:] or ['a','b']; 'a' in w and done(mus1(),fx1(),'warrior',C['END']); 'b' in w and done(mus2(),fx2(),'siege',D['END'])
