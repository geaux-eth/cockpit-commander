import cv2, numpy as np
im=cv2.cvtColor(cv2.imread('sea.webp'),cv2.COLOR_BGR2RGB); S=1024; P=256
w=cv2.copyMakeBorder(im,P,P,P,P,cv2.BORDER_WRAP).astype(np.int32); r,g,b=w[...,0],w[...,1],w[...,2]
E=lambda k:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))
land=((g>b+1)|(r>95)).astype(np.uint8); land=cv2.morphologyEx(land,cv2.MORPH_OPEN,E(15)); 
n,l,st,_=cv2.connectedComponentsWithStats(land); big=np.isin(l,[i for i in range(1,n) if st[i,4]>250]).astype(np.uint8)
pale=((g>172)&(b<225)&(r<200)).astype(np.uint8); pale=cv2.morphologyEx(pale,cv2.MORPH_OPEN,E(7))
m=cv2.dilate(cv2.bitwise_or(cv2.dilate(big,E(75)),cv2.bitwise_and(pale,cv2.dilate(big,E(121)))),E(11))
clean=cv2.medianBlur(w.astype(np.uint8),31)                       # sparkles off, shapes kept
f=((clean[...,1].astype(np.float32)-128)/(160-128)).clip(0,1); f=(f>.5).astype(np.float32)
q=cv2.GaussianBlur(f,(0,0),3); fill=f.copy(); fill[m>0]=0.5
for s in (60,30,15,8):                                        # pour the shapes from round the hole into it
    for _ in range(60):
        g2=cv2.blur(fill,(s|1,s|1)); fill=np.where(m>0,g2,f)
fill=cv2.GaussianBlur(fill,(0,0),7); lab=np.clip((fill-.5)*18+.5,0,1)[...,None]
base,band=np.array([3,128,142.]),np.array([13,160,165.]); water=base+(band-base)*lab
# painted sparkles: keep the ones outside, and lend some to the emptied places
sp=np.clip((w-clean.astype(np.int32))[...,0]/235.,0,1).astype(np.float32); sp[cv2.dilate(big,E(41))>0]=0
a=cv2.GaussianBlur((m>0).astype(np.float32),(0,0),4)[...,None]
flat=cv2.GaussianBlur(np.where(m[...,None]>0,water,w).astype(np.float32),(0,0),.6)
orig=np.where(np.dstack([sp]*3)>.02,w,w).astype(np.float32); o=orig*(1-a)+water*a
def lend(sx,sy,dx,dy,W=150,H=66):
    s=sp[P+sy:P+sy+H,P+sx:P+sx+W][...,None]; y,x=P+dy,P+dx; o[y:y+H,x:x+W]=o[y:y+H,x:x+W]*(1-s)+np.array([249,240,205.])*s
k=1024/900; 
lend(int(300*k),int(618*k),int(620*k),int(178*k)); lend(int(300*k),int(618*k),int(560*k),int(800*k)); lend(int(185*k),int(205*k),int(110*k),int(372*k))
o=np.clip(o[P:-P,P:-P],0,255).astype(np.uint8); cv2.imwrite('b2/lp/water.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR)); cv2.imwrite('w.png',cv2.resize(cv2.cvtColor(np.tile(o,(2,2,1)),cv2.COLOR_RGB2BGR),(1100,1100),interpolation=cv2.INTER_AREA))
