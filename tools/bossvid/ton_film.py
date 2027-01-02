# TONITRUS's entrance: music (its own tune, the church organ on top of the clouds) and effects. Times = NT in tools/worlds/tonivid.js. `noeng` = without our engine (the game plays the one being flown)
from bosses import *; import subprocess; from mage_fx import up,ga,bp,lp,n1,sm,noise
FL=((5.38,.16),(6.45,.5),(7.45,.7),(8.2,.95),(8.98,1.15)); BURST=9.25; D0=9.4; TURN=12.9; LOCK=13.85; HOT=14.3; FIRE=15.05; TAPE=15.55; END=17.5; ENG='noeng' not in sys.argv
def gone(m,t,f=.03):   # everything played so far ends here for good; what's played after this call isn't touched
    for b in (m.d,m.r): i=int(t*SR); k=int(f*SR); b[i:i+k]*=np.linspace(1,0,k)[:,None]; b[i+k:]=0
def music():
    s=Song(126,END/(60/126),0.05); m=s.m; q=s.q; B=lambda t:t/q
    # GEAUX, Jan 1, 8:07 pm: "the music skips a little". One line from the first second to the break-out: every held note overlaps the next and nothing is ever ducked and let back up. No bell
    s.line(hp,0,"B4:.5 D5:.5 F#5:.5 B5:.5 F#5:.5 D5:.5 G4:.5 B4:.5 D5:.5 G5:.5 D5:.5 B4:.5",.55,.5); s.line(vn,0,'F#5+B5:7.5',.35,.26,swell=(.7,.9),att=.5,rel=.8); s.line(hn,1,"F#4:2~ B4:1~ A4:3.4~",.5,.42,att=.1,rel=.5); s.line(vcv,0,'B2:7.6',.5,.40,att=.3,rel=.9); s.org(0,'B3+D4+F#4',3.9,.05,att=.5); s.org(3.0,'G3+B3+D4',4.2,.05,att=.5)
    # the light goes: the strings lean down a half step into the dark and stay there, the pedal comes up from under them
    s.line(vn,B(2.95),'F5+A#5:6.6',.45,.34,swell=(.75,1.1),att=.8,rel=1.0); s.line(va,B(3.0),'F4+A#4:6.8',.5,.30,swell=(.7,1.1),att=.8,rel=1.0); s.line(vc,B(3.3),'C#3+F#3:13.0',.5,.42,swell=(.35,1.25),att=1.1,rel=.25); s.org(B(3.3),'F#1',B(5.9),.50,True,att=1.6,swell=(.35,1.25)); s.line(cb,B(3.5),'F#1:12.4',.6,.6,swell=(.4,1.3),att=1.0,rel=.25); s.line(hp,B(3.4),'A#4:.75 C#5:.75 F5:3',.4,.34)
    # inside the cloud: a slow pulse that closes up, and a held breath that thickens with every flash
    t=5.5; d=.86; i=0
    while t<9.15: s.big(B(t),.15+.035*i,True); s.bd(B(t)+.02,.08+.045*i); s.timp(B(t),'F#',.14+.05*i); t+=d; d=max(.238,d*.875); i+=1
    s.line(vn,B(5.95),'B5+C6:6.75',.5,.26,swell=(.35,1.5),att=1.0,rel=.2); s.line(va,B(7.35),'F#4+G4:3.85',.6,.34,swell=(.35,1.4),att=.5,rel=.2); s.line(tb,B(7.95),'B2+C3+F#3:2.6',.8,.40,swell=(.25,1.2),att=.4,rel=.15); s.line(tu,B(8.1),'B1:2.3',.8,.5,swell=(.4,1.2),att=.3,rel=.15); s.cym(B(7.7),B(1.52),.85); s.snr(B(8.4),B(.84),.01,.35)
    gone(m,9.34,.45)
    # it breaks out: the whole church at once
    b0=B(D0-.06); s.crash(b0,.9); s.one(G+'gong_hit_fff.wav',b0,.8,-.3,.9,.4,6,.85,3); s.line(hn,b0,"F#4:2' B4:1 A4:3~ G4:2' B4:1.1",1.,.86); s.line(tp,b0,"F#4:2' B4:1 A4:3~ G4:2' B4:1.1",.95,.62); s.line(tb,b0,"F#3:2' B3:1 A3:3~ G3:2' B3:1.1",1.,.66,0); s.line(vnv,b0,"F#5:2' B5:1 A5:3~ G5:2' B5:1.1",.95,.5,att=.03)
    for i,(lo,c,d) in enumerate((('B1','B3+D4+F#4',3),('D2','A3+D4+F#4',3),('G1','B3+D4+G4',3.1))):
        b=b0+i*3; s.org(b,lo,d,.95,True); s.org(b,c,d,.30); s.line(tu,b,f"{lo}:{d-.1}'",.95,.85); s.line(cb,b,f"{lo}:{d-.1}'",.9,.7); s.timp(b,lo[0],1.); s.bd(b,1.); s.timp(b+2,lo[0],.6); s.big(b+2,.45); s.line(vas,b,' '.join(f"{k}:.5" for k in (c.split('+')+c.split('+')[::-1])),.9,.5,1); s.line(vns,b,' '.join(f"{k}:.5" for k in (c.split('+')[::-1]+c.split('+'))),.9,.46,1)
    # every gun comes round and locks; then the crystals: a chord that climbs by half steps and doesn't land
    s.line(vc,B(TURN),'G2+D3:2',.7,.4,swell=(.4,1.2)); s.crash(B(LOCK),.3); s.timp(B(LOCK),'F#',1.); s.bd(B(LOCK),.9); s.big(B(LOCK),.9); s.line(tb,B(LOCK),"F#2+C#3+G3:.8'",.95,.6)
    for i,(a,b_) in enumerate((('F#4+A#4','C#5+E5'),('G4+B4','D5+F5'),('G#4+C5','D#5+F#5'),('A4+C#5','E5+G5'),('A#4+D5','F5+G#5'),('B4+D#5','F#5+A5'))): t=HOT+i*.115; s.line(vn,B(t),f"{b_}:.27",.9,.30+.05*i,1,gate=1.1); s.line(va,B(t),f"{a}:.27",.9,.34+.05*i,1,gate=1.1); s.org(B(t),a,.27,.10+.03*i)
    s.org(B(HOT-.1),'F#1',B(.78),.7,True,swell=(.3,1.2)); s.cym(B(HOT-.1),B(.78),.9); s.roll(B(HOT-.1),B(.78),'F#',.03,.7)
    gone(m,FIRE,.35)
    f=B(FIRE); s.bd(f,1.2); s.big(f,1.2); s.crash(f,.9); s.one(G+'gong_hit_fff.wav',f,.8,-.3,.9,.4,4,.8,2); s.org(f,'B1',5.0,1.1,True); s.org(f,'B3+D4+F#4+B4',5.0,.30); s.line(tb,f,"B2+F#3+B3:4.9'",1.,.9); s.line(hn,f,"D4+F#4:4.9'",1.,.8); s.line(tu,f,"B1:4.9'",1.,1.); s.line(tp,f,"B4+D5:4.6'",1.,.55); s.timp(f,'B',1.)
    a=B(15.9); s.line(vcs,a,'B2:.25 '*13,.95,.55); s.line(cbs,a,'B1:.5 '*6,.9,.6)
    for x,g in ((0,.7),(1,.5),(2,.7),(2.5,.9)): s.big(a+x,g); s.bd(a+x,g*.8); s.timp(a+x,'B',g*.8)
    s.line(tb,a+2.5,"B2+F#3+B3:.8'",1.,.9); s.line(tu,a+2.5,"B1:.8'",1.,1.)
    x=m.hall((),T=2.8,g=1.0); return sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0)
