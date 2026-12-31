"""Aetheris, the floating islands (Dec 31, version 3), drawn the way his painted sea and title clouds are: flat shapes with clean scalloped edges, two or three tones each,
light from the upper left, no soft shading, no outline. Same pictures, sizes and spots as AEI in game.js. 2 px a game pixel."""
import numpy as np, cv2, sys
OUT='/home/claude/cockpit-commander/art/aether/'; Z=8   # drawn at 8 px a game pixel, saved at 2
rgb=lambda c: tuple(int(c[i:i+2],16) for i in(5,3,1))
G=dict(edge='#d9c48c',lip='#5d7a3a',g0='#7f9a45',g1='#93a94f',g2='#a9b962',path='#d6c08a',t0='#355a37',t1='#4a7140',t2='#648a49',ts='#66823e',
       r0='#584c50',r1='#77635c',r2='#977d6a',r3='#b69a7d',r4='#cdb593',w0='#86b5d1',w1='#c5dde6',w2='#efe9da')
class Pic:
    def __init__(s,w,h,seed): s.w,s.h=w,h; s.c=np.zeros((h*Z,w*Z,3),np.uint8); s.a=np.zeros((h*Z,w*Z),np.uint8); s.r=np.random.RandomState(seed)
    def mask(s,pts=None,discs=()):
        m=np.zeros(s.a.shape,np.uint8); t=lambda x,y:(int(round((x+s.w/2)*Z)),int(round((y+s.h/2)*Z)))
        if pts is not None: cv2.fillPoly(m,[np.array([t(*p) for p in pts],np.int32)],1)
        for x,y,R in discs: cv2.circle(m,t(x,y),int(R*Z),1,-1)
        return m.astype(bool)
    def put(s,m,c,clip=None):
        if clip is not None: m=m&clip
        s.c[m]=rgb(G.get(c,c)); s.a[m]=255
def smooth(P,n=14):   # a closed, rounded line through the points
    P=np.array(P,float); N=len(P); o=[]
    for i in range(N):
        a,b,c,d=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def scallop(P,R,r):   # round lobes along a line: how his bushes and clouds are edged
    P=np.array(P); o=[]; d=0; L=np.hypot(*(P[1:]-P[:-1]).T)
    for p,l in zip(P[:-1],L):
        d-=l
        if d<=0: q=R*r.uniform(.72,1.25); o.append((p[0],p[1],q)); d=q*1.25
    return o
