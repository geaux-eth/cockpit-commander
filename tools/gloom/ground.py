"""Gloomwater's land and water (mission 6), painted the way GEAUX's own sea and clouds are (his note of Dec 31): flat shapes, clean edges, two or three tones each, light from the upper left, flat shadows, no outline, no blur.
Everything is measured in game px at the one scale (3.76 px a meter): a dead tree is 11 m across, a mossy tree 7, a walkway 2.4 wide. 800 x 2240 = 400 x 1120 in the game, and it loops on itself.
What's here is what the map shows at Gloomwater: black water in a drowned wood, moss, dead trees, lily pads, walkways on posts, fog lying low."""
import numpy as np, cv2, sys
R='/home/claude/cockpit-commander/art/'; GW,GH=400,1120; Z=6; W,H=GW*Z,GH*Z
WET={'w0','w1','w2','w3','s1','s2','gl','rip','#27304f','#2f3a59','#232a48'}   # tones that lie in or on the water
rgb=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.uint8)
C=dict(w0='#333a5c',w1='#3d466d',w2='#48537d',w3='#56628d',gl='#cfc8dc',s1='#4d6480',s2='#617a8c',mud='#6d6059',mud2='#85766a',g0='#3f4c42',g1='#4d5b47',g2='#5e6c4b',g3='#707c50',
       d0='#2c2438',d1='#5a4a62',d2='#8b778c',t0='#26352f',t1='#364a3d',t2='#4b5f45',t3='#647550',p0='#4f7058',p1='#6d8f66',fl='#d9b9d6',b0='#54443f',b1='#7b6352',b2='#a08668',fog='#8f92bd',rd='#7f8a58',rip='#6f7ba6',st='#77728a',st2='#9a94a6')
def noise(cx,cy,seed,octs=3):
    h,w=H//4,W//4; out=0;k=1;t=0
    for o in range(octs):
        gy,gx=max(2,round(GH/cy*2**o)),max(2,round(GW/cx*2**o)); g=np.random.RandomState(seed*13+o).rand(gy,gx).astype(np.float32); g=np.pad(g,2,'wrap'); b=cv2.resize(g,(round((gx+4)*w/gx),round((gy+4)*h/gy)),interpolation=cv2.INTER_CUBIC); y0,x0=round(2*h/gy),round(2*w/gx); out=out+b[y0:y0+h,x0:x0+w]*k;t+=k;k*=.45
    return cv2.resize(np.pad(out/t,((2,2),(0,0)),'wrap'),(W,H+16),interpolation=cv2.INTER_CUBIC)[8:-8]
class P:
    def __init__(s): s.im=np.zeros((H,W,3),np.uint8); s.im[:]=rgb(C['w0']); s.top=s.new()   # top = everything standing above the water: what DOOMTOOTH swims behind
    def new(s): return np.zeros((H,W),np.uint8)
    def poly(s,m,pts,v=1):
        q=np.array(pts,float)*Z
        for oy in(-H,0,H):
            if q[:,1].min()+oy<H and q[:,1].max()+oy>0: cv2.fillPoly(m,[np.round(q+[0,oy]).astype(np.int32)],v)
    def disc(s,m,x,y,r,v=1):
        for oy in(-GH,0,GH):
            if -r<y+oy<GH+r: cv2.circle(m,(round(x*Z),round((y+oy)*Z)),max(1,round(r*Z)),v,-1)
    def put(s,m,c,clip=None,al=1.):
        m=m>0
        if clip is not None: m=m&(clip>0)
        if c not in WET: s.top[m]=1
        c=rgb(C.get(c,c)); s.im[m]=c if al>=1 else (s.im[m]*(1-al)+c*al).astype(np.uint8)
def smooth(pts,n=10):
    Q=np.array(pts,float);N=len(Q);o=[]
    for i in range(N):
        a,b,c,d=Q[i-1],Q[i],Q[(i+1)%N],Q[(i+2)%N]
        for t in np.linspace(0,1,n,endpoint=False): o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return o
