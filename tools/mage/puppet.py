# The Dark Mage, GEAUX's four drawings made to move. Nothing is redrawn: his own lines are bent a little (breath, arms, hat tip, brows), and only what is made of magic is new each drawing (the fire round his eyes, the ball), by rising noise eating into the shape, as in tools/duel/fire.py
import cv2,numpy as np,sys
K=2; S0=627*K
SRC=cv2.cvtColor(cv2.imread('half.png'),cv2.COLOR_BGR2RGB).astype(np.float32)
rng=np.random.RandomState(4)
def tile(n,o=4):
    a=np.zeros((256,256),np.float32);w=1;s=0
    for k in range(o):
        m=n*2**k; g=rng.rand(m,m).astype(np.float32); g=np.pad(g,((2,2),(2,2)),mode='wrap'); u=cv2.resize(g,None,fx=256/m,fy=256/m,interpolation=cv2.INTER_CUBIC); p=int(2*256/m); a+=w*u[p:p+256,p:p+256]; s+=w; w*=.5
    a/=s; return (a-a.mean())/a.std()
T1,T2=tile(8),tile(6)
def samp(T,x,y): return cv2.remap(T,np.mod(x,256).astype(np.float32),np.mod(y,256).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
# seeds on the sheet, in his own pixels (1254 wide)
P={1:dict(o=(0,0),eyes=[(317,217),(402,205)],brow=[(307,179),(394,172)],mouth=(365,266),mw=.62,tip=(168,100),foot=(338,606)),
   2:dict(o=(627,0),eyes=[(913,215),(1005,207)],brow=[(908,180),(995,175)],mouth=(988,262),mw=.62,tip=(760,108),foot=(928,606)),
   3:dict(o=(0,627),eyes=[(325,855),(425,855)],brow=[(337,825),(430,823)],mouth=(363,950),tip=(172,733),foot=(290,1230)),
   4:dict(o=(627,627),eyes=[(893,835),(973,822)],brow=[(880,803),(963,790)],mouth=(935,915),tip=(724,733),foot=(890,1230))}
def comp(mask,pt):
    n,l=cv2.connectedComponents(mask.astype(np.uint8),connectivity=4); v=l[pt[1],pt[0]]
    if v==0:
        ys,xs=np.nonzero(l); i=np.argmin((ys-pt[1])**2+(xs-pt[0])**2); v=l[ys[i],xs[i]]
    return l==v
def build(k):
    q=P[k]; ox,oy=q['o']; im=SRC[oy*K:oy*K+S0,ox*K:ox*K+S0].copy(); L=lambda p:(int((p[0]-ox)*K),int((p[1]-oy)*K)); r,g,b=im[...,0],im[...,1],im[...,2]
    ex=g-np.maximum(r,b); al=1-np.clip((ex-30)/170,0,1); lim=np.maximum(r,b)+6; im[...,1]=np.where(ex>6,lim,g); g=im[...,1]
    d=dict(k=k,L=L,q=q)
    # the eyes: white and red together, then plain skin where they were
    white=(r>236)&(g>226)&(b>222)&(np.abs(r-b)<22); rd=(r>215)&(g<78)&(b<95)
    E=np.zeros(r.shape,bool)
    for p in q['eyes']:
        x,y=L(p); box=np.zeros(r.shape,bool); box[max(0,y-58*K):y+55*K,max(0,x-72*K):x+72*K]=1; w=comp(white&box,(x,y)); z=cv2.dilate(w.astype(np.uint8),np.ones((3,3)),iterations=14*K//2)>0; E|=w|comp((rd|w)&box,(x,y))|(z&rd&box)
    E=cv2.morphologyEx(E.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
    d['E']=E; fat=cv2.dilate(E.astype(np.uint8),np.ones((5,5)),iterations=1)>0; dark=(im.sum(2)<190)
    brow=np.zeros(r.shape,bool); cream=(r>225)&(g>205)&(b>180)&~fat
    for p in q['brow']: brow|=comp(cream,L(p))
    brow=cv2.dilate(brow.astype(np.uint8),np.ones((3,3)),iterations=4*K)>0; d['brow']=brow
    skin=np.median(im[(np.abs(r-170)<22)&(np.abs(g-140)<22)&(np.abs(b-145)<25)&(al>.99)],0) if k else 0
    d['skin']=skin
    d['im']=im; d['al']=al; d['fat']=fat; d['dark']=dark
    return d

CREAM=np.float32([253,232,213])
def mouthcut(d):
    im=d['im']; r,g,b=im[...,0],im[...,1],im[...,2]; x,y=d['L'](d['q']['mouth']); box=np.zeros(r.shape,np.uint8); box[y-62*K:y+58*K,x-62*K:x+62*K]=1
    red=(((r>60)&(g<110)&(r-g>55)).astype(np.uint8)&box); red=cv2.morphologyEx(red,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(red); top=st[1:,4].max(); red=np.isin(l,[c for c in range(1,n) if st[c,4]>top*.12]).astype(np.uint8); red[:y-42*K]=0; rx,ry,rw,rh=cv2.boundingRect(red); ink=im.max(2)<62
    n,l,st,_=cv2.connectedComponentsWithStats((~ink).astype(np.uint8),connectivity=4); m=red.copy()
    for c in np.unique(l[ry-16*K:ry+rh,rx:rx+rw]):
        X,Y,w,h,a=st[c]
        if c and X>rx-8*K and X+w<rx+rw+8*K and Y>ry-20*K and Y+h<ry+rh+8*K and a>40: m[l==c]=1
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9)),iterations=2); f=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11*K+1,11*K+1))); a=((m>0)|((f>0)&(im.max(2)<150)&(im.max(2)-im.min(2)<70))).astype(np.uint8); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5))); a=cv2.morphologyEx(a,cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(a); a=(l==1+st[1:,4].argmax()).astype(np.uint8); return a,cv2.boundingRect(a)
def cream(d,y0,y1,x0,x1):
    q=d['im'][y0:y1,x0:x1].reshape(-1,3); q=q[(q.sum(1)>640)&(q[:,0]-q[:,2]>18)]; return np.median(q,0)
D={}
def load():
    for k in P: D[k]=build(k)
    for k in (3,4):
        d=D[k]; m,(x,y,w,h)=mouthcut(d); d['mm']=m; d['mr']=(x,y,w,h); c=np.zeros((h,w,4),np.float32); c[...,:3]=d['im'][y:y+h,x:x+w]; c[...,3]=cv2.GaussianBlur(m[y:y+h,x:x+w].astype(np.float32),(3,3),0); d['spr']=c
        im=d['im']; im[cv2.dilate(m,np.ones((7,7)))>0]=cream(d,y-10*K,y+h+14*K,x-10*K,x+w+10*K)
    for k in (1,2):
        d=D[k]; x,y=d['L'](P[k]['mouth']); d['open']=d['im'].copy(); c=cream(d,y-2*K,y+20*K,x-40*K,x+40*K); y0,x0=y-24*K,x-60*K; q=d['open'][y0:y+26*K,x0:x+62*K]; n,l,st,_=cv2.connectedComponentsWithStats((q.sum(2)<470).astype(np.uint8)); z=np.zeros(l.shape,np.uint8)
        for v in range(1,n):
            if st[v,0]>2 and st[v,1]>2 and st[v,0]+st[v,2]<l.shape[1]-2 and st[v,1]+st[v,3]<l.shape[0]-2: z[l==v]=1
        q[cv2.dilate(z,np.ones((9,9)))>0]=c; d['spr']=D[4]['spr']
    # the loose sparks come off pose 1: they fly now
    d=D[1]
    for im in (d['im'],d['open']):
        r,g,b=im[...,0],im[...,1],im[...,2]; cx,cy=d['L']((352,390)); Y,X=np.mgrid[:S0,:S0]; m=((r>222)&(g<62)&(b<86)&(np.hypot(X-cx,Y-cy)>97*K)&(Y>290*K)).astype(np.uint8); m=cv2.dilate(m,np.ones((7,7))); im[:]=cv2.inpaint(im.clip(0,255).astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(np.float32)
    for k in P:   # what the fire is drawn on: skin where the eyes were; how deep inside the shape each dot is
        d=D[k]; d['sd']=cv2.distanceTransform(d['E'].astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((~d['E']).astype(np.uint8),cv2.DIST_L2,5); ys,xs=np.nonzero(d['E']); p=16*K; d['roi']=(max(0,ys.min()-p),min(S0,ys.max()+p),max(0,xs.min()-p),min(S0,xs.max()+p))
        for n in ('im','open'):
            if n in d: q=d[n]; near=cv2.dilate(d['E'].astype(np.uint8),np.ones((3,3)),iterations=2)>0; keep=(q.sum(2)<330); q[near&~(keep&~d['E'])]=d['skin']
RED=np.float32([255,38,54]);WH=np.float32([255,250,250]);MG=np.float32([255,38,240])
def eyes(d,im,t,heat):
    y0,y1,x0,x1=d['roi']; Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); f=d['sd'][y0:y1,x0:x1]/K; ts=int(t*12)/12; n=samp(T1,X*.42/K*1.0,Y*.30/K+ts*62)*.62+samp(T2,X*.9/K+ts*9,Y*.62/K+ts*95)*.38
    up=.35+.65*ss(.2,.9,1-(Y-y0)/(y1-y0)); a=(2.0+2.6*heat)*up; e=f+n*a+heat*1.2; q=im[y0:y1,x0:x1]; free=~d['brow'][y0:y1,x0:x1]&~((q.sum(2)<230)&(f<0)); R=ss(-.5,.5,e)[...,None]*free[...,None]; W=ss(-.5,.5,e-(6.6+1.4*heat))[...,None]*free[...,None]; q[:]=q*(1-R)+RED*R; q[:]=q*(1-W)+WH*W
def ball(im,al,cx,cy,R,t,mn=0):
    """torn rings of magic, each eaten into by noise that runs outward"""
    p=int(R*1.75)+6; x0,x1,y0,y1=max(0,int(cx)-p),min(im.shape[1],int(cx)+p),max(0,int(cy)-p),min(im.shape[0],int(cy)+p)
    if x1<=x0 or y1<=y0 or R<3: return
    Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=(X-cx)/R,(Y-cy)/R; r=np.hypot(dx,dy); a=np.arctan2(dy,dx); ts=int(t*12)/12; u=a*256/6.2832
    n=samp(T1,u*1.0+ts*10,r*46-ts*92)*.6+samp(T2,u*2-ts*17,r*70-ts*140)*.4; m2=samp(T2,u-ts*40+r*60,r*40+ts*30)
    q=im[y0:y1,x0:x1]; A=al[y0:y1,x0:x1]; aa=2.2/R
    sw=samp(T1,u*1.0+r*95+ts*55,r*20-ts*14); mg=samp(T2,u*1.3-r*60+ts*48,r*26+ts*20)
    for lim,amp,c,nn in ((1.07,.12,WH,n),(.89,.08,RED,n),(.66,.11,MG,m2),(.35,.06,WH,n),(0,0,MG,mg),(0,0,WH,sw)):
        e=lim-r-nn*amp
        if amp==0 and c is MG: e=np.minimum((mg-1.0)*.13,np.minimum(.86-r,r-.52))
        if amp==0 and c is WH: e=np.minimum((sw-1.25)*.10,np.minimum(.97-r,r-.46))
        w=ss(-aa,aa,e)[...,None]; q[:]=q*(1-w)+c*w; A[:]=np.maximum(A,w[...,0])
def sparks(im,al,cx,cy,R,t,n=9):
    for i in range(n):
        u=(t*(.55+.05*(i%4))+i*.377)%1; a=i*2.4+int(t*(.55+.05*(i%4))+i*.377)*1.9; r=R*(.95+.75*u); s=(1-u)*R*.085*(1+(i%3)*.5); x,y=cx+np.cos(a)*r,cy+np.sin(a)*r*.9-u*u*R*.35
        if s>1.2: z=np.zeros(im.shape[:2],np.float32) if 0 else None; x0,x1,y0,y1=int(x-s-3),int(x+s+4),int(y-s-3),int(y+s+4)
        else: continue
        if x0<0 or y0<0 or x1>im.shape[1] or y1>im.shape[0]: continue
        Y,X=np.mgrid[y0:y1,x0:x1]; w=ss(-1,1,s-np.hypot(X-x,Y-y))[...,None]; q=im[y0:y1,x0:x1]; q[:]=q*(1-w)+RED*w; al[y0:y1,x0:x1]=np.maximum(al[y0:y1,x0:x1],w[...,0])
def mouth(d,im,o):
    k=d['k']; c=d['spr']; h,w=c.shape[:2]; sx=1 if k>2 else .74; sy=(.42+.58*o) if k>2 else (.22+.42*o); x,y=d['L'](d['q']['mouth']); 
    if k>2: X,Y0,_,_=d['mr']; cx=X+w/2; top=Y0
    else: cx=x; top=y-5*K
    nw,nh=int(w*sx),max(6,int(h*sy)); s=cv2.resize(c,(nw,nh),interpolation=cv2.INTER_AREA); x0,y0=int(cx-nw/2),int(top); q=im[y0:y0+nh,x0:x0+nw]; a=s[...,3:]; q[:]=q*(1-a)+s[...,:3]*a
# how each drawing bends: middle, reach, what it swings round, how far, how fast, when
BEND={1:[((176,385),(98,105),(225,500),.05,2.1,0),((508,370),(98,110),(470,500),-.05,2.1,.5)],2:[((928,400),(190,90),(928,520),.006,2.2,0)],3:[((215,975),(120,110),(120,1010),.035,5.2,0),((490,1062),(75,80),(470,1000),.07,7,1)],4:[((1155,940),(105,110),(1020,1010),.07,3.1,0),((770,930),(95,135),(760,1060),.025,4.0,.6),((690,780),(38,62),(706,850),.05,19,0)]}
def pose(k,t,talk=None,heat=.3,mag=1.,brow=0.,out=None):
    """one picture of him. talk: None = mouth shut (1, 2) or wide open (3, 4); 0..1 = how open. mag: how big the ball is"""
    d=D[k]; o=d['q']['o']
    if k<3: im=(d['open'] if talk else d['im']).copy();  talk and mouth(d,im,talk)
    else: im=d['im'].copy(); mouth(d,im,1. if talk is None else talk)
    al=d['al'].copy(); eyes(d,im,t,heat)
    Y,X=np.mgrid[:S0,:S0].astype(np.float32); DX=np.zeros_like(X); DY=np.zeros_like(X); fx,fy=d['L'](d['q']['foot'])
    up=np.clip((fy-Y)/(560*K),0,1.1); br=np.sin(t*2.1); DY-=up**1.3*br*3.0*K; DX+=(X-fx)*np.exp(-((Y-(fy-190*K))/(120*K))**2)*br*.008; DX+=up**2*np.sin(t*1.05+.5)*2.2*K
    tx,ty=d['L'](d['q']['tip']); w=np.exp(-(((X-tx)/(62*K))**2+((Y-ty)/(60*K))**2)**1.3); DY+=w*np.sin(t*2.1-.9)*5*K; DX+=w*np.sin(t*1.7-.6)*4*K
    if brow:
        for p in d['q']['brow']: bx,by=d['L'](p); DY+=np.exp(-(((X-bx)/(52*K))**2+((Y-by)/(17*K))**2)**1.5)*brow*K
    for c,rr_,pv,am,sp,ph in BEND[k]:
        cx,cy=d['L'](c); px,py=d['L'](pv); w=np.exp(-(((X-cx)/(rr_[0]*K))**2+((Y-cy)/(rr_[1]*K))**2)**1.6); th=am*np.sin(t*sp+ph*3.14); DX+=-th*(Y-py)*w; DY+=th*(X-px)*w
    im=cv2.remap(im,X-DX,Y-DY,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255); al=cv2.remap(al,X-DX,Y-DY,cv2.INTER_LINEAR,borderValue=0)
    if k==1 and mag>0: cx,cy=d['L']((352,390)); cy+=int(-np.sin(t*2.1)*2*K+(max(1,mag)-1)*78*K); ball(im,al,cx,cy,84*K*max(1,mag),t); sparks(im,al,cx,cy,88*K*max(1,mag),t)
    return im,al
load()
if __name__=='__main__':
    R=[]
    for k,t,kw in ((1,.2,{}),(1,.9,dict(talk=.6,heat=.5)),(1,1.6,dict(talk=1,heat=1,mag=1.25)),(2,.4,{}),(2,1.3,dict(talk=.7)),(3,.5,dict(heat=1)),(3,1.1,dict(heat=1,talk=.3)),(4,.3,{}),(4,1.2,dict(talk=.2,heat=.6))):
        im,a=pose(k,t,**kw); R.append(cv2.resize(im*a[...,None]+np.float32([240,190,140])*(1-a[...,None]),(627,627),interpolation=cv2.INTER_AREA))
    cv2.imwrite('chk.jpg',cv2.cvtColor(np.vstack([np.hstack(R[:5]),np.hstack(R[5:]+[R[0]*0])]).clip(0,255).astype(np.uint8),cv2.COLOR_RGB2BGR))