def isle(name,w,h,oy,rx,ry,dp,seed,trees=(),houses=(),clear=0,path=None,fall=None):
    s=Pic(w,h,seed); r=s.r; p=r.rand(4)*6.28; cy=oy
    wob=lambda a:1+.07*np.sin(2*a+p[0])+.06*np.sin(3*a+p[1])+.04*np.sin(5*a+p[2])
    ring=lambda k=1,dy=0:[(np.cos(a)*rx*wob(a)*k,cy+dy+np.sin(a)*ry*wob(a)*k) for a in np.linspace(0,2*np.pi,60,endpoint=False)]
    T=smooth(ring()); top=s.mask(T)
    # the rock underneath: a few broad, blunt lobes of stone, dark ones behind, lit ones in front, each with a lit face, a far side and a crack or two
    depth=ry*dp; edge=lambda x: cy+ry*np.sqrt(max(0,1-min(1,abs(x/rx))**2))*.84
    def lobe(x,ww,L,t,lean):
        j=lambda a:r.uniform(-a,a); y0=edge(x)-ry*.5; y1=edge(x)+L; q=lambda v:y0+(y1-y0)*v; l=lambda v:lean*max(0,v-.4)*1.5
        A=smooth([(x-ww*.55,y0),(x+ww*.55,y0),(x+ww*.56+j(1.5),q(.36)),(x+ww*.44+l(.58)+j(2),q(.58)),(x+ww*.30+l(.78)+j(1.5),q(.78)),(x+ww*.13+l(.95),q(.95)),(x-ww*.02+l(1),q(1.0)),(x-ww*.17+l(.93),q(.92)),(x-ww*.30+l(.74)+j(1.5),q(.74)),(x-ww*.47+l(.52)+j(2),q(.52)),(x-ww*.57+j(1.5),q(.30))],8)
        m=s.mask(A); s.put(m,t[1]); f=r.uniform(-.10,.10)
        s.put(s.mask(smooth([(x-ww,y0-8),(x+ww*(f+.02),y0-8),(x+ww*(f+.10),q(.42)),(x+ww*(f-.06)+l(.55),q(.56)),(x+ww*(f+.0)+l(.7),q(.70)),(x-ww*.10+l(.9),q(.88)),(x-ww*.4,q(1.05)),(x-ww,q(.8))],8)),t[0],m)
        s.put(s.mask(smooth([(x+ww*.36,y0-8),(x+ww,y0-8),(x+ww,q(.9)),(x+ww*.1+l(1),q(1.08)),(x+ww*.10+l(.9),q(.86)),(x+ww*.24+l(.6),q(.64)),(x+ww*.22+l(.5),q(.48))],8)),t[2],m)
        for _ in range(2 if ww>15 else 1):
            v=r.uniform(.40,.70); u=r.uniform(-.34,.02); X_,Y_=x+ww*u+l(v),q(v); w_=ww*r.uniform(.16,.26); s.put(s.mask(smooth([(X_-w_*.6,Y_-.4),(X_,Y_-1.1),(X_+w_*.6,Y_+.2),(X_+w_*.1,Y_+1.0)],6)),t[1] if t[0]!='r1' else 'r0',m)
    def row(n,k,t,sh,wd):
        c=np.cumsum(r.uniform(.6,1.5,n)); c=(c-c[0]*.5-0)/c[-1]; wi=np.diff(np.concatenate([[0],c,[1]])); X_=[(q*2-1)*rx*.74+sh for q in np.clip(c+r.uniform(-.02,.02,n),.04,.96)]
        for i in sorted(range(n),key=lambda i:-abs(X_[i])):
            u=abs(X_[i])/rx; L=depth*k*max(.16,(1-u**1.6))*r.uniform(.74,1.12); lobe(X_[i],rx*2/n*r.uniform(1.25,1.7)*wd,L,t,-X_[i]*.13)
    n=max(3,int(rx/17)); row(n+1,1.0,('r1','r0','r0'),rx*.05,1.0); row(n,.80,('r3','r2','r1'),0,1.05); row(max(2,n-1),.46,('r4','r3','r2'),-rx*.03,.95)
    # the rock never shows past the grass above it, and its two sides lean in
    yy,xx=np.mgrid[0:h*Z,0:w*Z]; has=top.any(0); lowest=np.where(has,h*Z-1-np.argmax(top[::-1],0),10**6); lx,rx_=np.where(has)[0][[0,-1]]; dn=yy-(cy+h/2)*Z; LN=.42 if rx>45 else .16; kill=(yy<lowest[None]-3*Z)|(xx<lx+Z*3+np.maximum(0,dn)*LN)|(xx>rx_-Z*3-np.maximum(0,dn)*LN); s.a[kill&~top]=0
    # turf hanging over the edge in lobes, a darker line of it, then the meadow
    low=[q for q in T if q[1]>cy-ry*.25]; low.sort(key=lambda q:q[0]); s.put(s.mask(None,[(x,y+3.2,R) for x,y,R in scallop(low,4.4,r)])|s.mask([(x,y+2.6) for x,y in T]),'lip')
    s.put(top,'edge'); inn=s.mask(smooth(ring(.965,-1.1))); s.put(inn,'g1',top)
    for _ in range(max(3,int(rx/16))):   # broad patches of lighter and darker grass, edges scalloped like his sea
        a,q=r.uniform(0,6.28),r.uniform(.1,.75); x,y=np.cos(a)*rx*q,cy+np.sin(a)*ry*q; W_,H_=rx*r.uniform(.2,.42),ry*r.uniform(.14,.28); s.put(s.mask(smooth([(x+np.cos(b)*W_*r.uniform(.7,1.2),y+np.sin(b)*H_*r.uniform(.7,1.2)) for b in np.linspace(0,6.28,9)[:-1]])),r.choice(['g0','g2','g2']),inn)
    if path:
        pp=np.array([path[0]]+list(path)+[path[-1]],float); q=[]
        for a,b,c,d in zip(pp[:-3],pp[1:-2],pp[2:-1],pp[3:]): q+=[.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.linspace(0,1,40)]
        s.put(s.mask(None,[(x,cy+y,3.7+.5*np.sin(i*.21)) for i,(x,y) in enumerate(q)]),'path',inn)
    if clear: s.put(s.mask(smooth([(np.cos(a)*clear*1.06*r.uniform(.95,1.06),cy+np.sin(a)*clear*.98*r.uniform(.95,1.06)) for a in np.linspace(0,6.28,13)[:-1]])),'path',inn)
    # a stream over the lip: a flat ribbon that widens, breaks into strands and goes out in a puff of his cloud
    if fall:
        fx,L,ww=fall; ye=cy+ry*np.sqrt(max(0,1-(fx/rx)**2))*.95; sg=1 if fx<0 else -1; q=[(fx,ye),(fx+sg*1,ye-10),(fx+sg*7,ye-20),(fx+sg*9,ye-31)] if not clear else [(fx,ye),(fx-sg*2,ye-6),(fx-sg*8,ye-12),(fx-sg*15,ye-16)]
        s.put(s.mask(None,[(np.interp(t,[0,1,2,3],[p[0] for p in q]),np.interp(t,[0,1,2,3],[p[1] for p in q]),ww*(.36-.07*t)) for t in np.linspace(0,3,60)]),'w0',inn); s.put(s.mask(None,[(np.interp(t,[0,1,2,3],[p[0] for p in q])-1,np.interp(t,[0,1,2,3],[p[1] for p in q]),ww*(.14-.03*t)) for t in np.linspace(0,2.4,60)]),'w1',inn)
        hw=lambda v:ww*(.36+.26*v)+.7*np.sin(v*21+seed); Y_=np.linspace(0,1,26); LS=[(fx-hw(v),ye-3+L*v) for v in Y_]; RS=[(fx+hw(v),ye-3+L*v) for v in Y_]; m=s.mask(LS+RS[::-1]); s.put(m,'w1')
        for u0,u1,va,vb,c in((-.75,-.30,0,.62,'w2'),(-.12,.10,.10,.86,'w2'),(.34,.62,0,.50,'w0'),(-.62,-.44,.70,1,'w2'),(.42,.70,.62,1,'w2'),(.16,.28,.40,.95,'w0')):
            P=[(fx+hw(v)*(u0+(u1-u0)*(.5-.5*np.sin((v-va)/(vb-va)*np.pi)**.6)),ye-3+L*v) for v in np.linspace(va,vb,14)]+[(fx+hw(v)*(u1-(u1-u0)*(.5-.5*np.sin((v-va)/(vb-va)*np.pi)**.6)),ye-3+L*v) for v in np.linspace(vb,va,14)]; s.put(s.mask(P),c,m)
        yb=ye+L-4; D=[(fx+u*ww*1.0,yb+v*ww*.5,k*ww) for u,v,k in((-1.15,.35,.34),(-.62,-.05,.46),(0,-.35,.56),(.62,0,.48),(1.12,.4,.32),(0,.5,.5),(-.55,.55,.36),(.55,.55,.38))]
        m=s.mask(None,D); s.put(m,'w1'); s.put(s.mask(None,[(x-ww*.10,y-ww*.20,q) for x,y,q in D[:5]]),'w2',m); s.put(s.mask(None,[(x+ww*.05,y+ww*.34,q*.8) for x,y,q in D[5:]]),'w0',m)
    # his bushes: a few big clumps of round lobes in three flat greens, a flat shadow on the grass
    CL=[(x,cy+y,R) for x,y,R in trees]
    clumps=[]
    for x,y,R in sorted(CL,key=lambda t:t[1]):
        n=int(r.randint(6,9)); D=[(x+np.cos(a)*R*.62*r.uniform(.85,1.1),y+np.sin(a)*R*.44*r.uniform(.85,1.1),R*r.uniform(.40,.54)) for a in np.linspace(0,6.28,n+1)[:-1]+r.rand()*6]+[(x,y,R*.62)]; clumps.append((x,y,R,D))
    sh=np.zeros(s.a.shape,bool)
    for x,y,R,D in clumps: sh|=s.mask(None,[(a+R*.30,b+R*.42,c) for a,b,c in D])
    s.put(sh,'ts',top)
    for kind,(x,y,R,D) in enumerate(clumps):
        m=s.mask(None,D); s.put(m,'t0'); s.put(s.mask(None,[(a-R*.12,b-R*.17,c*.90) for a,b,c in D]),'t1',m)
        s.put(s.mask(None,[(x-R*.42,y-R*.42,R*.26),(x-R*.12,y-R*.55,R*.28),(x-R*.58,y-R*.14,R*.18)])|s.mask(None,[(x+R*.24,y-R*.02,R*.17),(x+R*.06,y-R*.08,R*.15)]),'t2',m)
    c=cv2.resize(s.c.astype(np.float32)*(s.a[...,None]>0),(w*2,h*2),interpolation=cv2.INTER_AREA); a=cv2.resize((s.a>0).astype(np.float32),(w*2,h*2),interpolation=cv2.INTER_AREA); c=c/np.maximum(a,.004)[...,None]
    g=np.random.RandomState(seed).rand(h*2//3+2,w*2//3+2).astype(np.float32); c+=(cv2.resize(g,(w*2,h*2))-.5)[...,None]*5
    q=np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
    for x,y,k in houses:   # the clan's own star-roofed houses, already in the game
        f,sc=(('tp',.62) if k>1.5 else ('hs',.62*k)); im=cv2.imread(f'/home/claude/cockpit-commander/tools/aether/painted/src/{f}_0.png',-1).astype(np.float32); im[...,:3]*=im[...,3:]/255; im=cv2.resize(im,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); H_,W_=im.shape[:2]; x0,y0=int((x+w/2)*2-W_/2),int((y+cy+h/2)*2-H_*.55)
        A=im[...,3]/255; M_=np.zeros(q.shape[:2],np.float32); M_[y0:y0+H_,x0:x0+W_]=A; S_=np.zeros_like(M_)
        for i in range(1,8): S_=np.maximum(S_,np.roll(np.roll(M_,int(i*2.2*k**.5),0),int(i*1.5*k**.5),1))
        g_=q.astype(np.float32); g_[...,:3]*=(1-.30*(S_>.5)*(q[...,3]>200))[...,None]; t=g_[y0:y0+H_,x0:x0+W_,:3]; t[:]=t*(1-A[...,None])+im[...,:3]; q=np.clip(g_,0,255).astype(np.uint8)
    cv2.imwrite(f'/tmp/isl_{name}.png',q); return q
ALL=dict(
 i0=dict(w=200,h=360,oy=-50,rx=74,ry=62,dp=1.45,seed=3,clear=40,trees=[(-50,-34,12),(-60,-16,11),(-36,-47,10),(48,-34,13),(61,-18,11),(42,42,11),(56,30,9),(-44,40,10)]),
 i1=dict(w=180,h=380,oy=-64,rx=66,ry=57,dp=1.6,seed=12,clear=39,fall=(34,130,13),trees=[(-46,-30,12),(-55,-13,10),(44,-32,11),(55,-18,10),(30,-44,9),(-40,34,11),(-52,22,8)]),
 i2=dict(w=280,h=420,oy=-64,rx=112,ry=70,dp=1.35,seed=21,fall=(-34,160,15),path=[(-62,-6),(-34,4),(-2,18),(30,10),(60,2)],houses=[(-64,-8,1.35),(4,26,1.0),(66,0,1.1)],
  trees=[(-92,-18,13),(-80,-32,14),(-60,-44,15),(-36,-50,15),(-14,-44,13),(-26,-34,11),(20,-48,14),(42,-46,16),(64,-36,14),(82,-24,12),(50,-30,11),(94,2,10),(96,18,9),(50,42,14),(70,34,12),(34,50,10),(-88,22,12),(-74,36,11)]),
 i3=dict(w=280,h=520,oy=-73,rx=114,ry=100,dp=1.3,seed=33,fall=(-52,200,17),path=[(-66,38),(-40,46),(-8,48),(12,30),(12,0)],houses=[(12,-14,1.9),(-70,34,1.05),(-60,-42,1.1),(74,48,1.05)],
  trees=[(-98,-26,12),(-90,-44,13),(-38,-78,15),(-14,-86,14),(12,-82,16),(38,-76,16),(62,-62,15),(82,-46,15),(94,-28,13),(74,-30,12),(102,-6,11),(-22,-66,12),(26,-62,12),(-100,2,11),(-94,16,10),(-30,-26,11),(-44,-12,12),(-28,-6,10),(38,72,15),(58,78,12),(16,82,12),(24,62,11),(98,24,11),(90,66,9)]),
 i4=dict(w=120,h=220,oy=-37,rx=42,ry=31,dp=1.7,seed=41,trees=[(-20,-8,11),(-6,-17,12),(10,-14,10),(-10,-4,9),(24,6,8)]),
 i5=dict(w=80,h=200,oy=-41,rx=24,ry=22,dp=2.1,seed=47,trees=[(-6,-8,9),(5,-3,8)]),
 i6=dict(w=220,h=300,oy=-46,rx=90,ry=52,dp=1.35,seed=53,path=[(-34,10),(-6,20),(26,14),(58,2)],houses=[(-38,4,1.15)],
  trees=[(-70,-10,12),(-60,-24,12),(-12,-36,14),(10,-38,15),(32,-30,13),(18,-24,11),(66,-14,11),(78,-2,9),(42,32,12),(24,38,10),(-58,30,10)]))
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): isle(k,**ALL[k])