def shift(m,dx,dy): m=np.roll(m,round(dy*Z),0); d=round(dx*Z); return np.hstack([np.repeat(m[:,:1],d,1),m[:,:-d]]) if d>0 else m
def grow(m,r): k=max(3,int(r*Z)|1); q=np.pad(m,((k,k),(0,0)),'wrap'); d=cv2.distanceTransform((q==0).astype(np.uint8),cv2.DIST_L2,5); return (d<r*Z)[k:-k].astype(np.uint8)
def shrink(m,r): k=max(3,int(r*Z)|1); q=np.pad(m,((k,k),(k,k)),mode='wrap'); q[:,:k]=q[:,k:k+1]; q[:,-k:]=q[:,-k-1:-k]; d=cv2.distanceTransform((q>0).astype(np.uint8),cv2.DIST_L2,5); return (d>r*Z)[k:-k,k:-k].astype(np.uint8)
def limb(s,r,m,li,x,y,a,L,w,dep):   # one bare branch: it bends, thins and forks
    n=5; px,py=x,y; A=[];B=[]
    for i in range(n+1):
        t=i/n; ww=w*(1-.62*t)/2; A.append((px+np.sin(a)*ww,py-np.cos(a)*ww)); B.append((px-np.sin(a)*ww,py+np.cos(a)*ww))
        if i<n: a+=r.uniform(-.22,.22); px+=np.cos(a)*L/n; py+=np.sin(a)*L/n
        if dep and i in(2,3) and r.rand()<.8: limb(s,r,m,li,px,py,a+r.choice([-1,1])*r.uniform(.5,1.0),L*r.uniform(.42,.6),w*.5,dep-1)
    if dep==0: A[-1]=B[-1]=((A[-1][0]+B[-1][0])/2,(A[-1][1]+B[-1][1])/2)
    s.poly(m,A+B[::-1]); s.poly(li,[((p[0]*.8+q[0]*.2)-w*.05,(p[1]*.8+q[1]*.2)-w*.05) for p,q in zip(A,B)]+[((p[0]*.45+q[0]*.55)-w*.05,(p[1]*.45+q[1]*.55)-w*.05) for p,q in zip(A,B)][::-1]) if w>1.0 else None
    if dep: limb(s,r,m,li,px,py,a+r.uniform(.25,.6),L*.5,w*.42,dep-1); limb(s,r,m,li,px,py,a-r.uniform(.25,.6),L*.55,w*.42,dep-1)
def dead(s,r,x,y,R):
    m,li=s.new(),s.new(); n=r.randint(5,8); a0=r.rand()*6
    for i in range(n): limb(s,r,m,li,x,y,a0+i/n*6.283+r.uniform(-.25,.25),R*r.uniform(.5,.72),R*.15,2)
    s.disc(m,x,y,R*.15); return m,li
