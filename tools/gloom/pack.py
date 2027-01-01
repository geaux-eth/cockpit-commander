# /tmp/gl (swampshoot.py, bossshoot.py) -> art/gloom/*.webp at the size they're shown (the one scale). R3 = 3 px a game pixel. Prints the cell sizes for game.js
import json,os,sys,math,numpy as np,cv2
R='/home/claude/cockpit-commander/'; D=R+'art/gloom/'; ZS,ZH,ZB,ZG=.46,.47,.43,.72; C={}
rd=lambda n,i=0:cv2.imread(f'/tmp/gl/{n}_{i}.png',-1)
def rs(i,z): i=i.astype(np.float32); i[...,:3]*=i[...,3:]/255; return cv2.resize(i,None,fx=z,fy=z,interpolation=cv2.INTER_AREA)   # premultiplied
def un(i): o=i.copy(); o[...,:3]/=np.maximum(o[...,3:]/255,.01); return np.clip(o,0,255).astype(np.uint8)
def save(o,n,q=80): cv2.imwrite(D+n+'.webp',o,[cv2.IMWRITE_WEBP_QUALITY,q]); print(n,o.shape[1],o.shape[0],os.path.getsize(D+n+'.webp')//1000,'kB')
def sheet(A,cols,n,res=3,q=80):
    h,w=A[0].shape[:2]; o=np.zeros((h*-(-len(A)//cols),w*cols,4),np.uint8)
    for i,a in enumerate(A): o[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=un(a)
    C[n]=[w/res,h/res]; save(o,n,q)
def crop(a,w,h): y,x=(a.shape[0]-h)//2,(a.shape[1]-w)//2; assert y>=0 and x>=0,(a.shape,w,h); return a[y:y+h,x:x+w]
def padto(a,w,h): y,x=(h-a.shape[0])//2,(w-a.shape[1])//2; return np.pad(a,((y,h-a.shape[0]-y),(x,w-a.shape[1]-x),(0,0)))
def nz(sh,c,s): return cv2.resize(np.random.RandomState(s).rand(sh[0]//c+3,sh[1]//c+3).astype(np.float32),(sh[1]+c,sh[0]+c),interpolation=cv2.INTER_CUBIC)[:sh[0],:sh[1]]
def over(a,b): return b+a*(1-b[...,3:]/255)
def foam(al,K,seed,r1=6,r2=2.4,k=9,n=None,g=None):   # the water it pushes aside: torn flat patches, never an even line
    d=cv2.distanceTransform((al<128).astype(np.uint8),cv2.DIST_L2,5)/K; n=nz(al.shape,round(k*K),seed)-.5 if n is None else n; g=nz(al.shape,round(k*3*K),seed+1)-.5 if g is None else g; f=np.zeros(al.shape+(4,),np.float32)
    for r,col,a,c in((r1,(156,108,94),.8,-.22),(r2,(208,176,168),.85,.02)): m=cv2.GaussianBlur(((d<r*(.75+n*1.7))&(g+n*.35>c)).astype(np.float32),(0,0),.7)[...,None]*a; f=f*(1-m); f[...,:3]+=np.array(col,np.float32)*m; f[...,3:]+=255*m
    return f
step=lambda f,a,s=.10:np.clip((f-a)/s+.5,0,1)
# pocket submarines: 7 headings x 5 stages of coming up (the last is up)
A=[]; S=[]
for i in range(7):
    a=padto(crop(rs(rd('gsub',i),ZS),330,360),330,360); al=a[...,3]; d=cv2.distanceTransform((al>128).astype(np.uint8),cv2.DIST_L2,5); d/=d.max(); n=nz(al.shape,24,3)-.5; F=foam(al,3,5+i); A.append((a,d,n,F)); s=cv2.GaussianBlur(al,(0,0),4); o=np.zeros_like(a); m=np.clip((s/255-.42)/.16,0,1); o[...,3]=m*255; o[...,:3]=np.array((50,27,24))*m[...,None]; S.append(o)
R5=[]
for e in(.26,.48,.68,.86,1):
    for a,d,n,F in A: m=step(d*.8+.2+n*.2,1.04-.98*e,.05)[...,None] if e<1 else 1; al=a[...,3]*(m[...,0] if e<1 else 1); f=F*min(1,e*1.1) if e>.6 else foam(al,3,9)*.9; R5.append(over(f,a*m))
sheet(R5,7,'sub',q=76); sheet(S,7,'subS',q=70)
sheet([crop(rs(rd('ggun',i),ZS),126,126) for i in range(24)],6,'gun'); sheet([crop(rs(rd('glamp',i),ZH),96,96) for i in range(24)],6,'lamp')
B=[]
for i in range(5): a=padto(rs(rd('gbarge',i),ZB),330,360); B.append(over(foam(a[...,3],3,3+i),a))
sheet(B,5,'barge')
H=[]
for i in range(2):
    a=padto(rs(rd('ghouse',i),ZH),288,312); sh=np.roll(np.roll(a[...,3],24,0),15,1); o=np.zeros_like(a); o[...,3]=sh*.5; o[...,:3]=np.array((62,34,29))*(sh*.5/255)[...,None]; H.append(over(o,a))
sheet(H,2,'house')
# DOOMTOOTH, 111 m on the surface (GEAUX, Dec 31: "I like the bigger version"): body, eyelids, open mouth, deck gun
T=[rs(rd('dtb',i),ZG) for i in range(7)]; BW,BH=T[0].shape[1],T[0].shape[0]; P3=lambda a,b,t=26:(lambda m:(m[0].min(),m[0].max()+1,m[1].min(),m[1].max()+1))(np.where(np.abs(a-b).max(-1)>t)); sheet([T[0]],1,'dt',q=84)
al3=lambda y0,y1,x0,x1:(y0//3*3-3,-(-y1//3)*3+3,x0//3*3-3,-(-x1//3)*3+3)
y0,y1,x0,x1=al3(*P3(T[0],T[5])); C['eyeAt']=[(x0+(x1-x0)/2-BW/2)/3,(y0+(y1-y0)/2-BH/2)/3]; sheet([T[i][y0:y1,x0:x1] for i in range(6)],3,'dtE',q=86)
m0=np.abs(T[0]-T[6]).max(-1)>30; m0[:int(BH*.5)]=0; b=np.where(m0); y0,y1,x0,x1=al3(b[0].min(),b[0].max()+1,b[1].min(),b[1].max()+1); y0=max(0,y0); C['mouAt']=[(x0+(x1-x0)/2-BW/2)/3,(y0+(y1-y0)/2-BH/2)/3]; y1=min(BH,y1); sheet([T[6][y0:y1,x0:x1]],1,'dtM',q=86); print('mouth',y0,y1,x0,x1,BW,BH)
sheet([crop(rs(rd('dtgun',i),ZG),240,240) for i in range(24)],6,'dtg')
# coming up through the water: eyes shut, brows first, then his back; 8 stages, 2 px a game pixel
K=2; Q=[cv2.resize(T[i],None,fx=2/3,fy=2/3,interpolation=cv2.INTER_AREA) for i in(5,)][0]; w,h=(Q.shape[1]//2*2+60),(Q.shape[0]//2*2+40); Q=padto(Q,w,h); AL=Q[...,3]/255
hot=((Q[...,2]>150)&(Q[...,1]>60)&(Q[...,0]<110)&(Q[...,2]>Q[...,0]+90)); hot[:int(h*.58)]=0; hot[int(h*.71):]=0; HOT=hot.astype(np.float32); ys,xs=np.where(hot); C['hot']=[(xs.mean()-w/2)/K,(ys.mean()-h/2)/K]
D_=cv2.distanceTransform((AL>.5).astype(np.uint8),cv2.DIST_L2,5); D_/=D_.max(); hb=cv2.GaussianBlur(HOT,(0,0),26); HI=np.clip(D_*.9+hb/hb.max()*.55,0,1); N1=nz((h,w),24,1)
V=[]
for i in range(12):
    e=(i+1)/12.3; th=1.05-1.12*e; m=step(HI+(N1-.5)*.22,th,.03); rim=step(HI+(N1-.5)*.34,th-.12*(1-e)-.02,.04)*AL*(1-m); o=np.zeros_like(Q); a=rim*.85; o[...,:3]=np.array((208,176,168))*a[...,None]; o[...,3]=a*255; V.append(over(o,Q*m[...,None]))
sheet(V,4,'dtR',2,78)
# the torn water round him, six drawings that go round
K2=1.5; q=cv2.resize(T[0][...,3],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); w2,h2=q.shape[1]//2*2+60,q.shape[0]//2*2+48; q=padto(np.dstack([q]*4),w2,h2)[...,0]; a1,a2,b1,b2=[nz((h2,w2),c,s)-.5 for c,s in((14,1),(14,7),(42,2),(42,8))]
V=[]
for i in range(6): t=i/6*2*math.pi; V.append(foam(q,K2,0,8,3.4,n=(a1*math.cos(t)+a2*math.sin(t))*1.05,g=b1*.9+(a1*math.sin(t)-a2*math.cos(t))*.25+b2*math.cos(t)*.35))
sheet(V,3,'dtF',1.5,76)
# far down: a wavering shape with no detail, and the murky glow of two shut eyes. 30 drawings that loop in 3 s, 1 px a game pixel
q=cv2.resize(Q,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); ho=cv2.resize(HOT,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); pd=16; q=np.pad(q,((pd,pd),(pd,pd),(0,0))); ho=np.pad(ho,pd); h1,w1=ho.shape; al=q[...,3]/255; YY,XX=np.mgrid[0:h1,0:w1].astype(np.float32); W1=2*math.pi/3; b1,b2=nz((h1,w1),30,2)-.5,nz((h1,w1),30,9)-.5
U=[];Gl=[]; sf=cv2.GaussianBlur(al,(0,0),5.2)
def warp(m,t,a): return cv2.remap(m,XX+a*np.sin(YY/17+t*W1)+a*.6*np.sin(YY/7.3-t*2*W1),YY+a*.5*np.sin(XX/21+t*W1),cv2.INTER_LINEAR)
for i in range(30):
    t=i/10; m=step(warp(sf,t,2.9),.46,.13); o=np.zeros((h1,w1,4),np.float32); o[...,:3]=np.array((44,24,19))*m[...,None]; o[...,3]=m*255; U.append(o)
    mk=.92+.7*(b1*math.cos(t*W1)+b2*math.sin(t*W1)); g=cv2.GaussianBlur(ho,(0,0),3.4); g/=g.max(); wd=cv2.GaussianBlur(ho,(0,0),8.5); wd/=wd.max(); o=np.zeros((h1,w1,4),np.float32)
    for fld,lv,col,a in((wd,.30,(60,98,112),.42),(wd,.58,(50,110,164),.52),(g,.46,(46,116,206),.7),(g,.76,(82,170,244),.62)): m=(step(warp(fld,t,2.6)*mk,lv,.16)*a)[...,None]; o=o*(1-m); o[...,:3]+=np.array(col,np.float32)*m; o[...,3:]+=255*m
    Gl.append(o)
sheet(U,6,'dtU',1,72); sheet(Gl,6,'dtG',1,76)
json.dump(C,open(R+'tools/gloom/cells.json','w')); print(json.dumps(C))
