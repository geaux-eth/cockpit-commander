# Prodesta and Gloomwater on the campaign map, rebuilt (GEAUX, Dec 29: "compare timberwatch to prodesta- not the same level of detail").
# prod.png / gloom.png = tools/worlds/mapscene.js cut out by mapshoot.py. places.py <map in> <map out>
import cv2,numpy as np,sys
M0=cv2.imread(sys.argv[1]).astype(np.float32); R=M0.copy(); H,W=M0.shape[:2]; rng=np.random.default_rng(4)
poly=lambda P:cv2.fillPoly(np.zeros((H,W),np.uint8),[np.array(P,np.int32)],255)
def ground(P,keep,seed,strokes,tint=None):   # wipe what was drawn there: the land's own color carried in from around it, its paper grain, and a few small pen strokes like the rest of the land
    global R
    m=poly(P); x0,y0=np.min(P,0)-90; x1,y1=np.max(P,0)+90; x0,y0=max(0,x0),max(0,y0); s=np.s_[y0:y1,x0:x1]; c=R[s]; q=m[s]; ok=((q==0)&(c.max(2)>118)&(keep(c))).astype(np.float32); num,den=0,0
    for k,g in ((1,26),(.02,70),(.0005,160)): num=num+cv2.GaussianBlur(c*ok[...,None],(0,0),g)*k; den=den+cv2.GaussianBlur(ok,(0,0),g)[...,None]*k
    f=num/np.maximum(den,1e-6); h,w=q.shape; f=f+(cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),1.3)*9+cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),12)*70)[...,None]
    if tint is not None: c0,am=tint; d=cv2.GaussianBlur(q,(0,0),34)[...,None]/255.; f=f*(1-d*am)+np.array(c0,np.float32)*d*am+0*d
    ov=np.zeros((h,w),np.float32); r=np.random.default_rng(seed)
    for _ in range(strokes):
        x,y=r.integers(20,w-20),r.integers(20,h-20); l=r.uniform(10,30); b=r.uniform(3,9); a=r.uniform(-.25,.25); t=np.linspace(0,1,14); X=x+(t-.5)*l; Y=y-np.sin(t*np.pi)*b+(t-.5)*l*a; cv2.polylines(ov,[np.round(np.c_[X,Y]*8).astype(np.int32)],False,float(r.uniform(.45,.8)),2,cv2.LINE_AA,3)
        if r.random()<.5: cv2.polylines(ov,[np.round(np.c_[X+l*.5,Y+5]*8).astype(np.int32)],False,.5,1,cv2.LINE_AA,3)
    f=f*(1-ov[...,None])+np.array([28,46,74])*ov[...,None]; a=cv2.GaussianBlur(q,(0,0),5)[...,None]/255.; R[s]=c*(1-a)+f*a
def place(file,w,cx,bottom,warm=.26,sat=.84,lift=1.13):
    global R
    f=cv2.imread(file,-1).astype(np.float32); ys,xs=np.where(f[...,3]>20); f=f[ys.min():ys.max()+1,xs.min():xs.max()+1]; h=round(f.shape[0]*w/f.shape[1]); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); fa=f[...,3:]/255; rgb=f[...,:3]/np.maximum(fa,1e-3)
    y=(rgb@np.array([.114,.587,.299],np.float32))[...,None]; rgb=y+(rgb-y)*sat; ramp=np.array([[22,32,46],[48,72,104],[88,130,168],[142,184,218],[184,218,240]],np.float32); t=np.clip(y[...,0]/255*lift,0,1)*4; i=np.minimum(t.astype(int),3); fr=(t-i)[...,None]; tone=ramp[i]*(1-fr)+ramp[i+1]*fr
    rgb=np.clip(rgb*lift*np.array([.78,.95,1.04]),0,255)*(1-warm)+tone*warm; bl=cv2.GaussianBlur(rgb,(0,0),1.1); rgb=np.clip(rgb+(rgb-bl)*.7,0,255); x,t0=cx-w//2,bottom-h; s=np.s_[t0:t0+h,x:x+w]
    g=np.zeros((H,W),np.float32); g[s]=fa[...,0]; sh=cv2.GaussianBlur(np.roll(g,(9,7),(0,1)),(0,0),11)[...,None]; R=R*(1-sh*.34); R[s]=R[s]*(1-fa)+rgb*fa; print(file,w,h,(x,t0))
def label(P,pin):   # the name board and its pin go back on top exactly as they were
    global R
    m=poly(P); cv2.circle(m,pin,19,255,-1); a=cv2.GaussianBlur(m,(0,0),.8)[...,None]/255.; R=R*(1-a)+M0*a
warmland=lambda c:(c[...,2]>c[...,0]+38)
ground([(170,800),(230,760),(290,690),(320,640),(330,580),(560,575),(672,580),(675,660),(660,740),(700,800),(745,880),(735,925),(610,945),(320,945),(180,915)],warmland,3,26)
place('/tmp/prod.png',620,470,926); label([(322,925),(467,922),(614,930),(620,1022),(326,1030),(318,1000)],(467,918))
q=lambda P:[(round((x-20)/1.0986+90),round((y-705)/1.0986+1130)) for x,y in P]; gk=lambda c:warmland(c)&(c[...,1]>c[...,0]+22)   # only what was drawn there comes off, so the land keeps its own pen lines
ground(q([(192,838),(200,812),(300,828),(322,792),(360,770),(372,752),(422,752),(426,800),(505,815),(506,850),(480,905),(405,890),(395,1000),(330,1000),(330,900),(225,890)]),gk,7,5)
ground(q([(40,925),(125,885),(170,855),(235,868),(300,890),(425,915),(440,965),(60,955)]),gk,8,6)
ground(q([(175,952),(330,928),(490,912),(530,925),(585,895),(620,905),(690,950),(850,1045),(852,1078),(822,1100),(826,1130),(760,1182),(785,1268),(700,1300),(705,1345),(415,1345),(395,1300),(300,1190),(165,1120),(120,1080),(130,985)]),gk,9,34,((104,122,150),.22))
for a,b,c,d in ((286,1212,330,1246),(340,1206,368,1234),(456,1192,496,1222)): ground([(a,b),(c,b),(c,d),(a,d)],gk,a,0)
place('/tmp/gloom.png',664,482,1700,warm=.16,sat=.95); label([(266,1712),(456,1712),(650,1728),(646,1822),(268,1822),(262,1800)],(456,1706))
cv2.imwrite(sys.argv[2],np.clip(R,0,255).astype(np.uint8))
