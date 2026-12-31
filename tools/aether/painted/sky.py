"""Aetheris, the sea of clouds (Dec 31, version 3). GEAUX: "I don't mind the 3D art for the enemies. I'm more so meant the land and the clouds."
Built from HIS painted clouds (art/sky/k00 to k06, the ones on the title and over Agarica): three flat tones, crisp scalloped edges, no soft shading.
They're piled in banks so each one hides the flat foot of the one behind, and the front of a bank ends in round lobes of the same blue, so nothing reads as a side view.
One sky twice as tall, cut in two (ae0, ae1): the pair runs on without a seam. 2 px a game pixel."""
import numpy as np, cv2, sys
import os; R='/home/claude/cockpit-commander/art/'; W,H=800,int(os.environ.get('SKYH',4480)); S=2   # SKYH=2240: one that loops on itself (art/grounds/aether.webp)
rgb=lambda c: np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)
SRC=[rgb('#fdf6e6'),rgb('#d9eaf4'),rgb('#8cbbdf')]
def load(i,flip,z):   # his cloud as a map of 1 cream, 2 pale, 3 blue: enlarged clean, never blurry
    im=cv2.cvtColor(cv2.imread(R+f'sky/k{i:02d}.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32)
    im=cv2.resize(im,None,fx=z*S,fy=z*S,interpolation=cv2.INTER_CUBIC); a=im[...,3]>128
    d=np.stack([((im[...,:3]-c)**2).sum(-1) for c in SRC]); m=(d.argmin(0)+1).astype(np.uint8); m=cv2.medianBlur(m,5); m[~a]=0
    return m[:,::-1] if flip else m
def noise(cell,seed,octs=3):
    out=0; k=1; t=0
    for o in range(octs):
        c=max(2,cell/2**o); gy,gx=max(2,round(H/c)),max(2,round(W/c)); g=np.random.RandomState(seed*7+o).rand(gy,gx).astype(np.float32); g=np.pad(g,((2,2),(2,2)),'wrap'); b=cv2.resize(g,(round((gx+4)*W/gx),round((gy+4)*H/gy)),interpolation=cv2.INTER_CUBIC); y0,x0=round(2*H/gy),round(2*W/gx); out=out+b[y0:y0+H,x0:x0+W]*k; t+=k; k*=.5
    return out/t
class Sky:
    def __init__(s): s.m=np.zeros((H*S,W*S),np.uint8)
    def stamp(s,m,x,y):   # x,y = the middle of its foot; the sky wraps top to bottom
        h,w=m.shape; x0=int(x*S-w/2); y0=int(y*S-h)
        for oy in(-H*S,0,H*S):
            a,b=max(0,y0+oy),min(H*S,y0+oy+h); c,d=max(0,x0),min(W*S,x0+w)
            if a<b and c<d: q=m[a-y0-oy:b-y0-oy,c-x0:d-x0]; t=s.m[a:b,c:d]; t[q>0]=q[q>0]
    def cloud(s,i,x,y,z=1.,flip=True): s.stamp(load(i,flip,z),x,y)
    def foot(s,x,y,w,r,z=1.):   # the round underside every cloud gets, drawn before it: lobes of his darkest blue, so no cloud ends in a flat shelf
        q=np.zeros((int(170*S),int((w+160)*S)),np.uint8); cx=q.shape[1]/2; n=max(3,int(w/(44*z)))
        for k in range(n+1):
            u=k/n*2-1; e=np.sqrt(max(0,1-u*u*.96)); R_=z*r.uniform(22,38)*(.5+.6*e); cv2.circle(q,(int(cx+u*w/2*S),int((80+z*(e*20-8+r.uniform(-6,6)))*S)),int(R_*S),3,-1)
        s.stamp(q,x,y+90)
    def full(s,i,x,y,z,flip,r):
        m=load(i,flip,z); w=m.shape[1]/S; s.foot(x+(-.03 if flip else .03)*w,y,w*.66,r,min(1.25,z*1.05)); s.stamp(m,x,y)
def build(seed=4):
    far,near=Sky(),Sky(); r=np.random.RandomState(seed); T=[0,1,2]; B=[3,4,5,6]
    y=60   # far, small and pale: low banks deep below
    while y<H-40: far.full(int(r.choice(B+[7,9])),r.uniform(60,740),y,r.uniform(.5,.75),r.rand()<.5,r); y+=r.uniform(90,170)
    items=[]; y=-60; side=1   # near: great banks from one side, then the other, with open sky between
    while y<H-120:
        L=r.uniform(300,520); wid=r.uniform(240,470); cx=wid*.30 if side<0 else W-wid*.30; rows=max(2,round(L/125))
        for j in range(rows+1):
            u=j/rows; e=np.sin(np.pi*(.16+.72*u))**.7; ww=wid*e; yy=y+190+u*(L-190); n=max(1,round(ww/300))
            for k in range(n): big=r.rand()<(.8 if j<rows else .35); items.append((yy+r.uniform(-16,16),int(r.choice(T if big else [3,4,6,6])),cx+((k+.5)/n-.5)*ww*1.05+r.uniform(-34,34),r.uniform(.95,1.3) if big else r.uniform(.72,.95),r.rand()<.82))
        y+=L*r.uniform(.86,1.02); side=-side
    for it in sorted(items,key=lambda t:t[0]): near.full(it[1],it[2],it[0],it[3],it[4],r)
    for L in(far,near):   # no crumbs: stray dots go, pinholes fill
        n,lab,st,_=cv2.connectedComponentsWithStats((L.m>0).astype(np.uint8)); [L.m.__setitem__(lab==i,0) for i in range(1,n) if st[i,4]<9000]
        n,lab,st,_=cv2.connectedComponentsWithStats((L.m==0).astype(np.uint8)); [L.m.__setitem__(lab==i,3) for i in range(1,n) if st[i,4]<2600]
    return far.m,near.m
def paint(far,near):
    # his title sky's blue, a little faded, with its brush marks
    sk=cv2.cvtColor(cv2.imread(R+'sky/sky_painted.png'),cv2.COLOR_BGR2RGB)[560:800,480:980].astype(np.float32); sk=cv2.resize(sk,(W,384),interpolation=cv2.INTER_CUBIC); br=sk-cv2.GaussianBlur(sk,(0,0),22); br=np.clip(np.vstack([br,br[::-1]]),-7,7); br=np.tile(br,(H//br.shape[0]+1,1,1))[:H]
    n=noise(420,3,3); a,b,c=rgb('#4b93bd'),rgb('#5aa1c8'),rgb('#6bb0d2'); sky=np.where((n>.56)[...,None],c,np.where((n>.45)[...,None],b,a)); sky=cv2.GaussianBlur(sky.astype(np.float32),(0,0),1.1)+br*.8
    def lay(img,m,cols,al=1.):
        big=np.zeros(m.shape+(3,),np.float32)
        for i,c in enumerate(cols): big[m==i+1]=rgb(c)
        A=cv2.resize((m>0).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA)[...,None]; C=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA); return img*(1-A*al)+C*al
    img=lay(sky,far,['#97c5db','#86bad5','#74aecd'])
    # one flat shadow of the near banks on what's under them
    sh=cv2.resize((near>0).astype(np.float32),(W,H),interpolation=cv2.INTER_AREA); sh=np.roll(sh,52,0); sh=np.hstack([np.repeat(sh[:,:1],22,1),sh[:,:-22]]); img=img*(1-.13*sh[...,None])
    img=lay(img,near,['#ece6d6','#c5d9e4','#8bb5d1'])
    img+=(noise(5,77,2)-.5)[...,None]*5+(noise(170,78,3)-.5)[...,None]*8
    return np.clip(img,0,255).astype(np.uint8)
if __name__=='__main__':
    p=paint(*build(int(sys.argv[1]) if len(sys.argv)>1 else 4)); cv2.imwrite('/tmp/sky3.png',p[...,::-1])
    q=cv2.resize(p,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); cv2.imwrite('/tmp/sky3s.jpg',np.hstack([q[i*560:(i+1)*560] for i in range(H//1120)])[...,::-1])
