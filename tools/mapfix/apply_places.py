# puts the rebuilt places into master.html: the close-up map and the small map on the Ops Room wall. apply_places.py <old map> <new map>
import re,base64,cv2,numpy as np,sys,io
P='/home/claude/cockpit-commander/master.html'; s=open(P).read(); g=lambda k:re.search(r"UIK\."+k+r" = 'data:image/\w+;base64,([^']+)'",s)
dec=lambda b:cv2.imdecode(np.frombuffer(base64.b64decode(b),np.uint8),-1); W=dec(g('wallMap')[1]); al=W[...,3] if W.shape[2]==4 else None; W=W[...,:3].copy(); old=cv2.imread(sys.argv[1]); new=cv2.imread(sys.argv[2]); print('wall',W.shape)
gr=lambda i:cv2.cvtColor(i,cv2.COLOR_BGR2GRAY); best=None
for f in (.15,.2,.25,.3,.4):
    a=cv2.resize(old,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); o=cv2.SIFT_create(9000); k1,d1=o.detectAndCompute(gr(a),None); k2,d2=o.detectAndCompute(gr(W),None); m=[p for p,q in cv2.BFMatcher().knnMatch(d1,d2,k=2) if p.distance<.72*q.distance]
    if len(m)<20: continue
    Hm,ok=cv2.findHomography(np.float32([k1[p.queryIdx].pt for p in m]),np.float32([k2[p.trainIdx].pt for p in m]),cv2.RANSAC,2.0); n=int(ok.sum()); print(f,len(m),n)
    if best is None or n>best[0]: best=(n,Hm@np.diag([f,f,1]))
H=best[1]; w,h=W.shape[1],W.shape[0]; k=3; S=np.diag([k,k,1.]); wp=lambda i:cv2.resize(cv2.warpPerspective(i,S@H,(w*k,h*k),flags=cv2.INTER_AREA),(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
A,B=wp(old),wp(new); d=(np.abs(new.astype(int)-old).max(2)>6).astype(np.uint8)*255; d=cv2.dilate(cv2.morphologyEx(d,cv2.MORPH_CLOSE,np.ones((41,41),np.uint8)),np.ones((9,9),np.uint8)); dm=cv2.GaussianBlur(cv2.warpPerspective(d,H,(w,h)).astype(np.float32),(0,0),1.5)[...,None]/255.
lo=lambda i:cv2.GaussianBlur(i,(0,0),25); N=B*lo(W.astype(np.float32)+1)/lo(A+1); W2=np.clip(W*(1-dm)+N*dm,0,255).astype(np.uint8); cv2.imwrite('/tmp/wall_new.png',W2); cv2.imwrite('/tmp/wall_old.png',W)
from PIL import Image
def enc(bgr,q,a=None):
    im=Image.fromarray(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB)); 
    if a is not None: im.putalpha(Image.fromarray(a))
    o=io.BytesIO(); im.save(o,'webp',quality=q,method=6); return base64.b64encode(o.getvalue()).decode()
for key,v in (('wallMap',enc(W2,92,al)),('mapClose',enc(new,90))): m=g(key); print(key,len(m[1]),'->',len(v)); s=s[:m.start(1)]+v+s[m.end(1):]
s=re.sub(r"(UIK\.(?:wallMap|mapClose) = 'data:image/)\w+;",r"\1webp;",s); open(P,'w').write(s)
