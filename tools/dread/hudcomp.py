import cv2,numpy as np
D='/home/claude/r3/hud/'; Z=3; R=lambda n:cv2.imread(D+n+'.png',-1).astype(np.float32)
def premul(a): a=a.copy(); a[...,:3]*=a[...,3:]/255; return a
A={k:premul(R(k)) if k.startswith('pfp') else R(k) for k in ['pfp_cock','pfp_bear','pfp_rac','dialB','needle']+[f'{x}_{t}' for x in('arch','cowl','skin') for t in('cock','bear','rac')]}   # kit renders are already premultiplied
def put(bg,a,cx,cy,w,rot=0,clip=None):   # a square picture, w game units wide, centred at cx,cy
    s=w*Z/a.shape[1]; k=max(1,int(1/s)); q=cv2.blur(a,(k,k)) if k>1 else a; M=cv2.getRotationMatrix2D((a.shape[1]/2,a.shape[0]/2),rot,s); M[0,2]+=cx*Z-a.shape[1]/2; M[1,2]+=cy*Z-a.shape[0]/2; o=cv2.warpAffine(q,M,(bg.shape[1],bg.shape[0]),flags=cv2.INTER_LINEAR)
    if clip is not None: o=o*clip[...,None]
    bg[:]=o[...,:3]+bg*(1-o[...,3:]/255)
def polyf(bg,p,c,al=1):
    m=np.zeros(bg.shape[:2],np.uint8); cv2.fillPoly(m,[(np.array(p)*Z*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m[...,None]/255.*al; bg[:]=bg*(1-m)+np.array(c)*m
def line(bg,p,c,w): cv2.polylines(bg,[(np.array(p)*Z*16).astype(np.int32)],False,c,max(1,int(round(w*Z))),cv2.LINE_AA,4)
COL=lambda f,last:(47,64,224) if last else (42,180,240) if f<=.5 else (63,191,124)
def tube(bg,x0,x1,y,h,f,last):
    if f<=0: return
    X=x0+(x1-x0)*f; r=h/2; t=np.linspace(np.pi/2,3*np.pi/2,14); P=[(x0+r+r*np.cos(a),y+r*np.sin(a)) for a in t]+[(X,y-r),(X,y+r)]; polyf(bg,P,COL(f,last)); polyf(bg,[(x0+r,y-r*.62),(X-1,y-r*.62),(X-1,y-r*.2),(x0+r,y-r*.2)],(255,255,255),.38)
CR=[[(0,0),(7,-9),(9,-20),(17,-29)],[(7,-9),(17,-11),(26,-20)],[(0,0),(-9,-6),(-13,-17),(-24,-23)],[(-9,-6),(-21,-3),(-30,4)],[(0,0),(4,10),(-3,20)],[(4,10),(17,14),(27,11)]]
def optA(bg,t,f,last):   # behind his own windscreen
    cx,cy,w=50,592,108; u=w/6   # 900 px = 6 units
    pane=[(cx-1.98*u,cy+1.3*u),(cx+1.98*u,cy+1.3*u),(cx+1.72*u,cy-.7*u)]+[(cx+1.72*u*np.cos(a),cy-.7*u-1.12*u*np.sin(a)**.9) for a in np.linspace(0,np.pi,24)[1:-1]]+[(cx-1.72*u,cy-.7*u)]
    polyf(bg,pane,(214,196,150)); m=np.zeros(bg.shape[:2],np.uint8); cv2.fillPoly(m,[(np.array(pane)*Z*16).astype(np.int32)],255,cv2.LINE_AA,4)
    put(bg,A['pfp_'+t],cx-(0 if t!='rac' else 3),cy-1.5,72,clip=m/255.); polyf(bg,[(cx-1.3*u,cy-1.2*u),(cx-.75*u,cy-1.55*u),(cx-1.55*u,cy+.9*u),(cx-1.85*u,cy+.9*u)],(255,255,255),.26)
    n=0 if f>.65 else 3 if not last else 6
    for p in CR[:n]:
        q=[(cx+17+x*.85,cy-15+y*.85) for x,y in p]; k0=bg.copy(); line(k0,q,(60,50,40),1.7); line(k0,q,(255,252,245),.8); mm=(m/255.)[...,None]; bg[:]=k0*mm+bg*(1-mm)
    put(bg,A['arch_'+t],cx,cy,w); put(bg,A['cowl_'+t],cx,cy,w); y=cy+1.72*u+.9; tube(bg,cx-1.74*u,cx+1.74*u,y+.2,.25*u,f,last)
def optB(bg,t,f,last):   # pilot stands in the corner, gauge at his shoulder
    gx,gy,gw=96,608,62; put(bg,A['dialB'],gx,gy,gw); r=gw*.5*.60
    for a0,a1,c in ((225,157,(47,64,224)),(155,92,(42,180,240)),(90,-45,(63,191,124))):
        cv2.ellipse(bg,(int(gx*Z*16),int(gy*Z*16)),(int(r*Z*16*.79),int(r*Z*16*.79)),0,-a0,-a1,c,int(2.6*Z),cv2.LINE_AA,4)
    a=225-270*f; put(bg,A['needle'],gx,gy,gw,rot=a-90); put(bg,A['pfp_'+t],40,592,100)
def optC(bg,t,f,last):   # painted panel off his own aircraft, pilot leaning out over the top
    cx,cy,w=54,594,118; u=w/6; put(bg,A['skin_'+t],cx,cy,w); yb=cy+.92*u; m=np.zeros(bg.shape[:2],np.float32); m[:int(yb*Z)]=1; put(bg,A['pfp_'+t],cx,cy-11,94,clip=m); 
    line(bg,[(cx-2.28*u,yb),(cx+2.28*u,yb)],(26,29,36),1.6); tube(bg,cx-1.74*u,cx+1.74*u,cy+1.42*u+.7,.28*u,f,last)
bg0=cv2.resize(cv2.imread(D+'bg.jpg'),(1080,1920),interpolation=cv2.INTER_CUBIC).astype(np.float32); print(bg0.shape)
def tile(fn,t,f,last,box): b=bg0.copy(); fn(b,t,f,last); return np.clip(b,0,255).astype(np.uint8)[box[1]*Z:box[3]*Z,box[0]*Z:box[2]*Z]
rows=[]
for n,fn in (('A',optA),('B',optB),('C',optC)):
    r=[tile(fn,*a,(0,505,150,640)) for a in (('cock',1,False),('cock',.5,False),('cock',.2,True),('bear',1,False),('rac',1,False))]
    row=np.hstack([np.hstack([q,np.full((q.shape[0],8,3),(40,28,20),np.uint8)]) for q in r]); lab=np.full((row.shape[0],90,3),(40,28,20),np.uint8); lab=np.ascontiguousarray(lab); cv2.putText(lab,n,(18,row.shape[0]//2+20),cv2.FONT_HERSHEY_DUPLEX,2.2,(214,243,255),4,cv2.LINE_AA); rows.append(np.hstack([lab,row])); rows.append(np.full((10,rows[-1].shape[1],3),(40,28,20),np.uint8))
cv2.imwrite('/home/claude/r3/out/pilot-corner-options.png',np.vstack(rows[:-1]))