def paint(o,seed,name=None):
    """o: land = [(x,y,rx,ry)...] blobs; dead, moss = trees; walk = lines of planks; pads = lily pads; fog = low banks"""
    s=P(); r=np.random.RandomState(seed)
    n=noise(170,56,seed+1); s.put(n>.52,'w1'); s.put(n>.60,'w2'); n2=noise(120,34,seed+2); s.put((n2>.66),'w3')
    land=s.new()
    for x,y,rx,ry in o['land']:
        k=11; p=r.rand(3)*6.28; s.poly(land,smooth([(x+np.cos(a)*rx*(1+.16*np.sin(2*a+p[0])+.12*np.sin(3*a+p[1])+.06*np.sin(5*a+p[2])),y+np.sin(a)*ry*(1+.16*np.sin(2*a+p[0])+.12*np.sin(3*a+p[1])+.06*np.sin(5*a+p[2]))) for a in np.linspace(0,6.283,k*2+1)[:-1]]))
    s.put(grow(land,13+0),'s1',al=.55); s.put(grow(land,6),'s2',al=.6)   # shallows, two flat rings like his islands'
    # moonlight on the water: little spindles in loose rows, his own way of drawing it
    for _ in range(o.get('glint',26)):
        cx,cy=r.uniform(20,380),r.uniform(0,GH); g=s.new()
        for _ in range(r.randint(5,11)): x,y,L=cx+r.normal(0,17),cy+r.normal(0,8),r.uniform(2.5,7.5); s.poly(g,[(x-L,y),(x-L*.2,y-.75),(x+L,y+.1),(x+L*.1,y+.8)])
        s.put(g,'gl',(1-grow(land,14)),.62)
    s.put(land,'mud'); inn=shrink(land,2.6); s.put(shrink(land,1.1),'mud2'); s.put(inn,'g1')
    n=noise(70,60,seed+5); s.put(n>.60,'g2',inn); s.put(n<.41,'g0',inn); s.put(noise(38,30,seed+6)>.68,'g3',inn)
    for x,y,rx,ry in o.get('pool',[]):
        m=s.new(); s.poly(m,smooth([(x+np.cos(a)*rx*r.uniform(.8,1.15),y+np.sin(a)*ry*r.uniform(.8,1.15)) for a in np.linspace(0,6.283,9)[:-1]])); s.put(grow(m,2),'mud'); s.put(m,'w1'); s.put(shrink(m,3),'w2')
    # reeds where the land meets the water
    e=(grow(land,4)>0)&(shrink(land,3)==0); ys,xs=np.where(e[::24,::24]); q=s.new(); qs=s.new()
    for i in r.permutation(len(xs))[:o.get('reeds',150)]:
        x,y=xs[i]*24/Z,ys[i]*24/Z
        for k in range(r.randint(3,6)): a=-1.57+r.uniform(-.75,.75); L=r.uniform(3.5,7); b=(x+r.uniform(-2.5,2.5),y); s.poly(q,[(b[0]-.6,b[1]),(b[0]+.6,b[1]),(b[0]+np.cos(a)*L,b[1]+np.sin(a)*L)])
    s.put(shift(q,1.6,2.2),'g0'); s.put(q,'rd')
    for x,y,k in o.get('pads',[]):   # lily pads: a notch in each, a pale flower here and there
        for _ in range(k):
            a,b=x+r.normal(0,11),y+r.normal(0,8); R_=r.uniform(2.2,4.6); t=r.rand()*6.28; m=s.new(); s.poly(m,[(a,b)]+[(a+np.cos(t+u)*R_,b+np.sin(t+u)*R_*.86) for u in np.linspace(.35,5.93,18)]); 
            if (m&land).any(): continue
            s.put(shift(m,1.0,1.4),'w0'); s.put(m,'p0'); m2=s.new(); s.poly(m2,[(a,b)]+[(a-R_*.1+np.cos(t+u)*R_*.72,b-R_*.12+np.sin(t+u)*R_*.62) for u in np.linspace(.6,5.7,16)]); s.put(m2,'p1',m)
            if r.rand()<.16: f=s.new(); [s.disc(f,a+np.cos(v)*1.0,b+np.sin(v)*1.0,.85) for v in np.linspace(0,6.28,6)[:-1]]; s.put(f,'fl')
    for L in o.get('walk',[]):   # walkways on posts
        L=np.array(L,float); d=np.hypot(*(L[1:]-L[:-1]).T); T=np.concatenate([[0],np.cumsum(d)]); n=int(T[-1]/3.4); f=lambda t:(np.interp(t,T,L[:,0]),np.interp(t,T,L[:,1])); pl,pd,ps=s.new(),s.new(),s.new()
        for i in range(n):
            t=(i+.5)/n*T[-1]; a,b=f(t-1),f(t+1); an=np.arctan2(b[1]-a[1],b[0]-a[0])+r.uniform(-.06,.06); x,y=f(t); w=4.5*r.uniform(.88,1.1); ux,uy=np.cos(an)*1.35,np.sin(an)*1.35; vx,vy=-np.sin(an)*w,np.cos(an)*w
            if r.rand()<.05: continue
            Q=[(x-ux-vx,y-uy-vy),(x+ux-vx,y+uy-vy),(x+ux+vx,y+uy+vy),(x-ux+vx,y-uy+vy)]; s.poly(pl,Q); s.poly(pd,[(x-ux*.2-vx,y-uy*.2-vy),(x+ux-vx,y+uy-vy),(x+ux+vx,y+uy+vy),(x-ux*.2+vx,y-uy*.2+vy)]) if r.rand()<.5 else None
            if i%5==0: s.disc(ps,x-vx*1.05,y-vy*1.05,1.1); s.disc(ps,x+vx*1.05,y+vy*1.05,1.1)
        s.put(shift(pl,3,4.5),'#2f3a59',al=.6); s.put(grow(pl,.45),'b0'); s.put(pl,'b1'); s.put(pd,'b2'); s.put(ps,'b0')
    for x,y,q in o['dead']+[(x,y,14) for x,y in o.get('stump',[])]:
        if land[int(y%GH*Z),int(min(max(x,0),GW-1)*Z)]: continue
        rp=s.new()
        for k,wd in((.30,.55),(.46,.4)):
            a0=r.rand()*6.28; pts=lambda e,m:[(x+np.cos(a)*(q*k+e),y+np.sin(a)*(q*k+e)*.72) for a in np.linspace(a0,a0+m,26)]
            for off,mm in((0,2.3),(3.3,1.7)): a0=a0+off; s.poly(rp,pts(0,mm)+pts(wd*1.5,mm)[::-1])
        s.put(rp,'rip')
    for x,y in o.get('stump',[]): m=s.new(); s.poly(m,smooth([(x+np.cos(a)*4.2*r.uniform(.8,1.25),y+np.sin(a)*3.6*r.uniform(.8,1.25)) for a in np.linspace(0,6.283,9)[:-1]])); s.put(shift(m,2,3),'#232a48'); s.put(m,'d1'); q=s.new(); s.disc(q,x-.4,y-.5,2.5); s.put(q,'d2',m); q=s.new(); s.disc(q,x-.4,y-.5,1.1); s.put(q,'d1',m)
    for x,y,a,L in o.get('log',[]):   # fallen trunks, half under
        ux,uy=np.cos(a),np.sin(a); w=3.1; m=s.new(); s.poly(m,[(x-ux*L-uy*w,y-uy*L+ux*w),(x+ux*L-uy*w*.7,y+uy*L+ux*w*.7),(x+ux*L+uy*w*.7,y+uy*L-ux*w*.7),(x-ux*L+uy*w,y-uy*L-ux*w)]); s.disc(m,x-ux*L,y-uy*L,w); q=s.new()
        for t in(-.3,.35): b=a+(1 if t<0 else -1)*1.0; s.poly(m,[(x+ux*L*t-ux*1.4,y+uy*L*t-uy*1.4),(x+ux*L*t+ux*1.4,y+uy*L*t+uy*1.4),(x+ux*L*t+np.cos(b)*9,y+uy*L*t+np.sin(b)*9)])
        s.put(shift(m,2,3),'#232a48'); s.put(m,'d1'); s.poly(q,[(x-ux*L+uy*w*.8,y-uy*L-ux*w*.8),(x+ux*L+uy*w*.55,y+uy*L-ux*w*.55),(x+ux*L+uy*w*.05,y+uy*L-ux*w*.05),(x-ux*L+uy*w*.1,y-uy*L-ux*w*.1)]); s.put(q,'d2',m)
    for x,y,k in o.get('stone',[]):   # the leaning marked stones from the map
        m=s.new(); s.poly(m,smooth([(x-3.2*k,y+3.5*k),(x-3.4*k,y-3*k),(x-1.2*k,y-6.2*k),(x+2.2*k,y-5.4*k),(x+3.4*k,y-1*k),(x+3.1*k,y+3.7*k)],6)); s.put(shift(m,2.6,3.6),'g0' if land[int(y%GH*Z),int(x*Z)] else '#232a48'); s.put(m,'st'); q=s.new(); s.poly(q,[(x-4*k,y+4*k),(x-4*k,y-7*k),(x+.6*k,y-7*k),(x-.8*k,y+4*k)]); s.put(q,'st2',m)
    # trees: every shadow first, one flat tone, then the mossy ones, then the bare ones over them
    M=[(x,y,q,[(x+np.cos(a)*q*.62*r.uniform(.85,1.12),y+np.sin(a)*q*.54*r.uniform(.85,1.12),q*r.uniform(.38,.52)) for a in np.linspace(0,6.28,r.randint(7,10))[:-1]+r.rand()*6]+[(x,y,q*.6)]) for x,y,q in sorted(o['moss'],key=lambda t:t[1])]
    DD=[dead(s,r,*t) for t in o['dead']]; sh=s.new()
    for x,y,q,D in M: [s.disc(sh,a+q*.32,b+q*.46,c) for a,b,c in D]
    for m,_ in DD: sh|=shift(m,7,10)
    s.put(sh,'#27304f',al=.42)
    for x,y,q,D in M:
        m=s.new(); [s.disc(m,*d) for d in D]; s.put(m,'t0'); a=s.new(); [s.disc(a,x1-q*.10,y1-q*.15,c*.90) for x1,y1,c in D]; s.put(a,'t1',m); b=s.new(); [s.disc(b,x+u*q,y+v*q,k*q) for u,v,k in((-.44,-.40,.25),(-.12,-.52,.28),(-.58,-.10,.18),(.22,-.05,.17),(.04,-.10,.15))]; s.put(b,'t2',m); c=s.new(); [s.disc(c,x+u*q,y+v*q,k*q) for u,v,k in((-.40,-.46,.13),(-.10,-.60,.14))]; s.put(c,'t3',m)
        h=s.new()   # moss hanging off its lower side
        for a_ in np.linspace(.5,2.6,6): u,v=x+np.cos(a_)*q*.86,y+np.sin(a_)*q*.80; L=q*r.uniform(.22,.42); s.poly(h,[(u-q*.09,v),(u+q*.09,v),(u+q*.02,v+L)])
        s.put(h,'t1')
    for m,li in DD: s.put(grow(m,.35),'d0'); s.put(m,'d1'); s.put(li,'d2',m)
    # fog lying low: GEAUX's own long clouds, one flat pale tone, so thin that everything still reads through it
    if o.get('fog'):
        fg=np.zeros((GH*2,GW*2),np.float32)
        for i,x,y,z,fl in o['fog']:
            k=cv2.imread(R+f'sky/k{i:02d}.png',-1)[...,3].astype(np.float32)/255; k=k[:,::-1] if fl else k; k=cv2.resize(k,None,fx=z,fy=z*.8); h,w=k.shape; x0,y0=int(x*2-w/2),int(y*2-h/2)
            for oy in(-GH*2,0,GH*2):
                a,b=max(0,y0+oy),min(GH*2,y0+oy+h); c,d=max(0,x0),min(GW*2,x0+w)
                if a<b and c<d: fg[a:b,c:d]=np.maximum(fg[a:b,c:d],k[a-y0-oy:b-y0-oy,c-x0:d-x0])
    im=cv2.resize(s.im,(GW*2,GH*2),interpolation=cv2.INTER_AREA).astype(np.float32)
    if o.get('fog'): im=im*(1-.30*fg[...,None])+rgb(C['fog']).astype(np.float32)*.30*fg[...,None]
    g=np.random.RandomState(9).rand(GH*2//3+2,GW*2//3+2).astype(np.float32); im+=(cv2.resize(g,(GW*2,GH*2))-.5)[...,None]*5
    im=np.clip(im,0,255).astype(np.uint8)
    if name: cv2.imwrite(f'/home/claude/cockpit-commander/tools/gloom/src/{name}_top.png',cv2.resize(s.top*255,(GW*2,GH*2),interpolation=cv2.INTER_AREA))
    if name: cv2.imwrite(R+f'grounds/{name}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,84])
    return im
GW0=dict(land=[(14,110,86,92),(392,240,74,118),(30,470,100,76),(214,640,62,40),(398,712,84,112),(4,868,70,112),(306,985,98,58),(196,300,30,20),(150,770,34,22)],pool=[(24,128,20,12),(384,268,17,24),(20,862,18,24)],reeds=260,
  walk=[[(86,150),(160,196),(232,214),(324,222)],[(130,478),(196,536),(206,612)],[(262,654),(306,676),(330,690)]],pads=[(150,96,12),(268,330,14),(120,350,10),(296,566,12),(120,690,14),(196,860,12),(330,836,8),(150,1010,12),(250,60,9)],
  stump=[(230,120),(150,236),(318,430),(92,610),(252,742),(120,930),(180,1060)],log=[(222,420,.5,17),(300,130,-.4,14),(104,820,.2,16),(214,924,-.7,13)],stone=[(52,64,1.),(66,72,.8),(352,176,1.),(236,652,.9),(60,512,.95),(326,960,1.1),(312,966,.8)],
  dead=[(30,60,42),(76,176,32),(374,176,44),(346,316,34),(14,444,42),(98,508,34),(196,640,30),(382,650,44),(376,790,38),(14,806,40),(46,930,40),(270,990,34),(362,968,42),(196,300,26),(150,770,28),
   (196,30,36),(300,400,30),(176,150,24),(244,500,34),(60,300,26),(300,880,32),(176,980,28),(40,660,30),(256,800,24),(140,560,20),(230,1090,26)],
  moss=[(10,120,17),(42,206,15),(6,190,13),(64,112,13),(386,300,17),(362,254,13),(398,356,15),(62,452,16),(18,508,17),(118,470,12),(48,532,13),(226,628,14),(238,650,11),(398,712,18),(364,730,14),(388,606,13),(6,860,16),(34,880,13),(14,966,14),(312,1010,16),(338,1004,14),(250,1010,13),(390,1000,14),(300,956,11),(372,214,11),(28,30,13)],
  fog=[(11,110,300,1.5,0),(13,300,120,1.5,1),(12,230,520,1.6,1),(13,120,770,1.7,0),(11,300,850,1.5,0),(13,150,1060,1.6,1),(12,330,620,1.3,0),(11,60,420,1.3,1)])
# the black lake in the middle of the wood, where DOOMTOOTH lives: open water, the wood only at its edges
GW1=dict(land=[(-8,150,40,120),(408,90,36,100),(410,560,40,130),(-10,690,42,120),(406,1010,38,90)],reeds=170,glint=44,walk=[],pads=[(60,300,10),(344,250,9),(352,760,11),(56,860,10),(60,1040,8),(340,380,7)],
  stump=[(70,420),(330,460),(66,560),(338,850),(84,980)],log=[(62,500,1.2,13),(340,660,-1.0,14)],stone=[(16,110,1.),(20,640,1.),(384,590,.9)],
  dead=[(10,60,38),(16,210,40),(392,60,38),(386,170,34),(388,500,40),(384,630,38),(12,640,42),(14,780,36),(390,980,38),(388,1070,32),(46,360,30),(362,330,28),(50,930,30),(360,820,30),(40,480,24),(364,430,22)],
  moss=[(8,130,16),(4,250,13),(396,120,14),(394,540,16),(6,700,16),(8,740,12),(396,1020,14),(396,590,12)],
  fog=[(11,110,240,1.6,0),(13,290,60,1.5,1),(12,220,480,1.7,1),(13,130,730,1.8,0),(11,290,900,1.6,0),(12,90,1060,1.5,1)])
if __name__=='__main__':
    for n,o,sd in(('gw0',GW0,6),('gw1',GW1,11)):
        if sys.argv[1:] and n not in sys.argv[1:]: continue
        im=paint(o,sd,n); cv2.imwrite(f'/tmp/{n}.jpg',np.hstack([im[:1120],im[1120:]]))
