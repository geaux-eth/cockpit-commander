"""DOOMTOOTH swims underneath while you're still fighting everybody else (GEAUX, Dec 31: "it would be cool to see him swimming below ominously while the fight happens leading up to that. Kind of a- whoa. Hey. Did you see that?!").
Twice, and nobody says a word about it: 1) only a stretch of him, no eyes, out from under one island and in under the next; 2) all of him, right under your plane, faster than you, his shut eyes glowing.
He is always BEHIND the land, the trees and the walkways (src/gw0_top.png), and only darkens the water. python3 swim.py look t1 t2 ... | film"""
import sys,math,subprocess,numpy as np,cv2
import surface as S
from surface import R,K,W,H,rd,rs,lay,pic,aff,under,ripple,EYX,EYY,ss,step
FPS=30; T=18.6; V=34
LONG=float(__import__('os').environ.get('LONG',67)); DEEP=.88; ZD=LONG/111*DEEP   # his real length in meters (GEAUX, Dec 31, 5:12 pm, on 111 m: "The second pass is definitely too big. Meaning the scale is off"; 67 = a real U-boat); DEEP = he's about 40 m under, and the camera is about 300 m above the water, so he looks that much smaller

o_=lambda t:1023-V*t
G=cv2.resize(rd(R+'art/grounds/gw0.webp')[...,:3],(400*K,1120*K),interpolation=cv2.INTER_AREA).astype(np.float32)
TP=cv2.resize(rd(R+'tools/gloom/src/gw0_top.png'),(400*K,1120*K),interpolation=cv2.INTER_AREA); TP=(TP if TP.ndim==2 else TP[...,0]).astype(np.float32)/255
def spr(f,w=None,z=None):
    i=rd(R+f); b=np.where(i[...,3]>20); i=i[b[0].min():b[0].max()+1,b[1].min():b[1].max()+1]; return rs(i,w*K/i.shape[1] if w else z*K/3)
padp=lambda i,p:np.pad(i,((p,p),(p,p),(0,0)))
def foamed(i,seed,r1=6,r2=2.4):
    i=padp(i,14*K); al=i[...,3]; d=cv2.distanceTransform((al<128).astype(np.uint8),cv2.DIST_L2,5)/K; n,g=S.nz(al.shape,9*K,seed)-.5,S.nz(al.shape,26*K,seed+1)-.5; f=np.zeros_like(i)
    for r,col,a,c in((r1,(156,108,94),.8,-.22),(r2,(208,176,168),.85,.02)): m=cv2.GaussianBlur(((d<r*(.75+n*1.7))&(g+n*.35>c)).astype(np.float32),(0,0),.8)[...,None]*a; f=f*(1-m); f[...,:3]+=np.array(col,np.float32)*m; f[...,3:]+=255*m
    return i,f
SUB,SUBF=foamed(spr('tools/gloom/src/psub_0.png',z=.46),5); BAR,BARF=foamed(spr('tools/gloom/src/barge_0.png',z=.43),3); HO=spr('tools/gloom/src/whouse_0.png',z=.47); HW=spr('tools/gloom/src/whouse_1.png',z=.47)
sd=cv2.distanceTransform((SUB[...,3]>128).astype(np.uint8),cv2.DIST_L2,5); sd/=sd.max()
BAT=cv2.rotate(spr('art/duel/top5.webp',62),cv2.ROTATE_180); FI=spr('art/fighter-clean.webp',63); PR=[spr(f'art/prop2/e{i}.png',36) for i in(1,2,3,4)]; TR=rd(R+'art/tracerF.webp'); TR=rs(TR,20*K/max(TR.shape[:2])); IM=[spr(f'art/impact{i}.webp',22) for i in(1,2,3,4)]
BM=[rs(rd(R+f'art/fx2/boomS{i}.png'),K*1.0*110/310) for i in range(1,8)]; BB=[rs(rd(R+f'art/fx2/boomB{i}.png'),K*1.0*170/310) for i in range(1,8)]; ES=rd(R+'art/eShell.webp'); BIG=rs(ES,22*K/ES.shape[1]); ES=rs(ES,12*K/ES.shape[1])
MZ=spr('art/muzzle2.webp',14)
def at(c,i,x,y,rot=0,z=1): 
    if -140<y<780: pic(c,i,aff(x,y,rot,z,i.shape[1]/2,i.shape[0]/2))
