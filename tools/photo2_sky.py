"""Intro photo 2: clear the old generic aircraft out of the sky and put in the six clan aircraft (whole cut-outs from
art/clans, turned to the photo's greys and grain). Officers, army and hills are not touched. Writes art/intro/photo2_final_v2.png"""
import numpy as np, cv2, os
R='/home/claude/cockpit-commander/art/'; rng=np.random.default_rng(4)
im=cv2.imread(R+'intro/photo2_final.png',0); H,W=im.shape; f=im.astype(np.float32)
# --- 1. find the old aircraft: anything darker than the sky/cloud/hill behind it, plus the big light-bodied ones by box
bl=cv2.GaussianBlur(f,(0,0),1.6)
bg=cv2.morphologyEx(bl,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41)))
m=((bg-bl)>7); m[250:]=False; m[196:,1490:]=False; m[225:,:460]=False     # open sky only; near clouds and hills just the planes themselves
for x0,y0,x1,y1 in [(48,22,440,144),(312,146,522,230),(506,88,802,186),(814,114,1026,204),(1296,110,1622,202),(490,22,620,82),(42,162,154,216),(152,204,308,272),(694,204,812,260),(1070,84,1210,142)]: m[y0:y1,x0:x1]=True
for px,py in [(577,273),(626,261),(669,253),(846,267),(884,256),(922,243),(703,311),(739,306),(760,300),(783,304),(820,298),(856,315),(873,308),(894,312),(966,304),(997,300),(1021,293),(1051,289),(1067,262),(1100,251),(1237,267),(1274,259),(1412,267),(1448,259),(1485,248),(1530,237),(1306,288),(1338,285),(495,246),(1470,337),(1495,337),(1530,326)]:
    r=26 if py<275 else 19; q=np.s_[py-9:py+10,px-r:px+r+1]; m[q]|=((bg-bl)>2.2)[q]
m[280:298,1100:1124]|=((bg-bl)>2.2)[280:298,1100:1124]
m=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))>0
# --- 2. fill: smooth sky fitted to the clean sky around it, soft fill near clouds and hills, then the same grain
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx/W*2-1,yy/330*2-1
B=np.stack([np.ones_like(X),X,Y,X*Y,X*X,Y*Y,X*X*Y,X*Y*Y,Y**3,X**3,X**4,Y**4],-1)
sky=(~m)&(yy<236)&((xx>140)|(yy<215)); c,*_=np.linalg.lstsq(B[sky][::7],f[sky][::7],rcond=None); fit=B@c
soft=cv2.inpaint(np.clip(cv2.GaussianBlur(np.where(m,0,f)/1.,(0,0),2)/np.maximum(1e-3,cv2.GaussianBlur((~m).astype(np.float32),(0,0),2)),0,255).astype(np.uint8),m.astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)
w=np.clip((244-yy)/24,0,1); fill=fit*w+soft*(1-w)
g0=(f-cv2.GaussianBlur(f,(0,0),2.2))[20:200,1000:1060]; sd=(f-cv2.GaussianBlur(f,(0,0),2.2))[sky].std()
def grain(sd): g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.7); return g/g.std()*sd
a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.5); out=f*(1-a)+(fill+grain(sd))*a
cv2.imwrite('/home/claude/work/sky_clean.png',np.clip(out,0,255).astype(np.uint8))
# --- 3. the clan aircraft
C={}
def craft(name,v,w,line):
    k=(name,v,w)
    if k in C: return C[k]
    s=cv2.imread(R+f'clans/{name}_{v}.png',cv2.IMREAD_UNCHANGED).astype(np.float32); al=s[...,3]/255; L=.114*s[...,0]+.587*s[...,1]+.299*s[...,2]
    r=s.shape[1]/w; e=int(round(max(0,(line-line*0)*r-9)))       # source outlines are ~9 px: thicken so they stay solid when small
    L=np.where(al>.05,L,255.); p=e+2; L=cv2.copyMakeBorder(L,p,p,p,p,cv2.BORDER_CONSTANT,value=255); al=cv2.copyMakeBorder(al,p,p,p,p,cv2.BORDER_CONSTANT,value=0)
    if e>=2:
        ker=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(e//2*2+1,)*2); dark=(L<62).astype(np.float32)*(al>.5); dark=cv2.dilate(cv2.morphologyEx(dark,cv2.MORPH_OPEN,np.ones((3,3))),ker); al=np.maximum(al,dark); L=np.where(dark>0,np.minimum(L,20),L)
    h=int(round(L.shape[0]/r)); W2=int(round(L.shape[1]/r)); PL=cv2.resize(L*al,(W2,h),interpolation=cv2.INTER_AREA); A=cv2.resize(al,(W2,h),interpolation=cv2.INTER_AREA)
    L=PL/np.maximum(A,1e-3); C[k]=(np.clip(38+L*.72,36,222),A); return C[k]
def put(name,v,cx,cy,w,fade=0.,line=2.8,flat=False):
    global out
    L,A=craft(name,v,w,line); h,W2=L.shape; x,y=int(cx-W2/2),int(cy-h/2); X0,Y0=max(0,x),max(0,y); X1,Y1=min(W,x+W2),min(H,y+h)
    L,A=L[Y0-y:Y1-y,X0-x:X1-x],A[Y0-y:Y1-y,X0-x:X1-x]; bgp=out[Y0:Y1,X0:X1]; s=float(np.median(bgp))
    if flat: L=np.full_like(L,84)
    L=L*(1-fade)+s*fade; out[Y0:Y1,X0:X1]=bgp*(1-A)+L*A
before=out.copy()
# far: loose V formations of all six kinds, paler and smaller toward the horizon, still readable
def vee(cx,cy,w,kinds,fade):
    for i,t in enumerate(kinds):
        k=(i+1)//2; sgn=1 if i%2 else -1; put(t,'side',cx-k*w*1.3,cy+sgn*k*w*.5,w*(1.45 if t=='viking' else 1.5 if t=='steam' else 1.12 if t=='dark' else 1),fade,line=1.5)
vee(850,274,40,['steam','mushroom','light'],.44); vee(1012,280,34,['dark','forest','mushroom'],.5); vee(1300,276,38,['forest','light','mushroom'],.46); vee(1440,268,38,['steam','forest','dark'],.46); vee(690,300,27,['mushroom','light','forest'],.56)
# middle distance: a shade paler
for a_ in [('forest','side',470,206,84),('light','side',572,226,82),('viking','side',700,226,120),('mushroom','side',812,206,80),('dark','side',938,222,94),('steam','side',1078,216,132),('light','side',1200,222,80),('forest','side',1318,206,82),('viking','side',1448,200,118),('mushroom','side',1598,206,84)]: put(*a_,fade=.28,line=1.9)
# near: big and in full detail, every one level, nose to the right
for a_ in [('viking','side',228,122,352),('mushroom','side',496,58,138),('forest','side',622,122,142),('steam','side',876,84,322),('light','side',1124,74,146),('dark','side',1292,92,196),('mushroom','side',1464,66,136),('forest','side',1594,104,142)]: put(*a_)
g=np.abs(out-before)>.5; out+=grain(sd*.9)*cv2.GaussianBlur(g.astype(np.float32),(0,0),.8)
cv2.imwrite(R+'intro/photo2_final_v2.png',np.clip(out,0,255).astype(np.uint8)); print('grain',round(float(sd),1))
d=np.abs(np.clip(out,0,255)-f); print('changed below y=346:',int((d[346:]>1).sum()))
