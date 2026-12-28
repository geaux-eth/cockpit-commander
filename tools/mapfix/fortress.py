# Aetheris on the campaign map: the castle comes off its cloud and the flying fortress hangs over it (GEAUX, Dec 28). fortcut.png = the movie's own fortress in 3D (tools/worlds/fort.js)
import cv2,numpy as np,sys
M=cv2.imread('/home/claude/r8/map.png'); X0,Y0,X1,Y1=1024,0,1843,588; c=M[Y0:Y1,X0:X1].copy(); H,W=c.shape[:2]
# the cloud: flood each puff from inside, up to its ink line, then take the line too
cl=np.zeros((H,W),np.uint8); lum=c.max(2)
for s in ((150,450),(230,462),(300,462),(410,465),(510,455),(470,470),(340,470),(200,420),(250,440),(440,480)):
    if lum[s[1],s[0]]<150: continue
    m=np.zeros((H+2,W+2),np.uint8); cv2.floodFill(c.copy(),m,s,0,(9,)*3,(9,)*3,4|cv2.FLOODFILL_MASK_ONLY|(255<<8)); q=m[1:-1,1:-1]
    if q[:390].any(): print('leak',s,np.where(q)[0].min())
    cl|=q
cl[:392]=0; cl=cv2.morphologyEx(cl,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); cl=cv2.dilate(cl,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); 
# the castle: everything of it above the cloud
ca=np.zeros((H,W),np.uint8); P=[(214,442),(214,322),(282,322),(296,272),(362,272),(372,236),(452,238),(452,286),(515,288),(515,336),(494,350),(494,442)]; cv2.fillPoly(ca,[np.array(P)],255); ca=cv2.dilate(ca,np.ones((5,5),np.uint8)); ca[cl>0]=0
# fill behind it with the valley's own haze: a blur of what's round the castle with every ink line left out
ok=((ca==0)&(cl==0)&(c.max(2)>118)).astype(np.float32); ok[H-150:]=0; num=cv2.GaussianBlur(c*ok[...,None],(0,0),34); den=cv2.GaussianBlur(ok,(0,0),34)[...,None]; soft=(num+np.array([98,140,172])*.03)/(den+.03); a=cv2.GaussianBlur(cv2.dilate(ca,np.ones((7,7),np.uint8)),(0,0),3)[...,None]/255.; rng=np.random.default_rng(3); g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.4)*10+cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),14)*90; bg=c*(1-a)+(soft+g[...,None])*a
f=cv2.imread('/home/claude/cockpit-commander/art/map/fortress_cut.png',-1).astype(np.float32); w=int(sys.argv[1]) if len(sys.argv)>1 else 420; h=round(f.shape[0]*w/f.shape[1]); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA)
rgb=f[...,:3]/np.maximum(f[...,3:]/255,1e-3); y=(rgb@np.array([.114,.587,.299]))[...,None]/255   # the map's own faded inks: brown ink to cream paper, a breath of the real color left
ramp=np.array([[24,32,44],[52,74,104],[96,136,172],[150,190,222],[190,222,240]],np.float32); t=np.clip(y[...,0],0,1)*4; i=np.minimum(t.astype(int),3); fr=(t-i)[...,None]; tone=ramp[i]*(1-fr)+ramp[i+1]*fr; rgb=tone*.72+rgb*.28*np.array([.82,.93,1.0])
fa=f[...,3:]/255; cx,top=360,int(sys.argv[2]) if len(sys.argv)>2 else 88; x=cx-w//2; R=bg.astype(np.float32); ol=np.clip(cv2.GaussianBlur(cv2.dilate(fa[...,0].astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))),(0,0),.6),0,1)[...,None]
sh=cv2.GaussianBlur(np.pad(fa[...,0],((0,0),(0,0))),(0,0),9)[...,None]; ys=slice(top,min(H,top+h)); n=ys.stop-top; R[ys,x:x+w]=R[ys,x:x+w]*(1-sh[:n]*.12); R[ys,x:x+w]=R[ys,x:x+w]*(1-ol[:n])+np.array([22,30,42])*ol[:n]; R[ys,x:x+w]=R[ys,x:x+w]*(1-fa[:n])+rgb[:n]*fa[:n]
k=(cv2.GaussianBlur(cl,(0,0),1)/255.)[...,None]; R=R*(1-k)+c*k; M[Y0:Y1,X0:X1]=np.clip(R,0,255).astype(np.uint8); cv2.imwrite('/home/claude/r8/map10.png',M); cv2.imwrite('/home/claude/r8/mc.png',M[Y0:Y1,X0:X1])
