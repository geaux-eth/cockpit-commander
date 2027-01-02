# DRAKKEN's entrance: music (his theme, brought to the picture) and effects. Times = KT in tools/worlds/drakvid.js
from bosses import *; import subprocess; from mage_fx import up,ga,bp,lp,n1,sm,noise
CUT=[0,3.4,6.3,10.9,14.5,15.3,17.5]; END=17.5; TAPE=15.55; FIRE=14.75; pull=1.304
def music():
    s=Song(60,END,0.05); m=s.m
    # the flight in: open fifths, a cold high note, one horn a long way off
    s.line(cb,0,'D2:6.2',.5,.6,swell=(.3,1.),att=.6); s.line(vc,.2,'D2+A2:6.0',.5,.34,swell=(.3,1.1),att=.6); s.line(vn,.6,'A5+E6:5.6',.3,.15,swell=(.3,1.2),att=.9); s.line(hn,.9,'D4:.9~ C4:.45 D4:1.5',.35,.30,att=.05)
    # the stroke: once, far off, then nearer
    for i,t in enumerate((2.62,3.92,5.22)): s.big(t,.30+.20*i,True); s.bd(t,.22+.20*i); i and s.line(tu,t,'D1:1.0',.5,.25+.2*i)
    s.cym(4.6,1.9,.5); s.roll(4.9,1.6,'D',.02,.5)
    # the dragon: every pull a whole crew
    for i in range(6):
        t=6.52+i*pull; g=.62+.09*i; r='DDCDFA'[i]; lo=r+('2' if r!='A' else '1'); f={'D':'A2','C':'G2','F':'C3','A':'E2'}[r]
        s.big(t,1.1*g+.2); s.bd(t,1.05*g); s.big(t+pull*.5,.42*g); s.big(t+pull*.75,.5*g); s.timp(t,r,.85*g+.1); s.line(tu,t,f'{lo}:1.0',.9,.95*g,-1 if r not in 'A' else 0); s.line(tbs,t,f"{lo}+{f}:.5'",.95,.9*g); s.line(vcs,t,' '.join([f'{lo}:{pull/8}']*8),.7,.62*g,1); s.line(vcv,t,f'{lo}+{f}:{pull}',.8,.55*g); s.one(M1+'chain_grind.wav',t+.03,.16*g,-.5,.7,.4,.6,.6,.3)
    th=[('D4',1.5),('E4',.5),('F4',1),('D4',1),('A3',2)]; t=6.52+pull; u=pull/2
    for k,d in th+[('C4',1),('D4',1)]: s.line(hn,t,f'{k}:{d*u}~',.95,.85); s.line(tb,t,f'{k}:{d*u}~',.85,.5,-1); t+=d*u
    s.org(6.52,'D2',4.3,.55,True); s.org(10.43,'F2+C3+F3',1.3,.20); s.crash(6.52,.28); s.crash(10.95,.5); s.one(G+'gong_hit_ff.wav',10.95,.5,-.3,.9,.4,5,.9,2.5)
    # the guns come round: everything climbs, then holds its breath
    for i in range(4): a=11.75+i*.38; k=['A3','Bb3','B3','C4'][i]; s.line(tb,a,f'{k}:.36~',.9,.5+.07*i); s.line(tp,a,f'{k}:.36~',.8,.34+.06*i,1); s.line(va,a,f'{k}:.38',.9,.45,1)
    s.line(vn,13.3,'C#5+E5+G5:1.25',.8,.34,swell=(.3,1.1)); s.line(cb,13.3,'A1:1.25',.7,.7); s.roll(13.3,1.3,'A',.05,.55)
    # fire
    s.bd(FIRE,1.2); s.big(FIRE,1.2); s.crash(FIRE,.7); s.one(G+'gong_hit_fff.wav',FIRE,.7,-.3,.9,.4,4,.8,2); s.line(tb,FIRE,"D2+A2+D3:1.5'",1.,.95); s.line(hn,FIRE,"D4+A4:1.5'",1.,.8); s.line(tu,FIRE,"D1:1.5'",1.,1.1); s.line(tp,FIRE,"D4+A4:1.4'",1.,.5); s.org(FIRE,'D2',1.6,.9,True); s.timp(FIRE,'D',1.)
    for t,g in ((15.9,.8),(16.55,.55),(16.88,.6),(17.1,1.)): s.big(t,g); s.bd(t,g*.8); s.timp(t,'D',g*.8)
    s.line(tbs,15.9,"D2+A2:.4'",.95,.7); s.line(tus,15.9,"D1:.4'",.95,.8); s.line(vcs,15.5,'D3:.163 '*12,.9,.5); s.line(tb,17.1,"D2+A2+D3:.4'",1.,.9); s.line(tu,17.1,"D1:.4'",1.,1.)
    for b in (m.d,m.r): i=int(13.28*SR); b[i-int(.05*SR):i]*=.999
    x=m.hall((),T=2.6,g=.95); x=sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0); return x
