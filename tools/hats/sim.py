import numpy as np, sys
from numba import njit
from scipy.spatial import cKDTree
# a soft cone hat with a turned-up band, hung on a peg. units: band radius 1. x right, y up, z to viewer, wall z=0
def mesh(N=56,L=3.7,band=.95,nr=62):
    s=np.linspace(0,L,nr); P=[]
    for v in s:
        r=1.0-0.05*(v/band) if v<band else .95*(1-((v-band)/(L-band))**1.12)*.93+.07+.0
        P.append([(r*np.cos(a),r*np.sin(a),v) for a in np.linspace(0,2*np.pi,N,endpoint=False)])
    return np.array(P),s,band
@njit(cache=True)
def solve(X,V,W,ci,cj,cl,ck,pa,pb,pr,kr,pin,pinp,steps,it,dt,g,pairs,npair,th,damp,wall,fric):
    n=len(X)
    for st in range(steps):
        Xo=X.copy()
        for i in range(n):
            if W[i]==0: continue
            V[i,1]-=g*dt
            for k in range(3): V[i,k]*=damp; X[i,k]+=V[i,k]*dt
        for q in range(it):
            for c in range(len(ci)):
                i,j=ci[c],cj[c]; d=X[i]-X[j]; l=np.sqrt((d*d).sum())+1e-9; w=W[i]+W[j]
                if w==0: continue
                k=ck[c]
                if k<0:   # only resist getting closer (bending)
                    if l>=cl[c]: continue
                    k=-k
                f=k*(l-cl[c])/l/w
                for m in range(3): X[i,m]-=W[i]*f*d[m]; X[j,m]+=W[j]*f*d[m]
            for c in range(npair):
                i,j=pairs[c,0],pairs[c,1]; d=X[i]-X[j]; l=np.sqrt((d*d).sum())+1e-9
                if l<th:
                    f=.5*(l-th)/l
                    for m in range(3): X[i,m]-=f*d[m]*(W[i]>0); X[j,m]+=f*d[m]*(W[j]>0)
            for i in range(n):
                if W[i]==0: continue
                if X[i,2]<wall: 
                    X[i,2]=wall; 
                    for m in range(2): X[i,m]=X[i,m]*.93+Xo[i,m]*.07
                # peg
                ab=pb-pa; t=((X[i]-pa)*ab).sum()/(ab*ab).sum(); t=min(1.,max(0.,t)); c0=pa+t*ab; d=X[i]-c0; l=np.sqrt((d*d).sum())+1e-9
                if l<pr:
                    for m in range(3): X[i,m]=c0[m]+d[m]/l*pr; 
                    for m in range(3): X[i,m]=X[i,m]*(1-fric)+Xo[i,m]*fric
                d=X[i]-pb; l=np.sqrt((d*d).sum())+1e-9
                if l<kr:
                    for m in range(3): X[i,m]=(pb[m]+d[m]/l*kr)*(1-fric)+Xo[i,m]*fric
            for c in range(len(pin)):
                for m in range(3): X[pin[c],m]=pinp[c,m]
        for i in range(n):
            for m in range(3): V[i,m]=(X[i,m]-Xo[i,m])/dt
