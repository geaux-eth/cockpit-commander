import numpy as np
from numba import njit
import trimesh
from PIL import Image
@njit(cache=True)
def rast(P,F,H,W,Z,ID,B):
    for f in range(len(F)):
        a,b,c=P[F[f,0]],P[F[f,1]],P[F[f,2]]
        x0=max(0,int(min(a[0],b[0],c[0])));x1=min(W-1,int(max(a[0],b[0],c[0]))+1);y0=max(0,int(min(a[1],b[1],c[1])));y1=min(H-1,int(max(a[1],b[1],c[1]))+1)
        D=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(D)<1e-9: continue
        for y in range(y0,y1+1):
            for x in range(x0,x1+1):
                w1=((x-a[0])*(c[1]-a[1])-(y-a[1])*(c[0]-a[0]))/D; w2=((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D; w0=1-w1-w2
                if w0<-1e-6 or w1<-1e-6 or w2<-1e-6: continue
                z=w0*a[2]+w1*b[2]+w2*c[2]
                if z>Z[y,x]: Z[y,x]=z; ID[y,x]=f; B[y,x,0]=w0;B[y,x,1]=w1;B[y,x,2]=w2
def shot(X,F,s,band,N,peg,ss=170,H=1100,W=900,tilt=0,yaw=0):
    m=trimesh.creation.icosphere(3,peg[3]); m.apply_translation(peg[1])
    st=trimesh.creation.cylinder(peg[2],segment=[peg[0],peg[1]]); n=len(X)
    nn=np.zeros_like(X); 
    fn=np.cross(X[F[:,1]]-X[F[:,0]],X[F[:,2]]-X[F[:,0]])
    for k in range(3): np.add.at(nn,F[:,k],fn)
    P=np.vstack([X,m.vertices,st.vertices]); FF=np.vstack([F,m.faces+n,st.faces+n+len(m.vertices)])
    a,b=np.radians(tilt),np.radians(yaw); Ry=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]]); R=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]])@Ry
    Q=P@R.T; Q=np.stack([W/2+Q[:,0]*ss,220-Q[:,1]*ss,Q[:,2]],1)
    Z=np.full((H,W),-1e9);ID=np.full((H,W),-1);B=np.zeros((H,W,3)); rast(Q,FF,H,W,Z,ID,B)
    im=np.full((H,W,3),225.); v=ID>=0; ish=v&(ID<len(F)); nr=nn@R.T; f=FF[ID]
    nz=(nr[np.where(f<n,f,0)]*B[...,None]).sum(2); nz/=np.linalg.norm(nz,axis=2,keepdims=True)+1e-9
    ring=np.minimum(f[...,0]//N,len(s)-1); isb=s[ring]<band
    g=X[F]; out=nz[...,2]
    # outside of the cone: mesh winding gives sign; decide by comparing with rest
    sg=shot.sg; front=(out*sg)>0
    sh=.65+.35*np.abs(nz@np.array([-.4,.6,.69]))
    for c in range(3):
        col=np.where(front,np.where(isb,(233,166,60)[c],(245,207,124)[c]),(120,70,24)[c]); im[...,c]=np.where(ish,col*sh,np.where(v,(150,100,60)[c]*.95,im[...,c]))
    e=np.zeros((H,W),bool); d=(np.abs(np.diff(Z,axis=0,append=0))>.12)|(np.abs(np.diff(Z,axis=1,append=0))>.12); im[d]=30
    return Image.fromarray(im.clip(0,255).astype('uint8')),dict(Z=Z,ID=ID,B=B)
shot.sg=1