def shade(c,i,x,y,al=.42,z=1): lay(c,i[...,3]/255,(29,34,62),al,aff(x,y,0,z,i.shape[1]/2,i.shape[0]/2))
KN=lambda P:(lambda t:float(np.interp(t,*zip(*P))))
_px=KN([(0,185),(1.0,112),(1.7,118),(2.6,248),(3.5,252),(4.5,178),(5.9,150),(6.7,92),(7.2,96),(7.9,168),(8.3,170),(9.0,236),(9.4,236),(10.4,214),(11.3,112),(11.9,112),(13.0,215),(14.0,284),(15.7,286),(17.2,210),(19,190)])
px=lambda t:sum(_px(t+k*.09) for k in range(-3,4))/7
py=lambda t:552+6*math.sin(t*1.1)
# who's in the fight: (kind, ...) positions on the ground are in the ground's own px
BT=[(-1.2,108,1.45),(-.9,300,None),(.1,60,None),(5.2,95,7.05),(5.7,170,8.15),(6.3,238,9.25),(8.9,60,None),(9.6,112,11.75),(10.4,322,None),(13.2,70,None)]   # starts, x, when it's shot down
bat=lambda b,t:(b[1]+13*math.sin((t-b[0])*1.7+b[1]),-40+(64+(b[1]*7%23))*(t-b[0]))
HS=(258-20,1318,3.3); BG=(302-20,800,15.7); SB=[(196-20,1105,1.0,4.9),(208-20,712,9.9,12.7)]   # sub: x, y, up, down
def rises(s,t): return ss(s[2],s[2]+.7,t)*(1-ss(s[3],s[3]+.9,t))
SHOT=[]
def sh(t0,x,y,an,v=118,big=0): SHOT.append((t0,x,y,math.radians(an),v,big))
def aim(t0,x,y,off=0,**k): sh(t0,x,y,math.degrees(math.atan2(py(t0)-y,px(t0)-x))+off,**k)
for b in BT:
    for q in(1.3,2.7,4.1):
        t=b[0]+q; x,y=bat(b,t)
        if t>0 and y<400 and (b[2] is None or t<b[2]-.1): sh(t,x-5,y+22,90); sh(t,x+5,y+22,90)
for t in(.5,.68,1.7,1.88,2.9): aim(t,HS[0]+4,HS[1]-o_(t)+34)
for s,ts in zip(SB,((2.0,2.2,3.3,3.5,4.4),(10.8,11.0,11.9))):
    for t in ts: aim(t,s[0],s[1]-o_(t)+30,off=9)
for t in(7.6,): aim(t,BG[0],BG[1]-o_(t),big=1,v=105)
for t in(5.9,14.6): 
    for k in range(10): sh(t,BG[0],BG[1]-o_(t),36*k+9,95)
pos=lambda s,t:(s[1]+math.cos(s[3])*s[4]*(t-s[0]),s[2]+math.sin(s[3])*s[4]*(t-s[0]))
SHOT=[s for s in SHOT if all(math.hypot(pos(s,s[0]+j*.05)[0]-px(s[0]+j*.05),pos(s,s[0]+j*.05)[1]-py(s[0]+j*.05))>30 for j in range(140))]
def targets(t):
    q=[(*bat(b,t),20) for b in BT if t>b[0] and (b[2] is None or t<b[2])]
    if t<HS[2]: q.append((HS[0],HS[1]-o_(t)+18,26))
    if t<BG[2]: q.append((BG[0],BG[1]-o_(t)+20,20))
    q+=[(s[0],s[1]-o_(t)+26,16) for s in SB if rises(s,t)>.8]; return [a for a in q if 0<a[1]<520]
BUL=[]
for j in range(int(16.4/.11)):
    t0=j*.11
    x=px(t0)
    for dx in(-9,9):
        t=t0; end=t0+.95
        while t<end:
            y=526-640*(t-t0)
            if any(abs(x-a)<r and abs(y-b)<16 for a,b,r in targets(t)): end=t; break
            t+=.016
        BUL.append((t0,x+dx,end,526-640*(end-t0)))
BOOM=[(b[2],*bat(b,b[2]),0) for b in BT if b[2]]+[(HS[2],HS[0],HS[1],1),(HS[2]+.22,HS[0]-18,HS[1]+12,2),(BG[2],BG[0],BG[1],1),(BG[2]+.2,BG[0]+8,BG[1]+16,2)]
# 1: a stretch of him between two islands
PA=[(395,1322),(300,1296),(200,1268),(100,1246),(10,1236),(-130,1220),(-420,1200)]
def one(t):
    u=(t-2.9)/4.6
    if not 0<u<1: return None
    f=lambda u:(float(np.interp(u*6,range(7),[p[0] for p in PA]))-20,float(np.interp(u*6,range(7),[p[1] for p in PA])))
    g=lambda u:np.mean([f(min(1,max(0,u+k*.03))) for k in range(-3,4)],0); a,b=g(u-.02),g(u+.02); x,y=g(u); return x,y,math.degrees(math.atan2(-(b[0]-a[0]),b[1]-a[1]))
