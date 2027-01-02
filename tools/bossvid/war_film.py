# WARPATH's entrance: music (the train's own tune, brought to the picture) and effects. The cut (Jan 1, 7:35 pm, GEAUX's pull-up): A 0, B 3.2, C 5.9, X pull up 7.5, Y drop in behind 10.4, Z guns 12.6, E fire 15.0, F tape 15.8, end 18.0
from bosses import *; import subprocess; from mage_fx import up,ga,bp,lp,n1,sm,noise
OUT=6.15; PASS=9.3; PULL=7.75; TOP=9.5; WIDE=10.4; TURN=12.9; LOCK=14.55; FIRE=15.4; TAPE=16.05; END=18.0
def music():
    s=Song(146,END/(60/146),0.05); m=s.m; q=s.q; B=lambda t:t/q; N=lambda k:['C','C#','D','D#','E','F','F#','G','G#','A','A#','B'][k%12]+str(k//12-1)
    # the flight in: heat and nothing else. two low notes, a muted trumpet call from nowhere
    s.line(cb,0,'E1:9.5',.45,.6,swell=(.3,1.),att=.5) if False else s.line(cb,0,'E2:9',.45,.55,swell=(.3,1.),att=.5); s.line(vc,.5,'E2+B2:8.6',.45,.30,swell=(.3,1.),att=.6); s.line(vn,1.5,'B5+F6:7',.3,.13,swell=(.3,1.2),att=.9); s.line(tp,2,'E4:1.5~ G4:.5 B4:3',.35,.20,att=.04)
    # the rails: a pulse far off that comes up through the ground, quicker and quicker
    t=3.35; d=.62; i=0
    while t<5.75: s.big(B(t),.16+.10*i**.9,True); s.timp(B(t),'E',.16+.06*i); i%2 and s.bd(B(t),.14+.07*i); t+=d; d=max(.2055,d*.86); i+=1
    s.line(vn,B(4.2),'F5+B5:3.6',.5,.22,swell=(.1,1.3),att=.3); s.line(vc,B(4.4),'E2+F2:3.2',.6,.5,swell=(.15,1.3),att=.3); s.cym(B(4.5),B(1.6),.7); s.roll(B(4.7),B(1.4),'E',.02,.6); s.snr(B(5.1),B(1.0),.01,.35)
    s.line(tp,B(5.25),"E4+G4+C5+D5:.5' -:.12 E4+G4+C5+D5:1.2~'",.95,.26,swell=(.6,1.2)); s.line(hn,B(5.25),"E4+G4:.5' -:.12 E4+G4:1.2'",.9,.28)
    for b in (m.d,m.r): i=int(6.04*SR); j=int(6.13*SR); b[i:j]*=np.linspace(1,.05,j-i)[:,None]
    # out of the tunnel: the whole engine room at once
    b0=15; s.crash(b0,.8); s.one(G+'gong_hit_fff.wav',b0,.7,-.3,.9,.4,4,.8,2); s.org(b0,'E2',4,.5,True)
    for bar in range(5):
        b=b0+bar*4; r,lo,m3=[('E','E2',3),('E','E2',3),('G','G2',4),('F#','F#2',3),('F#','F#2',3)][bar]; L=P(lo); f,o,t3=N(L+7),N(L+12),N(L+m3); pat=[lo,lo,o,lo,lo,f,lo,o]*2; n=16 if bar<4 else 2
        s.line(vcs,b,' '.join(f"{k}:.25{chr(39) if i%4==0 else ''}" for i,k in enumerate(pat[:n])),.8,.62); s.line(vas,b,' '.join(f"{k}:.25" for k in pat[:n]),.7,.45,1); s.line(vns,b,' '.join(f"{[o,f,t3,f][i%4]}:.25" for i in range(n)),.75,.38,2); s.line(cbs,b,f"{lo}:.5' {lo}:.5 "*(n//4),.9,.8)
        s.line(tbs,b,f"{lo}+{f}:.5' -:.25 {lo}+{f}:.25 -:.5 {lo}+{f}:.5 -:.5 {lo}+{f}:.5' -:1",.95,.72); s.line(tus,b,f"{lo}:.5' -:1 {lo}:.5 -:.5 {lo}:.5 -:1",.95,.8)
        for x in range(max(1,n//4)): s.bd(b+x,.95 if x%2==0 else .6); s.big(b+x,.6 if x==0 else .28); s.one(PC+'BrakeDrum1_Hammer_v3_Sum.wav',b+x+.5,.22,.35,.5,.3,.8,.7,.4)
        for x in range(n//2): s.sn(b+.25+x*.5,.09)
        s.sn(b+1,.34); n>12 and s.sn(b+3,.38); s.timp(b,r,.9); s.timp(b+2.5,r,.6)
    s.line(hn,b0,"E4:1' G4:.5 B4:1.5~ A4:.5 G4:.5 F#4:1' G4:.5 E4:2.5~ G4:1' B4:.5 D5:1.5~ B4:.5 G4:.5",.98,.80); s.line(tb,b0,"E4:1' G4:.5 B4:1.5~ A4:.5 G4:.5 F#4:1' G4:.5 E4:2.5~ G4:1' B4:.5 D5:1.5~ B4:.5 G4:.5",.9,.5,-1); s.line(tp,b0+8,"G4:1' B4:.5 D5:1.5~ B4:.5 G4:.5",.9,.5); s.crash(B(WIDE),.6); s.line(vn,B(PULL),'E4:.5 G4:.5 B4:.5 D5:.5 E5:.5 G5:.5 B5:1.5~ A5:.5 G5:1',.95,.34,swell=(.5,1.3)); s.line(tp,B(PULL)+2,"E5:1' G5:1.5~ F#5:.5 E5:1",.9,.42); s.cym(B(PULL),B(TOP-PULL),.5); s.crash(B(TOP),.4)
    # every gun comes round: up by half steps, then it holds its breath
    for i in range(6): a=b0+16.5+i*.5; k=['F#3','G3','G#3','A3','A#3','B3'][i]; s.line(tp,a,f"{k}:.5~",.9,.36+.05*i,1); s.line(hn,a,f"{k}:.5~",.9,.5+.05*i); s.line(tb,a,f"{k}:.5~",.9,.42+.05*i)
    s.crash(B(LOCK),.35); s.timp(B(LOCK),'B',1.); s.big(B(LOCK),.9); s.bd(B(LOCK),.9); s.line(vn,B(LOCK+.05),'B5+C6+F6:1.9',.8,.30,swell=(.35,1.1)); s.line(cb,B(LOCK+.05),'B1:1.9',.7,.6); s.roll(B(LOCK+.1),B(.72),'B',.03,.5)
    for b in (m.d,m.r): i=int((FIRE-.1)*SR); j=int((FIRE-.01)*SR); b[i:j]*=np.linspace(1,.05,j-i)[:,None]
    f=B(FIRE); s.bd(f,1.2); s.big(f,1.2); s.crash(f,.8); s.one(G+'gong_hit_fff.wav',f,.7,-.3,.9,.4,4,.8,2); s.line(tb,f,"E2+B2+E3:3.4'",1.,.95); s.line(hn,f,"E4+B4:3.4'",1.,.8); s.line(tu,f,"E1:3.4'",1.,1.1); s.line(tp,f,"E4+B4:3.2'",1.,.5); s.org(f,'E2',3.6,.8,True); s.timp(f,'E',1.)
    a=B(FIRE+.85); s.line(vcs,a,'E2:.25 '*16,.95,.6); s.line(cbs,a,'E2:.5 '*8,.9,.6)
    for x,g in ((0,.8),(1.5,.55),(2.25,.6),(3,1.)): s.big(a+x,g); s.bd(a+x,g*.8); s.timp(a+x,'E',g*.8); s.line(tbs,a+x,"E2+B2:.5'",.95,.6*g+.1); s.line(tus,a+x,"E1:.5'",.95,.8*g)
    s.line(tb,a+3,"E2+B2+E3:.9'",1.,.9)
    x=m.hall((),T=2.0,g=.9); return sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0)
def fx():
    m=Mix(END+.05); put=lambda a,t,g,pan=0,w=.7,wet=.22:m.put(a.astype(np.float32),t,g,pan,w,wet); R=np.random.RandomState(4)
    def thump(t,g,f=42,d=.7): x=np.arange(int(d*SR))/SR; a=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*26)))/SR)*np.exp(-x*7/d*.9); put(np.stack([a,a],1)*.5,t,g,0,0,.1)
    n=int(END*SR); x=np.arange(n)/SR; w=n1(bp(noise(END),240,1300))*(.55+.3*np.sin(x*.8)+.15*np.sin(x*2.1))[:,None]; put(w*(1-.8*sm(5.6,6.1,x))[:,None],0,.11,0,1.)
    if ENG:
        for t0,t1,g0,g1,r in ((0,3.2,.30,.10,1.),(7.5,10.4,.34,.30,1.12),(10.4,12.6,.42,.26,.98)): a=one(ga('../eng_fighter'),t1-t0,r,.15); put(a*np.linspace(g0,g1,len(a))[:,None],t0,1.,0)
    for t0,g in ((7.62,.30),(10.38,.38)): z=np.arange(int(1.9*SR))/SR; wd=n1(bp(noise(1.9),300,2600))*(np.exp(-((z-.55)/.42)**2))[:,None]; put(wd,t0,g,-.3 if t0<9 else .3,1.)
    # the rails sing and the stones start to dance
    v=one(M1+'vibraring.wav' if os.path.exists(V+M1+'vibraring.wav') else sorted(glob.glob(V+M1+'vibraring*'))[0].replace(V,''),2.9,.7,.4); z=np.arange(len(v))/SR; put(v*(sm(0,2.4,z)**1.5)[:,None],3.3,.34,.2,.9,.5)
    t=3.7
    while t<7.0:
        k=sm(3.6,6.1,t); c=one(f"{M1}brick_scrape{'2' if R.rand()<.5 else ''}.wav",.07+.05*R.rand(),.9+.7*R.rand(),.03); put(c,t,.14+.34*k*R.rand(),R.uniform(-.8,.8),.5,.25); t+=.02+.16*(1-k)*R.rand()+.02*R.rand()
    # the train: GEAUX's steam engine, run faster and brought out of the tunnel; a rumble that's felt; wheels over the joints
    eng=one(up('steam-engine-loop'),None,1.55); L=int((END-3.9)*SR); eng=np.concatenate([eng]*(L//len(eng)+1))[:L]; z=3.9+np.arange(L)/SR
    far=lp(eng,420); lev=np.where(z<OUT,sm(3.7,6.0,z)**1.4*.62,1.)*(1+.7*np.exp(-((z-PASS)/.5)**2)); lev*=np.where(z>LOCK,1-.55*sm(LOCK,LOCK+.3,z),1); mixk=sm(OUT-.05,OUT+.05,z)[:,None]; put((far*1.5*(1-mixk)+eng*mixk)*lev[:,None],3.9,.52,-.1,.9)
    ru=n1(lp(noise(L/SR),95,3))*(lev*(.85+.15*np.sin(z*26)))[:,None]; put(ru,3.9,.75,0,.9,.1); ro=n1(bp(noise(L/SR),120,900))*(np.where(z<OUT,0,1)*lev)[:,None]; put(ro,3.9,.20,0,1.)
    t=OUT+.05; i=0
    while t<FIRE+.4:
        e=(1. if t<LOCK else .45)*(1+.6*np.exp(-((t-PASS)/.6)**2)); 
        for dt,g in ((0,1),(.085,.7)): put(one(f'{M1}metal_hit{[3,5,9][i%3]}.wav',.25,.42,.15),t+dt,.15*e*g,.25*(-1)**i,.6,.25); thump(t+dt,.22*e*g,60,.18)
        t+=.41096*.75 if i%2 else .41096*1.25; i+=1
    wh=one(ga('canyon/toot'),None,.82); put(lp(wh,1500)*1.0,5.2,.35,0,.9,.9); put(wh,7.0,.42,-.3,.9,.5)
    st=one(ga('canyon/hiss'),None,.9); put(st,OUT+.05,.55,.4,1.); put(one(ga('canyon/hiss'),None,1.1),PASS-.1,.40,-.5,1.); put(one(ga('canyon/hiss'),None,.8),TURN-.25,.24,.5,1.)
    put(one(up('large-explosion'),1.9,.62,1.),OUT,.75,0,1.); thump(OUT,1.3,34,1.1)
    # turrets, then locked
    d=LOCK-TURN; n=int(d*SR); x=np.arange(n)/SR; c=one(M1+'chaingrindLoop.wav',None,.5)[:n]; x=x[:len(c)]; put(c*(sm(0,.12,x)*(1-sm(d-.1,d,x)))[:,None],TURN,.42,.1,.9,.35); mo=lp(one(up('stationary-petrol'),None,.5),600)[int(2*SR):int(2*SR)+n]; x=np.arange(len(mo))/SR; put(mo*(sm(0,.1,x)*(1-sm(d-.1,d,x)))[:,None],TURN,.6)
    for t,k,g,p in ((LOCK,11,.95,0),(LOCK+.06,6,.55,-.5),(LOCK+.12,8,.5,.5),(LOCK+.19,13,.4,-.2)): put(one(f'{M1}metal_hit{k}.wav',None,.45),t,g,p,.7,.4); thump(t,.6*g,46,.4)
    put(one(up('cannon_shot'),2.2,.68,1.2),FIRE,1.1); put(one(up('huge-explosion'),1.85,.85,1.),FIRE+.02,1.0,0,1.); put(one(up('large-explosion'),1.85,.72,1.),FIRE+.05,.8,-.3); [put(one(up('cannon_shot'),1.6,.8+.05*i,1.),FIRE+.05+.05*i,.55,(-.5,.5,0)[i]) for i in range(3)]; thump(FIRE,1.7,32,1.2)
    al=one('/tmp/alarm.wav'); put(al[:int((END-TAPE)*SR)],TAPE,.62,0,.6,.1)
    x=m.hall((),T=1.9,g=.8,seed=8); return sosfilt(butter(2,26,'high',fs=SR,output='sos'),x,axis=0)
ENG='noeng' not in __import__('sys').argv
if __name__=='__main__':
    a,b=music(),fx(); n=min(len(a),len(b)); t_=np.arange(n)/SR; ga_=(.58*(1+.7*(1-sm(3.2,5.6,t_))))[:,None]; gb=(1.0-.35*sm(FIRE-.1,FIRE,t_))[:,None]; y=master(a[:n]*ga_+b[:n]*gb,.93); k=int(.25*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; sf.write('/home/claude/war/'+('war2.wav' if ENG else 'war2_noeng.wav'),y,SR); e=lambda z,p,q:round(float(20*np.log10(np.sqrt((z[int(p*SR):int(q*SR)]**2).mean())+1e-9)),1)
for N,p,q in (('in',0,3.2),('rails',3.2,4.8),('near',4.8,6.0),('burst',6.15,7.4),('pull',7.6,9.4),('drop',10.4,12.4),('turn',12.9,14.4),('breath',14.7,15.3),('fire',15.4,16.0),('end',16.2,17.9)): print(N,'music',e(a[:n]*ga_,p,q),'fx',e(b[:n]*gb,p,q),'all',e(y,p,q))
