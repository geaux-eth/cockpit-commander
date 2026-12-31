"""DOOMTOOTH comes up (GEAUX, Dec 31: "Under the water, I want doomtooth's eyes to glow, but to be opaque and not clearly seen. He's under swamp water. Maybe they're closed too but his slits glow- then he opens his eyes when he surfaces. Trying to create a little suspense.")
Everything under the water is a flat, wavering shape: the deeper he is, the fewer details his outline keeps and the duller the glow. python3 surface.py look t1 t2 ... | film"""
import os,sys,math,subprocess,numpy as np,cv2
R='/home/claude/cockpit-commander/'; K=int(os.environ.get('SK',2)); W,H=360*K,640*K; LONG=float(os.environ.get('BOSS',111)); ZG=.72*LONG/111*K/3; FPS=30; T=11.5
rd=lambda p:cv2.imread(p,-1)
def rs(i,z): i=i.astype(np.float32); i[...,:3]*=i[...,3:]/255; return cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)   # premultiplied
G=cv2.resize(rd(R+'art/grounds/gw1.webp')[...,:3],(400*K,1120*K),interpolation=cv2.INTER_AREA).astype(np.float32)
P=90; pad=lambda i:np.pad(i,((P,P),(P,P),(0,0)))
EY=[pad(rs(rd(R+f'tools/gloom/src/eye/gatorEye_{i}.png'),ZG)) for i in range(6)]; OP=rd(R+'art/bosses/gatorOpen.webp'); OP=pad(rs(OP,ZG))
h,w=EY[0].shape[:2]; YY,XX=np.mgrid[0:h,0:w].astype(np.float32); AL=EY[0][...,3]/255
q=EY[5]; hot=((q[...,2]>150)&(q[...,1]>60)&(q[...,0]<110)&(q[...,2]>q[...,0]+90)); hot[:int(h*.60)]=0; hot[int(h*.70):]=0; HOT=hot.astype(np.float32)   # the two burning slits
ys,xs=np.where(hot); EYX,EYY=xs.mean(),ys.mean()
D=cv2.distanceTransform((AL>.5).astype(np.uint8),cv2.DIST_L2,5); D/=D.max(); hb=cv2.GaussianBlur(HOT,(0,0),26); HI=np.clip(D*.9+hb/hb.max()*.55,0,1)   # what breaks the water first: his brows and eyes, then his back
nz=lambda sh,c,s:cv2.resize(np.random.RandomState(s).rand(sh[0]//c+3,sh[1]//c+3).astype(np.float32),(sh[1]+c,sh[0]+c),interpolation=cv2.INTER_CUBIC)[:sh[0],:sh[1]]
N1,N2=nz((h,w),24,1),nz((h*2,w*2),60,2)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
def warp(m,t,amp): return cv2.remap(m,XX+amp*np.sin(YY/17+t*2.1)+amp*.6*np.sin(YY/7.3-t*3.1),YY+amp*.5*np.sin(XX/21+t*1.7),cv2.INTER_LINEAR)
def step(f,a,s=.10): return np.clip((f-a)/s+.5,0,1)
def lay(c,m,col,al,A):   # a flat tone through a mask, set down with an affine move
    m=cv2.warpAffine(m.astype(np.float32),A,(W,H)); m=(m*al)[...,None]; c[:]=c*(1-m)+np.array(col[::-1],np.float32)*m
def pic(c,i,A): i=cv2.warpAffine(i,A,(W,H),flags=cv2.INTER_LINEAR); c[:]=c*(1-i[...,3:]/255)+i[...,:3]
def aff(x,y,rot,z,ax,ay): a=math.radians(rot); C,S=math.cos(a)*z,math.sin(a)*z; return np.array([[C,-S,x*K-C*ax+S*ay],[S,C,y*K-S*ax-C*ay]],np.float32)
def under(c,t,A,deep,vis,glow):
    """deep 1 = far down, 0 = just under the skin of the water; vis = how much of his shape shows; glow = how hot the slits burn"""
    s=(1.5+15*deep)*K/2; f=cv2.GaussianBlur(AL,(0,0),s); m=step(warp(f,t,1.2+3.2*deep),.46,.10+.10*deep); lay(c,m,(19,24,44),vis,A)
    # murk drifting between him and us: it eats into the glow, so it never holds one clear shape
    mk=np.roll(N2,(int(t*9),int(t*15)),(0,1))[:h,:w]; mk=.45+.75*mk
    g=cv2.GaussianBlur(HOT,(0,0),(2.2+5.5*deep)*K/2); g=g/g.max(); wide=cv2.GaussianBlur(HOT,(0,0),(9+13*deep)*K/2); wide=wide/wide.max(); br=.88+.12*math.sin(t*2.4)
    n=1-deep
    for fld,lv,col,al in((wide,.30,(112,98,60),.34+.10*n),(wide,.58,(164,110,50),.38+.14*n),(g,.46,(206,116,46),.48+.25*n),(g,.76,(244,170,82),.10+.70*n**1.5)): lay(c,step(warp(fld,t,1.5+3.5*deep)*mk,lv,.16),col,al*glow*br,A)
def ripple(c,x,y,P_,al):
    l=np.zeros((H,W),np.uint8)
    for j,(r,a0,a1,wd) in enumerate(P_):
        A_,B_=[],[]
        for i in range(27): u=i/26; a=math.radians(a0+(a1-a0)*u); q_=r*(1+.05*math.sin(a*3+j*2)+.03*math.sin(a*7+j)); tt=wd*1.4*math.sin(math.pi*u)**.7; A_.append(((x+math.cos(a)*(q_+tt))*K,(y+math.sin(a)*(q_+tt)*.72)*K)); B_.append(((x+math.cos(a)*(q_-tt*.4))*K,(y+math.sin(a)*(q_-tt*.4)*.72)*K))
        cv2.fillPoly(l,[np.array(A_+B_[::-1],np.float32).astype(np.int32)],255,cv2.LINE_AA)
    m=(l.astype(np.float32)/255*al)[...,None]; c[:]=c*(1-m)+np.array((200,160,150),np.float32)*m
HE=rs(rd(R+'art/heli-clean.webp'),1); b=np.where(HE[...,3]>20); HE=HE[b[0].min():b[0].max()+1,b[1].min():b[1].max()+1]; HE=cv2.resize(HE,None,fx=30*K/HE.shape[1],fy=30*K/HE.shape[1],interpolation=cv2.INTER_AREA)
RO=rs(rd(R+'art/rotor-s1.webp'),76*K/rd(R+'art/rotor-s1.webp').shape[1]); SH=rd(R+'art/eShell.webp'); SH=rs(SH,12*K/SH.shape[1])
UP=7.3; EO=8.55; MO=9.35
def frame(t):
    o=(1120*2-640-300-t*26)*K; o=o%(1120*K); r=(np.arange(H)+int(o))%(1120*K); c=G[r][:,20*K:380*K].copy()
    # first pass: he slides by underneath, from upper left to lower right, and is gone
    if 1.0<t<6.0:
        u=(t-1.0)/5.0; v=math.sin(math.pi*min(1,u*1.06))**.8 if u*1.06<1 else 0; x,y,ro=70+250*u,40+520*u,-28; under(c,t,aff(x,y,ro,.92,EYX,EYY),1-.25*v,.50*v,1.0*v)
    if t>=5.9:
        a=ss(5.9,7.3,t); A=aff(180,300-10*(1-a),0,.90+.10*a,EYX,EYY); e=ss(UP,UP+1.0,t)
        if e<1: under(c,t,A,1-a*.92,.30+.55*a if t>5.9 else 0,ss(5.9,6.7,t)); 
        if t<5.9+.8: pass
        if t>6.5: k=(t-6.5); ripple(c,180,300,[(30+34*((k*.7+j*.5)%1.5),a0+j*40,a0+j*40+105,1.5) for j in range(3) for a0 in(10,190)],.55*ss(6.5,7.0,t)*(1-.6*e))
        if e>0:
            i=5 if t<EO else max(0,5-int((t-EO)/.06)); im=OP if t>=MO else EY[i]
            th=1.05-1.12*e; m=step(HI+(N1-.5)*.22,th,.03); m=np.maximum(m,1.0 if e>=1 else 0)
            # torn white water where he breaks through, then the flat patches he pushes aside
            al=im[...,3]/255; rim=step(HI+(N1-.5)*.34,th-.12*(1-e)-.02,.04)*al*(1-m); lay(c,rim,(168,176,208),.85,A)
            d=cv2.distanceTransform((al<.5).astype(np.uint8),cv2.DIST_L2,5)/K; n1=np.roll(N1,int(t*7),0)-.5; big=np.roll(N2,int(t*5),1)[:h,:w]-.5; kk=ss(UP+.35,UP+1.1,t); sw=1+1.6*max(0,1-(t-UP-.4)/1.4)
            for R_,col,a_,cut in((8*sw,(94,108,156),.8,-.22),(3.4*sw,(168,176,208),.85,.0)): lay(c,((d<R_*(.75+n1*1.7))&(big+n1*.35>cut)).astype(np.float32)*(al<.5),col,a_*kk,A)
            pic(c,im*m[...,None],A)
    for k in range(8):   # he opens up and fires
        t0=MO+.45+(k//8)*.5
        for g_ in(0,1,2):
            tt=t-(MO+.45+g_*.55)
            if k<7 and tt>0:
                an=math.radians(90+(k-3)*15+(g_%2)*7); x,y=180+math.cos(an)*(14+150*tt),415+math.sin(an)*(14+150*tt)
                gl=np.zeros((H,W),np.float32)
                if y<660: 
                    X,Y=int(x*K),int(y*K); rr=13*K; y0,y1,x0,x1=max(0,Y-rr),min(H,Y+rr),max(0,X-rr),min(W,X+rr)
                    if y0<y1 and x0<x1: yy,xx=np.mgrid[y0:y1,x0:x1]; m=np.clip(1-np.hypot(yy-Y,xx-X)/rr,0,1)[...,None]**1.4*.75; c[y0:y1,x0:x1]=c[y0:y1,x0:x1]*(1-m)+np.array((30,40,255),np.float32)*m
                    pic(c,SH,aff(x,y,math.degrees(an)-90,1,SH.shape[1]/2,SH.shape[0]*.4))
    if EO<=t<EO+.6:   # the light that jumps out as the lids go: only light added, never a cloud laid over him
        f=ss(0,.07,t-EO)*(1-ss(.12,.6,t-EO)); q_=cv2.GaussianBlur(HOT,(0,0),7*K/2)+.0; q_/=q_.max(); q2=cv2.GaussianBlur(HOT,(0,0),20*K/2); q2/=q2.max(); m=cv2.warpAffine((q_*.8+step(q2,.45,.7)*.35).astype(np.float32),aff(180,300,0,1,EYX,EYY),(W,H))[...,None]; c+=m*f*np.array((40,130,235),np.float32)
    hx,hy=196+7*math.sin(t*.9)-40*ss(8.8,10.2,t),556+4*math.sin(t*1.3)
    s=HE[...,3]/255; l=np.zeros((H,W),np.float32); lay(c,s,(29,34,62),.42,aff(hx+13,hy+27,0,.95,HE.shape[1]/2,HE.shape[0]/2)); pic(c,HE,aff(hx,hy,0,1,HE.shape[1]/2,HE.shape[0]/2)); pic(c,RO,aff(hx,hy-9,t*1300%360,1,RO.shape[1]/2,RO.shape[0]/2))
    return np.clip(c,0,255).astype(np.uint8)
if __name__=='__main__':
    if sys.argv[1]=='look': cv2.imwrite('/tmp/surf.jpg',np.hstack([frame(float(t)) for t in sys.argv[2:]])); sys.exit()
    ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p /tmp/surf_v.mp4'.split(),stdin=subprocess.PIPE)
    for i in range(int(T*FPS)): ff.stdin.write(frame(i/FPS).tobytes())
    ff.stdin.close(); ff.wait()
