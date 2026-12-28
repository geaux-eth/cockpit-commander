# moves Franky's boot off the airfield's doorstep and onto its lily pad in the water off the east coast (GEAUX, Dec 27: "I don't want the airfield and boot in the same frame").
# writes art/map/mapClose_v7.png and art/map/wallMap_v7.png from v6 and the unlabelled map
import cv2,numpy as np,cairocffi as C,math,os
R='/home/claude/cockpit-commander/art/map/'
raw=cv2.resize(cv2.imread(R+'map6_raw.png'),(1200,800),interpolation=cv2.INTER_AREA); M=cv2.imread(R+'mapClose_v6.png'); old=M.copy()
S=8
def mask(poly,x0,y0,w,h,k,blur=0):   # poly in k-times coords from (x0,y0)
    m=np.zeros((h*S,w*S),np.uint8); cv2.fillPoly(m,[np.round(np.array(poly)/k*S).astype(int)],255,cv2.LINE_AA); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA); return cv2.GaussianBlur(m,(0,0),blur) if blur else m
P=[(640,330),(725,330),(745,360),(735,400),(728,440),(770,470),(780,510),(765,560),(757,640),(790,730),(800,870),(720,912),(620,915),(520,960),(420,1000),(350,1025),(200,992),(140,962),(135,910),(152,890),(150,850),(165,790),(220,745),(320,728),(330,700),(378,690),(385,650),(395,620),(375,590),(400,565),(440,560),(452,535),(435,500),(450,465),(500,445),(600,440),(632,440),(638,400),(620,370)]
bx,by,bw,bh=890,480,80,110; bm=mask(P,bx,by,bw,bh,12); tight=cv2.erode(cv2.resize(bm,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC),np.ones((14,14),np.uint8)); tight=cv2.resize(tight,(bw,bh),interpolation=cv2.INTER_AREA); boot=raw[by:by+bh,bx:bx+bw].copy()
# 1. heal the grass: the round tree from further up, then plain grass over the old path
def put(sx,sy,w,h,dx,dy,mk):
    c=(dx+w//2,dy+h//2); src=raw[sy:sy+h,sx:sx+w]; return cv2.seamlessClone(src,M,mk,c,cv2.NORMAL_CLONE)
def ell(w,h,k=.9): m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(w//2,h//2),(int(w/2*k),int(h/2*k)),0,0,360,255,-1); return m
hole=np.zeros(M.shape[:2],np.uint8); hole[by:by+bh,bx:bx+bw]=cv2.dilate(bm,np.ones((7,7),np.uint8)); cv2.ellipse(hole,(948,556),(14,6),0,0,360,255,-1)
cv2.fillPoly(hole,[np.array([(859,577),(866,574),(895,566),(908,566),(908,572),(890,578),(867,583)])],255); hole=(hole>20).astype(np.uint8)*255
M=cv2.inpaint(M,hole,5,cv2.INPAINT_TELEA)
g=raw[575:591,888:928]   # a stretch of plain grass
def lay(src,cx,cy,f=3):   # laid in with soft edges
    h,w=src.shape[:2]; m=np.zeros((h,w),np.float32); m[f:-f,f:-f]=1; m=cv2.GaussianBlur(m,(0,0),f*.5)[...,None]; x,y=cx-w//2,cy-h//2; M[y:y+h,x:x+w]=np.clip(M[y:y+h,x:x+w]*(1-m)+src*m,0,255)
for cx,cy,fl in((872,578,0),(886,573,1),(901,571,0),(903,561,1),(925,556,0),(950,557,1),(950,546,0),(930,500,1),(915,566,1)): lay(g[:,::-1] if fl else g,cx,cy)
t=raw[404:468,880:940]; tm=np.zeros((64,60),np.uint8); cv2.ellipse(tm,(30,28),(28,26),0,0,360,255,-1); cv2.ellipse(tm,(30,50),(24,11),0,0,360,255,-1); tm=cv2.GaussianBlur(tm,(0,0),1.5)[...,None]/255.
X,Y=898,494; M[Y:Y+64,X:X+60]=np.clip(M[Y:Y+64,X:X+60]*(1-tm)+t*tm,0,255)
# 2. the lily pad and the boot, out in the water
cx0,cy0=1118,458; k=6; w,h=130,80; sf=C.ImageSurface(C.FORMAT_ARGB32,w*k,h*k); c=C.Context(sf); c.scale(k,k); c.translate(w/2,h/2)
rgb=lambda s:[int(s[i:i+2],16)/255 for i in(1,3,5)]
def pad(rx,ry,oy=0): c.save(); c.translate(0,oy); c.scale(rx,ry); a0,a1=math.radians(38),math.radians(62); c.move_to(.12,.1); c.arc(0,0,1,a1,a0+2*math.pi); c.close_path(); c.restore()
c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND)
for i,(a,b) in enumerate([(200,250),(100,165),(5,30),(285,335)]):   # ripples like the ones round the rocks
    for o,al in((4.5,.75),(8.5,.45)): c.save(); c.scale(1,.42); c.new_sub_path(); c.arc(0,0,45+o,math.radians(a+4*(o>5)),math.radians(b-6*(o>5))); c.restore(); c.set_source_rgba(*rgb('#d9cfa4'),al); c.set_line_width(1); c.stroke()
pad(45,18.5,3); c.set_source_rgba(*rgb('#2c3a34'),.5); c.fill()
pad(44,18,1.6); c.set_source_rgb(*rgb('#56581f')); c.fill_preserve(); c.set_source_rgb(*rgb('#33240f')); c.set_line_width(1.7); c.stroke()
pad(44,18); c.set_source_rgb(*rgb('#868a3a')); c.fill_preserve(); c.set_source_rgb(*rgb('#33240f')); c.set_line_width(1.5); c.stroke()
pad(40,15.6); c.set_source_rgba(*rgb('#989748'),.8); c.fill()
c.set_line_width(.8); c.set_source_rgba(*rgb('#56581f'),.9)
for a in(100,130,160,190,225,270,315,345,12): r=math.radians(a); c.move_to(5*math.cos(r),2*math.sin(r)); c.line_to(37*math.cos(r),14.2*math.sin(r)); c.stroke()
c.save(); c.translate(3,1); c.scale(27,7); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgba(*rgb('#33240f'),.33); c.fill()
a=np.ndarray((h*k,w*k,4),np.uint8,bytes(sf.get_data())).copy(); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); a=cv2.GaussianBlur(a,(0,0),.45)
x0,y0=cx0-w//2,cy0-h//2; r=M[y0:y0+h,x0:x0+w].astype(np.float32)
tx=raw[640:640+h,440:440+w].astype(np.float32); tx=np.clip(tx-cv2.GaussianBlur(tx,(0,0),3),-14,14)*.7   # the map's own paper grain
al=a[...,3:]/255; r=r*(1-al)+a[...,:3]+tx*al; M[y0:y0+h,x0:x0+w]=np.clip(r,0,255)
X,Y=cx0-39+(-1),cy0-81; r=M[Y:Y+bh,X:X+bw].astype(np.float32); q=tight[...,None]/255.; M[Y:Y+bh,X:X+bw]=np.clip(r*(1-q)+boot*q,0,255)
cv2.imwrite(R+'mapClose_v7.png',M)
# 3. the same change on the map hanging on the Ops Room wall
W=cv2.imread(R+'wallMap_v6.png'); o=cv2.ORB_create(6000); g=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); s=cv2.resize(old,(590,393),interpolation=cv2.INTER_AREA); k1,d1=o.detectAndCompute(g(s),None); k2,d2=o.detectAndCompute(g(W),None)
mt=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d1,d2),key=lambda m:m.distance)[:900]; H,inl=cv2.findHomography(np.float32([k1[m.queryIdx].pt for m in mt])*1200/590,np.float32([k2[m.trainIdx].pt for m in mt]),cv2.RANSAC,1.5); print('wall match',int(inl.sum()),len(mt)); print(H.round(3))
wp=lambda i:cv2.warpPerspective(cv2.GaussianBlur(i,(0,0),.8),H,(900,1200),flags=cv2.INTER_AREA).astype(np.float32); A,B=wp(old),wp(M); d=np.abs(cv2.GaussianBlur(M,(0,0),1).astype(int)-cv2.GaussianBlur(old,(0,0),1)).max(2)>6; d=cv2.dilate(d.astype(np.uint8)*255,np.ones((14,14),np.uint8)); dm=cv2.GaussianBlur(cv2.warpPerspective(d,H,(900,1200)),(0,0),1)[...,None]/255.
lo=lambda i:cv2.GaussianBlur(i,(0,0),25); gain=lo(W.astype(np.float32)+1)/lo(A+1); N=B*gain; W2=np.clip(W*(1-dm)+N*dm,0,255).astype(np.uint8); cv2.imwrite(R+'wallMap_v7.png',W2)
v=np.hstack([cv2.resize(M[300:700,700:1200],(1250,1000),interpolation=cv2.INTER_CUBIC),cv2.resize(W2[460:700,480:760],(1166,1000),interpolation=cv2.INTER_CUBIC)]); cv2.imwrite('/tmp/s.jpg',v)
