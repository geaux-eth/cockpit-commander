# GEAUX, Dec 27 (8:41 pm): the barn is gone, Franky's boot stands where it was with a pond beside it, on land. Writes map v8 from v6 and the unlabelled map.
import cv2,numpy as np,cairocffi as C,math,sys
R='/home/claude/cockpit-commander/art/map/'
raw=cv2.resize(cv2.imread(R+'map6_raw.png'),(1200,800),interpolation=cv2.INTER_AREA); M=cv2.imread(R+'mapClose_v6.png'); old=M.copy(); S=8; rng=np.random.default_rng(4)
def mask(poly,w,h,k):
    m=np.zeros((h*S,w*S),np.uint8); cv2.fillPoly(m,[np.round(np.array(poly)/k*S).astype(int)],255,cv2.LINE_AA); return m
P=[(640,330),(725,330),(745,360),(735,400),(728,440),(770,470),(780,510),(765,560),(757,640),(790,730),(800,870),(720,912),(620,915),(520,960),(420,1000),(350,1025),(200,992),(140,962),(135,910),(152,890),(150,850),(165,790),(220,745),(320,728),(330,700),(378,690),(385,650),(395,620),(375,590),(400,565),(440,560),(452,535),(435,500),(450,465),(500,445),(600,440),(632,440),(638,400),(620,370)]
bx,by,bw,bh=890,480,80,110; bm=mask(P,bw,bh,12); boot=raw[by:by+bh,bx:bx+bw].copy(); tight=cv2.erode(bm,np.ones((14,14),np.uint8))
soft=lambda m,s:cv2.GaussianBlur(m.astype(np.float32),(0,0),s)[...,None]
G=[raw[575:591,888:928],raw[461:470,880:932],raw[396:408,935:1000]]   # stretches of plain grass
def lay(src,cx,cy,f=3):
    h,w=src.shape[:2]; m=np.zeros((h,w),np.float32); m[f:-f,f:-f]=1; m=soft(m,f*.5); x,y=int(cx-w//2),int(cy-h//2); M[y:y+h,x:x+w]=np.clip(M[y:y+h,x:x+w]*(1-m)+src*m,0,255)
# 1. the old boot spot
hole=np.zeros(M.shape[:2],np.uint8); hole[by:by+bh,bx:bx+bw]=cv2.dilate(cv2.resize(bm,(bw,bh),interpolation=cv2.INTER_AREA),np.ones((7,7),np.uint8)); cv2.ellipse(hole,(948,556),(14,6),0,0,360,255,-1); cv2.fillPoly(hole,[np.array([(859,577),(866,574),(895,566),(908,566),(908,572),(890,578),(867,583)])],255)
M=cv2.inpaint(M,(hole>20).astype(np.uint8)*255,5,cv2.INPAINT_TELEA); g=G[0]
for cx,cy,fl in((872,578,0),(886,573,1),(901,571,0),(903,561,1),(925,556,0),(950,557,1),(950,546,0),(930,500,1),(915,566,1)): lay(g[:,::-1] if fl else g,cx,cy)
def tree(sx,sy,w,h,X,Y):
    t=raw[sy:sy+h,sx:sx+w]; m=np.zeros((h,w),np.uint8); cv2.ellipse(m,(w//2,int(h*.44)),(w//2-2,int(h*.41)),0,0,360,1,-1); cv2.ellipse(m,(w//2,int(h*.78)),(int(w*.4),int(h*.17)),0,0,360,1,-1); m=soft(m,1.5); M[Y:Y+h,X:X+w]=np.clip(M[Y:Y+h,X:X+w]*(1-m)+t*m,0,255)
tree(880,404,60,64,898,494)
# 2. the barn, its fence and its bales come out
bp=np.array([(925,358),(966,352),(970,340),(990,330),(1004,326),(1012,328),(1036,344),(1046,354),(1070,362),(1072,378),(1060,384),(1040,398),(1005,400),(985,396),(955,400),(945,386),(925,384)]); hole=np.zeros(M.shape[:2],np.uint8); cv2.fillPoly(hole,[bp],255); hole=cv2.dilate(hole,np.ones((5,5),np.uint8)); keep=M.copy(); M=cv2.inpaint(M,hole,4,cv2.INPAINT_TELEA)
for y in range(328,406,7):
    for x in range(930,1078,17):
        s=G[0] if rng.random()<.75 else G[1]; s=s[:,::-1] if rng.random()<.5 else s; lay(s,x+rng.integers(-5,6),y+rng.integers(-2,3))
m=soft((cv2.dilate(hole,np.ones((5,5),np.uint8))>0),2); M=np.clip(keep*(1-m)+M*m,0,255).astype(np.uint8)
# 2b. the Frozen Daggers' sign hung right over the boot and read as its name (GEAUX): it moves up onto the mountains, beside the ships
v6=old; d=np.abs(raw.astype(int)-v6).max(2)>28; d[:,:930]=0; d[:,1080:]=0; d[:250]=0; d[330:]=0; lx0,lx1,ly0,ly1=936,1074,254,330; lm=np.pad(d[ly0:ly1,lx0:lx1].astype(np.uint8)*255,12); lm=cv2.morphologyEx(lm,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); n,lb,st,_=cv2.connectedComponentsWithStats(lm); lm=(lb==1+st[1:,4].argmax()).astype(np.uint8)*255; f=lm.copy(); cv2.floodFill(f,None,(0,0),128); lm[f==0]=255; lm=lm[12:-12,12:-12]
sg=v6[ly0:ly1,lx0:lx1].copy(); w_=soft(cv2.dilate(lm,np.ones((9,9),np.uint8))/255.,1.2); M[ly0:ly1,lx0:lx1]=np.clip(M[ly0:ly1,lx0:lx1]*(1-w_)+raw[ly0:ly1,lx0:lx1]*w_,0,255); q=soft(cv2.erode(lm,np.ones((3,3),np.uint8))/255.,.6); SX,SY=1052-69,178-38; M[SY:SY+76,SX:SX+138]=np.clip(M[SY:SY+76,SX:SX+138]*(1-q)+sg*q,0,255)
cv2.imwrite('/home/claude/up/noboot.png',M[270:430,905:1105])   # the same grass with nobody home, for the takeoff: the boot is never in the airfield's frame
# 3. the pond: the map's own water, a sandy bank, an inked edge
k=8; w,h=170,110; X0,Y0=940,318; rgb=lambda s:[int(s[i:i+2],16)/255 for i in(1,3,5)]
pts=[(52,74),(57,64),(70,60),(78,53),(92,51),(104,56),(113,50),(127,49),(139,55),(141,64),(133,70),(130,79),(118,85),(104,81),(93,86),(78,90),(64,87),(56,82)]
def blob(c,g=0,dy=0):
    q=[np.array(p,float) for p in pts]; ce=np.mean(q,0); q=[ce+(p-ce)*(1+g/np.linalg.norm(p-ce))+[0,dy] for p in q]; n=len(q); c.move_to(*((q[0]+q[-1])/2))
    for i in range(n): a=q[i]; b=(q[i]+q[(i+1)%n])/2; p=c.get_current_point(); c.curve_to(p[0]+(a[0]-p[0])*2/3,p[1]+(a[1]-p[1])*2/3,b[0]+(a[0]-b[0])*2/3,b[1]+(a[1]-b[1])*2/3,*b)
    c.close_path()
def layer(f):
    s=C.ImageSurface(C.FORMAT_ARGB32,w*k,h*k); c=C.Context(s); c.scale(k,k); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); f(c); return cv2.GaussianBlur(cv2.resize(np.ndarray((h*k,w*k,4),np.uint8,bytes(s.get_data())).copy(),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),.35)
def over(a,tx=None):
    r=M[Y0:Y0+h,X0:X0+w].astype(np.float32); al=a[...,3:]/255; M[Y0:Y0+h,X0:X0+w]=np.clip(r*(1-al)+a[...,:3]+(tx*al if tx is not None else 0),0,255)
grain=raw[640:640+h,440:440+w].astype(np.float32); grain=np.clip(grain-cv2.GaussianBlur(grain,(0,0),3),-12,12)*.6
def bank(c): blob(c,3.4,1.6); c.set_source_rgb(*rgb('#8a5f36')); c.fill_preserve(); c.set_source_rgb(*rgb('#3a2812')); c.set_line_width(1); c.stroke(); blob(c,2.6); c.set_source_rgb(*rgb('#d9ab66')); c.fill()
over(layer(bank),grain)
wat=layer(lambda c:(blob(c,0),c.set_source_rgb(1,1,1),c.fill()))[...,3:]/255; sea=raw[438:478,1078:1160]; sea=np.vstack([sea,sea])[:44]; sea=np.hstack([sea,sea[:,::-1]])[:,:96]; sx,sy=X0+49,Y0+48; sm=wat[48:92,49:145]; r=M[sy:sy+44,sx:sx+96].astype(np.float32); M[sy:sy+44,sx:sx+96]=np.clip(r*(1-sm)+sea*sm,0,255)
def pad(c,x,y,rx,ry,a): c.save(); c.translate(x,y); c.scale(rx,ry); c.move_to(0,0); c.arc(0,0,1,math.radians(a+24),math.radians(a+336)); c.close_path(); c.restore(); c.set_source_rgb(*rgb('#868a3a')); c.fill_preserve(); c.set_source_rgb(*rgb('#33240f')); c.set_line_width(.8); c.stroke()
def top(c):
    c.save(); blob(c,0); c.clip(); blob(c,0,0); c.set_source_rgb(*rgb('#7a5430')); c.set_line_width(5.2); c.translate(0,-.6); c.stroke(); c.restore()   # the earth of the far bank, seen above the water
    c.save(); blob(c,0); c.clip(); c.new_path(); c.translate(0,2.6); blob(c,-1.2); c.set_source_rgba(*rgb('#d9cfa4'),.7); c.set_line_width(.8); c.set_dash([11,6,5,7]); c.stroke(); c.restore()
    blob(c,0); c.set_source_rgb(*rgb('#2f2413')); c.set_line_width(1); c.stroke()
    for a in((74,76,8,3.3,20),(89,70,5.5,2.3,200),(112,72,7,2.9,150),(123,64,4.6,2,40),(84,81,4,1.7,100)): pad(c,*a)
    for x,y,l,b in((134,68,15,2),(137,66,11,4),(131,71,12,-1.5),(56,80,12,-2),(59,83,9,1),(53,78,8,-3)):   # reeds
        c.move_to(x,y+3); c.curve_to(x,y,x+b*.3,y-l*.6,x+b,y-l); c.set_source_rgb(*rgb('#3d4420')); c.set_line_width(1.2); c.stroke(); c.move_to(x+b*.75,y-l+4); c.line_to(x+b,y-l-.5); c.set_source_rgb(*rgb('#5a3618')); c.set_line_width(2.4); c.stroke()
    for x,y,q in((101,84,4.2),(108,86,3),(140,59,3.4)):   # stones
        c.save(); c.translate(x,y); c.scale(q,q*.7); c.arc(0,0,1,0,7); c.restore(); c.set_source_rgb(*rgb('#b59a78')); c.fill_preserve(); c.set_source_rgb(*rgb('#33240f')); c.set_line_width(.9); c.stroke()
over(layer(top),None)
# 4. the boot, a little bigger now that it's a place of its own, with its shadow on the grass
f=1.16; W2,H2=round(bw*f),round(bh*f); b2=cv2.resize(boot,(W2,H2),interpolation=cv2.INTER_CUBIC).astype(np.float32); q=cv2.resize(tight,(W2,H2),interpolation=cv2.INTER_AREA)[...,None]/255.
X,Y=931,291; sh=np.zeros((h,w),np.uint8); cv2.ellipse(sh,(X-X0+50,Y-Y0+88),(38,8),-8,0,360,1,-1); s=soft(sh,2.5)*.38; r=M[Y0:Y0+h,X0:X0+w]; M[Y0:Y0+h,X0:X0+w]=np.clip(r*(1-s)+np.array([18,40,52])*s,0,255)
r=M[Y:Y+H2,X:X+W2].astype(np.float32); M[Y:Y+H2,X:X+W2]=np.clip(r*(1-q)+b2*q,0,255)
cv2.imwrite(R+'mapClose_v9.png',M)
# 5. the same change on the map hanging on the Ops Room wall
W=cv2.imread(R+'wallMap_v6.png'); o=cv2.ORB_create(6000); gr=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); s=cv2.resize(old,(590,393),interpolation=cv2.INTER_AREA); k1,d1=o.detectAndCompute(gr(s),None); k2,d2=o.detectAndCompute(gr(W),None)
mt=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(d1,d2),key=lambda m:m.distance)[:900]; H,_=cv2.findHomography(np.float32([k1[m.queryIdx].pt for m in mt])*1200/590,np.float32([k2[m.trainIdx].pt for m in mt]),cv2.RANSAC,1.5)
wp=lambda i:cv2.warpPerspective(cv2.GaussianBlur(i,(0,0),.8),H,(900,1200),flags=cv2.INTER_AREA).astype(np.float32); A,B=wp(old),wp(M); d=np.abs(cv2.GaussianBlur(M,(0,0),1).astype(int)-cv2.GaussianBlur(old,(0,0),1)).max(2)>6; d=cv2.dilate(d.astype(np.uint8)*255,np.ones((9,9),np.uint8)); dm=cv2.GaussianBlur(cv2.warpPerspective(d,H,(900,1200)),(0,0),1)[...,None]/255.
lo=lambda i:cv2.GaussianBlur(i,(0,0),25); N=B*lo(W.astype(np.float32)+1)/lo(A+1); W2=np.clip(W*(1-dm)+N*dm,0,255).astype(np.uint8); cv2.imwrite(R+'wallMap_v9.png',W2)
cv2.imwrite('/tmp/s.jpg',np.hstack([cv2.resize(M[80:480,790:1190],(1200,1200),interpolation=cv2.INTER_CUBIC),cv2.resize(W2[430:630,560:760],(1200,1200),interpolation=cv2.INTER_CUBIC)]))