def fx():
    m=Mix(END+.05); put=lambda a,t,g,pan=0,w=.7,wet=.25:m.put(a.astype(np.float32),t,g,pan,w,wet); R=np.random.RandomState(3)
    def thump(t,g,f=42,d=.7): x=np.arange(int(d*SR))/SR; a=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*26)))/SR)*np.exp(-x*7/d*.9); put(np.stack([a,a],1)*.5,t,g,0,0,.1)
    d=END; n=int(d*SR); x=np.arange(n)/SR; w=n1(bp(noise(d),260,1500))*(.55+.3*np.sin(x*.9)+.15*np.sin(x*2.3))[:,None]; put(w*(1-.55*sm(6,8,x))[:,None],0,.10,0,1.)   # wind
    a=one(ga('../eng_fighter'),3.4,1.,.5); 'noeng' in __import__('sys').argv or put(a*np.linspace(.9,.28,len(a))[:,None],0,.34,.3)
    sp=up('water-splash-102'); s2=up('water-splash-02')
    lap=n1(bp(noise(d),380,3000))*(.5+.5*np.sin(x*4.1+2*np.sin(x*.7)))[:,None]**2; put(lap*(sm(3.2,3.8,x)*(1-.3*sm(6,7,x)))[:,None],0,.055,0,1.)
    # ice: a groan from underneath, then cracks running toward you
    put(lp(one(G+'gong_scrape_2.wav',2.4,.42,1.2),900),4.35,.42,-.2,.8,.6); put(lp(one(G+'gong_scrape_1.wav',2.0,.5,1.),1200),5.25,.34,.3,.8,.6)
    for i,t in enumerate((5.05,5.32,5.5,5.72,5.86,6.0,6.12)): put(one(f'{M1}glass_break{(2,4,7,3,8,5,6)[i]}.wav',.6,.42+.03*i,.35),t,.10+.035*i,(-.6,.5,-.3,.7,0,.3,-.5)[i],.7,.5); put(one(f'{M1}brick_scrape{"2" if i%2 else ""}.wav',.5,.55,.3),t,.16+.04*i,(.4,-.5,.3,-.6,0,-.2,.5)[i],.7,.4); thump(t,.25+.07*i,60,.3)
    for t,g in ((5.75,.22),(6.05,.28)): put(one(s2,1.2,.8,.6),t,g,.2,.9)
    # the ship: timber working, oars biting, the bow wave
    for i in range(6):
        t=6.52+i*1.304; g=.5+.08*i; put(one(sp,1.1,.62,.6),t+.05,.26*g,-.5,.9); put(one(sp,1.1,.70,.6),t+.09,.24*g,.5,.9); put(lp(one('VSCO 1 Percussion/varMetal/Cymbals/susp/susp_FX_scrape_1.wav',1.2,.30,.6),700),t+.35,.34*g,(-.4,.4)[i%2],.7,.4); put(one(M1+'chain_loop.wav',.6,.6,.3),t+.5,.07*g,.5); thump(t,.55*g,40,.6)
    n=int(8.4*SR); x=np.arange(n)/SR; bow=n1(bp(noise(8.4),180,2600))*(sm(0,3.5,x)*(.75+.25*np.sin(2*np.pi*x/1.304)))[:,None]; put(bow,6.3,.26,0,1.)
    n=int(3.0*SR); x=np.arange(n)/SR; fu=n1(lp(noise(3.0),420))*(.8+.2*np.sin(x*31)*np.sin(x*7))[:,None]; put(fu*(sm(0,2,x)*(1-sm(2.6,3,x)))[:,None],8.0,.42,0,.8)   # the furnace in its throat
    # turrets turning, then locked
    n=int(1.45*SR); x=np.arange(n)/SR; c=one(M1+'chaingrindLoop.wav',None,.55)[:n]; put(c*(sm(0,.12,x)*(1-sm(1.36,1.45,x)))[:,None],11.9,.34,-.1,.9,.35); mo=lp(one(up('stationary-petrol'),None,.55),600)[int(2*SR):int(2*SR)+n]; put(mo*(sm(0,.1,x[:len(mo)])*(1-sm(1.35,1.45,x[:len(mo)])))[:,None],11.9,.55)
    for t,k,g,p in ((13.30,11,.85,0),(13.36,6,.5,-.5),(13.41,8,.45,.5),(13.47,13,.35,-.2)): put(one(f'{M1}metal_hit{k}.wav',None,.48),t,g,p,.7,.4); thump(t,.5*g,46,.4)
    # all of them at once
    put(one(up('cannon_shot'),2.2,.72,1.2),FIRE,1.1); put(one(up('huge-explosion'),1.85,.9,1.),FIRE+.02,1.0,0,1.); put(one(up('large-explosion'),1.85,.72,1.),FIRE+.05,.8,-.3); put(one(up('cannon_shot'),1.8,.85,1.),FIRE+.13,.6,.5); thump(FIRE,1.7,32,1.2)
    al=one('/tmp/alarm.wav'); put(al[:int((END-TAPE)*SR)],TAPE,.62,0,.6,.1)
    x=m.hall((),T=2.2,g=.85,seed=8); return sosfilt(butter(2,26,'high',fs=SR,output='sos'),x,axis=0)
if __name__=='__main__':
    a,b=music(),fx(); n=min(len(a),len(b)); t_=np.arange(n)/SR; ga_=(.62*(1+.75*(1-sm(3.2,6.4,t_))))[:,None]; gb=(1.25-.55*sm(FIRE-.1,FIRE,t_))[:,None]; y=master(a[:n]*ga_+b[:n]*gb,.93); k=int(.25*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; sf.write('/home/claude/drak/drak'+('_noeng' if 'noeng' in __import__('sys').argv else '')+'.wav',y,SR); e=lambda z,p,q:round(float(20*np.log10(np.sqrt((z[int(p*SR):int(q*SR)]**2).mean())+1e-9)),1)
    for N,p,q in (('in',0,3.4),('ice',3.4,5),('cracks',5,6.4),('dragon 1',6.5,8),('dragon 2',8,10.9),('wide',10.9,13.2),('breath',13.6,14.7),('fire',14.75,15.5),('end',15.6,16.5)): print(N,'music',e(a,p,q),'fx',e(b,p,q),'all',e(y,p,q))