def fx():
    m=Mix(END+.05); put=lambda a,t,g,pan=0,w=.7,wet=.22:m.put(a.astype(np.float32),t,g,pan,w,wet); R=np.random.RandomState(4)
    def thump(t,g,f=42,d=.7): x=np.arange(int(d*SR))/SR; a=np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-x*26)))/SR)*np.exp(-x*7/d*.9); put(np.stack([a,a],1)*.5,t,g,0,0,.1)
    n=int(END*SR); x=np.arange(n)/SR; w=n1(bp(noise(END),240,1300))*(.55+.3*np.sin(x*.8)+.15*np.sin(x*2.1))[:,None]; put(w*(1+1.3*sm(3.3,6,x)*(1-.5*sm(6.2,7.4,x))+1.2*sm(9.2,9.5,x))[:,None],0,.11,0,1.)
    if ENG: a=one(ga('../eng_fighter'),None,1.); a=long(a[int(.1*SR):-int(.1*SR)],int(9.4*SR)); put(a*np.interp(np.arange(len(a))/SR,[0,.25,3,6,9.0,9.4],[0,.30,.17,.08,.04,0])[:,None],0,1.,.2)
    # thunder: GEAUX's big explosions, slowed until they're sky, and a crack on top
    def thunder(t,g,pan=0,crack=1.):
        a=lp(one(up('huge-explosion'),4.,.42,1.8),420); put(a*1.5,t+.05,.95*g,pan,1.,.6); b=lp(one(up('large-explosion'),3.,.36,1.4),260); put(b*1.5,t+.22,.9*g,-pan,1.,.6); z=np.arange(int(.9*SR))/SR; en=sum(gg*np.minimum(1,np.clip(z-t0,0,9)/.004)*np.exp(-np.clip(z-t0,0,9)*k)*(z>=t0) for t0,gg,k in ((0,1.,16),(.055,.6,13),(.13,.75,9),(.27,.35,6))); c=n1(bp(noise(.9),500,6000))*en[:,None]; put(c,t,.34*g*crack,pan,.9,.5); thump(t+.06,.9*g,36,1.0)
    for (t,g),p in zip(FL,(.2,-.35,.35,-.1,0)): thunder(t,g*.8,p)
    thunder(10.6,.5,-.5); thunder(11.75,.45,.5,.8); thunder(15.55,.4,-.4,.6); thunder(16.35,.45,.5,.8)
    # the engines: four great blades, heard through the cloud first and then over our heads
    L=int((END-6.4)*SR); z=6.4+np.arange(L)/SR; h=one(ga('../eng_heli'),None,.46); h=long(h[int(.1*SR):-int(.1*SR)],L); far=lp(h,300); k=sm(BURST-.05,BURST+.1,z)[:,None]; lev=np.where(z<BURST,.35*sm(6.4,9.2,z),1.)*(1+.9*np.exp(-((z-12.2)/.9)**2))*np.where(z>LOCK,.55,1); put((far*1.8*(1-k)+h*k)*lev[:,None],6.4,.62,0,.9,.2)
    ru=n1(lp(noise(L/SR),90,3))*(lev*(.8+.2*np.sin(z*19)))[:,None]; put(ru,6.4,.7,0,.9,.1)
    # out of the cloud
    wsh=n1(bp(noise(2.2),200,2400)); zz=np.arange(len(wsh))/SR; put(wsh*(np.minimum(1,zz/.05)*np.exp(-zz*1.6))[:,None],BURST,.6,0,1.); put(one(up('huge-explosion'),2.4,.6,1.4),BURST+.02,.8,0,1.); thump(BURST+.02,1.4,33,1.2)
    for i,(t,p) in enumerate(((10.2,-.4),(11.1,.4),(12.0,-.2))): put(lp(one(f'{M1}metal_hit{(13,9,14)[i]}.wav',None,.30),900),t,.45,p,.8,.6)
    # turrets, locked
    d=LOCK-TURN; n=int(d*SR); c=one(M1+'chaingrindLoop.wav',None,.5)[:n]; x=np.arange(len(c))/SR; put(c*(sm(0,.12,x)*(1-sm(d-.1,d,x)))[:,None],TURN,.42,.1,.9,.35); mo=lp(one(up('stationary-petrol'),None,.5),600)[int(2*SR):int(2*SR)+n]; x=np.arange(len(mo))/SR; put(mo*(sm(0,.1,x)*(1-sm(d-.1,d,x)))[:,None],TURN,.5)
    for t,k,g,p in ((LOCK,11,.95,0),(LOCK+.06,6,.55,-.5),(LOCK+.12,8,.5,.5),(LOCK+.19,13,.4,-.2)): put(one(f'{M1}metal_hit{k}.wav',None,.45),t,g,p,.7,.4); thump(t,.6*g,46,.4)
    # the crystals take the charge: his electric shock, drawn up in pitch, and glass ringing
    sh=one(ga('sfx_shock'),None,1.); D=FIRE-HOT; nn=int(D*SR); zz=np.arange(nn)/SR; r=.55+1.1*(zz/D)**1.6; ph=(np.cumsum(r)%(len(sh)-2)).astype(int); put(sh[ph]*((zz/D)**1.3)[:,None],HOT,.55,0,.9,.35); ring=np.sin(2*np.pi*np.cumsum(740*(1+.9*(zz/D)**2))/SR)*.22+np.sin(2*np.pi*np.cumsum(1113*(1+.9*(zz/D)**2))/SR)*.14; put(np.stack([ring,ring],1)*((zz/D)**2)[:,None],HOT,.5,0,.5,.5)
    # the beams
    z=np.arange(int(.55*SR))/SR; be=n1(bp(noise(.55),90,3200))*(np.exp(-z*3.4))[:,None]; put(be,FIRE,.9,0,1.,.3); put(one(up('cannon_shot'),2.,.6,1.2),FIRE,.9); put(one(up('huge-explosion'),2.2,.8,1.3),FIRE+.02,1.0,0,1.); put(sh[:int(.5*SR)],FIRE,.6,0,1.); thump(FIRE,1.7,32,1.2)
    al=one('/tmp/alarm.wav'); put(al[:int((END-TAPE)*SR)],TAPE,.60,0,.6,.1)
    x=m.hall((),T=2.4,g=.9,seed=8); return sosfilt(butter(2,26,'high',fs=SR,output='sos'),x,axis=0)