def run(mode,seed=0,secs=6,**kw):
    P,s,band=mesh(**{k:v for k,v in kw.items() if k in('N','L','band','nr')}); nr,N,_=P.shape; idx=np.arange(nr*N).reshape(nr,N)
    rest=P.reshape(-1,3); C=[]
    def add(a,b,k): C.append((a,b,np.linalg.norm(rest[a]-rest[b]),k))
    bs=kw.get('bs',.5); cs=kw.get('cs',.06)
    for i in range(nr):
        inb=s[i]<=band
        for j in range(N):
            a=idx[i,j]
            add(a,idx[i,(j+1)%N],1.)
            add(a,idx[i,(j+2)%N],-(bs if inb else cs))
            add(a,idx[i,(j+4)%N],-(bs*.6 if inb else cs*.6))
            if inb: add(a,idx[i,(j+8)%N],-(bs*.25))
            if i+1<nr: add(a,idx[i+1,j],1.); add(a,idx[i+1,(j+1)%N],.5); add(a,idx[i+1,(j-1)%N],.5)
            if i+2<nr: add(a,idx[i+2,j],-(bs if inb else cs))
            if i+5<nr: add(a,idx[i+5,j],-(bs*.6 if inb else cs*.4))
    ci=np.array([c[0] for c in C]);cj=np.array([c[1] for c in C]);cl=np.array([c[2] for c in C]);ck=np.array([c[3] for c in C],float)
    rng=np.random.default_rng(seed); X=rest+rng.normal(0,.012,rest.shape); W=np.ones(len(X)); pin=np.zeros(0,int); pinp=np.zeros((0,3))
    pa=np.array([-.45,-1.3,-.1]); pb=np.array([0.,0.,1.0]); pr=.27; kr=.39
    if mode=='over':   # peg inside the hat: the band sits over the peg, opening toward the peg's foot
        ax=pb-pa; ax=ax/np.linalg.norm(ax); ax=np.array(kw.get('axis',ax),float); ax/=np.linalg.norm(ax)
        off=pb-ax*kw.get('depth',.75)
    else:              # opening to us, back of the band caught behind the knob
        ax=np.array(kw.get('axis',(0,-1,-.15)),float); ax/=np.linalg.norm(ax); off=np.array([0,.1,1.0])
    up=np.array([0,1.,0]) if abs(ax[1])<.95 else np.array([0,0,1.]); u=np.cross(up,ax);u/=np.linalg.norm(u); v=np.cross(ax,u)
    X=off+X[:,:1]*u+X[:,1:2]*v+X[:,2:]*ax
    if mode=='hook':
        j=np.argmin(X[:N,2]); j=(j+kw.get('jo',0))%N; pin=np.array([idx[r,(j+d)%N] for r in(0,1,2) for d in(-2,-1,0,1,2)]); 
        pinp=np.array([[d*.09,.02-abs(d)*.05-r*.06,.48] for r in(0,1,2) for d in(-2,-1,0,1,2)])
        X=X+(pinp[2]-X[idx[0,j]])
    if mode=='photo':
        ax=np.array(kw.get('axis',(1,-.45,.12)),float); ax/=np.linalg.norm(ax); up=np.array([0,1.,0]); u=np.cross(up,ax);u/=np.linalg.norm(u); v=np.cross(ax,u)
        R0=rest+rng.normal(0,.012,rest.shape); X=R0[:,:1]*u*.55+R0[:,1:2]*v*1.25+R0[:,2:]*ax
        r0=int(np.argmin(abs(s-band*.45))); j=int(np.argmax(X[r0*N:(r0+1)*N,1]))
        rs=range(r0-3,r0+4); ds=range(-3,4)
        pin=np.array([idx[r,(j+d)%N] for r in rs for d in ds]); X=X-X[idx[r0,j]]+np.array([0,.36,.75])
        bx=np.array([1,-.3,0]); bx/=np.linalg.norm(bx)
        pinp=np.array([np.array([0,.36-.10*(d/3)**2*1.6-.03*((r-r0)/3)**2,.75+d*.085])+bx*(s[r]-s[r0]) for r in rs for d in ds])
        pa=np.array([-.2,-.6,-.1]); pb=np.array([0,0,.72]); pr=.05; kr=.3
    if mode=='front':
        pa=np.array([0,-.12,-.1]); pb=np.array(kw.get('pb',(0,.12,1.0)),float); pr=.24; kr=.36
        ax=pb-pa; ax/=np.linalg.norm(ax); u=np.array([1.,0,0]); v=np.cross(ax,u)
        R0=rest+rng.normal(0,.012,rest.shape); rr=np.where(R0[:,2]<band,1,1)
        X=R0[:,:1]*u+R0[:,1:2]*v+R0[:,2:]*ax
        j=int(np.argmax(X[:N,1])); X=X+pa+ax*.18; X[:,1]-=X[j,1]-(pa+ax*.18)[1]-kr
        rs=[r for r in range(nr) if s[r]<=band*kw.get('pinl',.9)]; ds=(-2,-1,0,1,2)
        pin=np.array([idx[r,(j+d)%N] for r in rs for d in ds])
        pinp=np.array([pa+ax*(.18+s[r])+np.array([np.sin(d*.29)*kr*(1 if idx[0,1]%N==1 else 1)*np.sign((X[idx[0,(j+1)%N]]-X[idx[0,j]])[0]),np.cos(d*.29)*kr,0]) for r in rs for d in ds])
    V=np.zeros_like(X); th=kw.get('th',.085); fr=30; rd=None
    dt=1/240
    for f in range(int(secs*fr)):
        t=cKDTree(X); pr_=t.query_pairs(th*1.6,output_type='ndarray')
        if len(pr_): pr_=pr_[np.linalg.norm(rest[pr_[:,0]]-rest[pr_[:,1]],axis=1)>th*1.7]
        if not len(pr_): pr_=np.zeros((0,2),int)
        solve(X,V,W,ci,cj,cl,ck,pa,pb,pr,kr,pin,pinp,8,14,dt,6.,pr_,len(pr_),th,.996 if f<secs*fr*.6 else .97,.05,kw.get('fric',.03))
    F=[]
    for i in range(nr-1):
        for j in range(N): a,b,c,d=idx[i,j],idx[i,(j+1)%N],idx[i+1,(j+1)%N],idx[i+1,j]; F+=[(a,b,c),(a,c,d)]
    k=len(X); X=np.vstack([X,X[idx[-1]].mean(0)]); F+=[(idx[-1,j],idx[-1,(j+1)%N],k) for j in range(N)]
    return X,np.array(F),s,band,N,(pa,pb,pr,kr)