# 2: straight under you and away up the channel
PB=[(1560,172),(1400,160),(1290,150),(1120,140),(985,128),(870,186),(770,238),(620,250),(420,210),(0,190)]
def two(t):
    if not 8.9<t<18.2: return None
    wy=lambda t:740-118*(t-8.9)+o_(t); q=lambda y:float(np.interp(y,[p[0] for p in PB][::-1],[p[1] for p in PB][::-1]))-20; g=lambda y:np.mean([q(y+k*22) for k in range(-4,5)]); y=wy(t); return g(y),y,math.degrees(math.atan2(-(g(y-60)-g(y+60)),-120))
def frame(t):
    o=o_(t); r=(np.arange(H)+int(round(o*K)))%(1120*K); g=G[r][:,20*K:380*K]; c=g.copy(); top=TP[r][:,20*K:380*K][...,None]
    p=one(t)
    if p: under(c,t,aff(p[0],p[1]-o,p[2],ZD,EYX,EYY),.86,.52,0)
    p=two(t)
    if p:
        d=.50-.28*ss(9.5,11.5,t); x,y=p[0],p[1]-o; under(c,t,aff(x,y,p[2],ZD,EYX,EYY),d,.62,1.5)
    c=c*(1-top)+g*top
    rock=lambda x,y,t:0 if two(t) is None else math.exp(-((two(t)[1]-y)/170)**2)*math.sin(t*7)
    for s in SB:
        x,y=s[0],s[1]-o; e=rises(s,t); v=ss(s[2]-1.2,s[2],t)*(1-ss(s[3]+.9,s[3]+2,t)); A=aff(x,y,0,1,SUB.shape[1]/2,SUB.shape[0]/2)
        if v>0 and -80<y<700:
            if e<1: lay(c,S.cv2.GaussianBlur(SUB[...,3]/255,(0,0),2*K/2),(24,27,50),.6*v*(1-e),A)
            if .02<e: m=step(sd+.12,1.1-1.1*e,.06) if e<1 else np.ones_like(sd); m=m[...,None]; pic(c,SUBF*ss(.3,1,e),A); pic(c,SUB*m,A)
            if 0<v<1 or 0<e<1: ripple(c,x,y,[(26+22*((t*.8+j*.5)%1),a0+j*30,a0+j*30+95,1.2) for j in(0,1) for a0 in(15,195)],.5)
    y=HS[1]-o
    if y<740: im=HO if t<HS[2]+.12 else HW; shade(c,im,HS[0]+5,y+8,.5); at(c,im,HS[0],y)
    y=BG[1]-o
    if y>-90:
        if t<BG[2]+.12: q=9*rock(BG[0],BG[1],t); A=(BG[0]+q*.3,y,14+q); at(c,BARF,*A); at(c,BAR,*A)
        else: z=1-ss(BG[2]+.2,BG[2]+1.6,t); pic(c,BARF*z,aff(BG[0],y,14,1,BARF.shape[1]/2,BARF.shape[0]/2)); lay(c,BAR[...,3]/255,(24,27,50),.6*z,aff(BG[0],y,14,1,BAR.shape[1]/2,BAR.shape[0]/2))
    B=[(b,*bat(b,t)) for b in BT if t>b[0] and (b[2] is None or t<b[2])]
    for b,x,y in B: shade(c,BAT,x+13,y+27)
    fx=px(t); fy=py(t); bank=max(-1,min(1,(px(t+.1)-px(t-.1))/18)); shade(c,FI,fx+13,fy+27)
    for b,x,y in B: at(c,BAT,x,y,5*math.sin(t*2+b[1]))
    for t0,x,end,ye in BUL:
        if t0<=t<end: y=526-640*(t-t0); at(c,TR,x,y)
        elif end<=t<end+.12 and ye>0 and end<t0+.94: at(c,IM[min(3,int((t-end)/.03))],x,ye)
    A=aff(fx,fy,bank*9,1,FI.shape[1]/2,FI.shape[0]/2); A[:,0]*=1-.16*abs(bank); A[0,2]+=.16*abs(bank)*FI.shape[1]/2; pic(c,FI,A)
    a=math.radians(bank*9); at(c,PR[int(t*FPS)%4],fx+math.sin(a)*27,fy-math.cos(a)*27,bank*9)
    if t<16.3 and t%.11<.045: at(c,MZ,fx-9,fy-24); at(c,MZ,fx+9,fy-24)
    for s in SHOT:
        if t>s[0]:
            x,y=pos(s,t)
            if -20<x<380 and -20<y<660:
                X,Y=int(x*K),int(y*K); rr=(24 if s[5] else 13)*K; y0,y1,x0,x1=max(0,Y-rr),min(H,Y+rr),max(0,X-rr),min(W,X+rr)
                if y0<y1 and x0<x1: yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.clip(1-np.hypot(yy-Y,xx-X)/rr,0,1)[...,None]**1.4*.75; c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-m)+np.array((30,40,255),np.float32)*m
                i=BIG if s[5] else ES; pic(c,i,aff(x,y,math.degrees(s[3])-90,1,i.shape[1]/2,i.shape[0]*.4))
    for t0,x,y,kd in BOOM:
        u=(t-t0)/(.62 if kd!=1 else .8)
        if 0<=u<1: at(c,(BB if kd==1 else BM)[int(u*7)],x,y-(o if kd else 0))
    return np.clip(c,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='look': q=[frame(float(t)) for t in sys.argv[2:]]; cv2.imwrite('/tmp/swim.jpg',cv2.resize(np.hstack(q),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA) if len(q)>3 else np.hstack(q)); sys.exit()
    if sys.argv[1]=='cues': print(BOOM,sorted({round(s[0],2) for s in SHOT})); sys.exit()
    ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/swim_tmp.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(T*FPS)): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait(); import os; os.rename('/tmp/swim_tmp.mp4','/tmp/swim_v.mp4')
    # sound: the fight and Gloomwater's own music, which sinks under a low rumble while he's below you
    SR=44100; N=int(T*SR); mix=np.zeros((N,2),np.float32)
    def snd(f,sp=1.,ss_=0): q=subprocess.run(['ffmpeg','-v','error','-ss',str(ss_),'-i',R+'audio/'+f+'.mp3','-af',f'asetrate={int(44100*sp)},aresample=44100','-ac','2','-ar','44100','-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(q,np.float32).reshape(-1,2)
    def add(a,t,v): i=int(t*SR); n=min(len(a),N-i); mix[i:i+n]+=a[:n]*v if i>=0 and n>0 else 0
    tt=np.arange(N)/SR; duck=1-.72*np.interp(tt,[8.8,10.2,14.6,17.4],[0,1,1,0]); mu=snd('mission6',1,6)[:N]; mix[:len(mu)]+=mu*(duck[:len(mu),None]*.42); en=snd('eng_fighter'); en=np.tile(en,(N//len(en)+1,1))[:N]; mix+=en*.10
    gun=[snd(f'sfx/sfx_gunF{i}') for i in(1,2,3)]; [add(gun[j%3],j*.11,.10*float(np.interp(j*.11,[8.8,10.2,14.6,17.4],[1,.55,.55,1]))) for j in range(int(16.3/.11))]
    ef=[snd(f'sfx/sfx_eFire{i}') for i in(1,2,3,4)]; [add(ef[k%4],t0,.16) for k,t0 in enumerate(sorted({round(s[0],2) for s in SHOT}))]
    bs,bb=snd('sfx/sfx_crashS'),snd('sfx/sfx_boom'); [add(bb if k else bs,t0,.5) for t0,x,y,k in BOOM]; sp=snd('sfx/sfx_splashS'); [add(sp,t0,.35) for t0 in(1.1,4.9,10.0,12.7,16.0)]
    r=np.random.RandomState(4).randn(N).astype(np.float32); F=np.fft.rfft(r); fr=np.fft.rfftfreq(N,1/SR); F*=np.exp(-((fr-62)/34)**2); r=np.fft.irfft(F,N).astype(np.float32); r/=np.abs(r).max(); swell=np.interp(tt,[2.6,4.2,6.0,7.6,8.6,10.6,14.2,17.4],[0,.28,.28,0,0,.95,.8,0])*(.8+.2*np.sin(tt*2*np.pi*.8)); growl=snd('sfx/sfx_boom',.32); add(growl,9.7,.5); add(growl,11.6,.35); mix+=(np.tanh(r*2.6)*swell*.55)[:,None]
    fade=np.interp(tt,[0,.2,T-1.0,T],[0,1,1,0]); mix=np.tanh(mix*1.15)*fade[:,None]; subprocess.run('ffmpeg -v error -y -f f32le -ar 44100 -ac 2 -i - -i /tmp/swim_v.mp4 -map 1:v -map 0:a -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart'.split()+['/home/claude/DOOMTOOTH underneath.mp4'],input=mix.astype(np.float32).tobytes(),check=True); print(np.abs(mix).max())