if __name__=='__main__':
    a,b=music(),fx(); n=min(len(a),len(b)); t_=np.arange(n)/SR; ga_=(.62*(1+.6*(1-sm(3.4,8.0,t_))))[:,None]; gb=((1.0-.3*sm(FIRE-.1,FIRE,t_))*(1-.42*sm(9.3,9.9,t_)*(1-sm(12.5,12.9,t_))))[:,None]; ga_=ga_*(1+.30*sm(9.2,9.4,t_)+.45*sm(14.1,14.6,t_)*(1-sm(14.99,15.05,t_)))[:,None]; y=master(a[:n]*ga_+b[:n]*gb,.93); k=int(.25*SR); y[-k:]*=np.linspace(1,0,k)[:,None]; os.makedirs('/home/claude/ton',exist_ok=True); sf.write('/home/claude/ton/'+('ton.wav' if ENG else 'ton_noeng.wav'),y,SR); e=lambda z,p,q:round(float(20*np.log10(np.sqrt((z[int(p*SR):int(q*SR)]**2).mean())+1e-9)),1)
    for N,p,q in (('in',0,2.8),('light',3.2,5.2),('cloud',5.6,6.4),('flash1',6.45,7.4),('flash2',7.45,8.1),('flash3',8.2,8.9),('burst',9.3,10.5),('over',10.5,12.6),('turn',12.9,13.8),('charge',14.3,14.95),('fire',15.05,15.6),('end',15.9,17.3)): print(N,'music',e(a[:n]*ga_,p,q),'fx',e(b[:n]*gb,p,q),'all',e(y,p,q))
    # a skip = the level falling more than 9 dB and coming back inside a quarter of a second
    for N,z in (('music',a[:n]*ga_),('all',y)):
        h=int(.01*SR); L=np.array([20*np.log10(np.sqrt((z[i:i+h*2]**2).mean())+1e-6) for i in range(0,n-h*2,h)]); bad=[round(i*.01,2) for i in range(12,len(L)-26) if L[i-12:i].mean()-L[i]>9 and L[i+1:i+25].max()-L[i]>9 and L[i]>-70]; print('dips in',N,bad)
