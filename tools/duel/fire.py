# BLAZING WINGS designs: painted fire that really changes shape (GEAUX, Dec 28: "the flame truly needs to flicker because the shape varies, not because it waves").
# The fire is a heat map: rising noise eats into it, so tongues split, reach up, pinch off and vanish. Flat colours and an ink line, new drawing every 2nd frame.
import sys,asyncio,base64,os,json,cv2,numpy as np; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *
W,H,UW,CY=1200,960,6.0,.62; PX=W/UW; OUT='/home/claude/w3/fire/'; os.makedirs(OUT,exist_ok=True); N=72
Y,X=np.mgrid[0:H,0:W].astype(np.float32); X=(X-W/2)/PX; Y=CY-(Y-H/2)/PX          # the models' own units, y up
rng=np.random.default_rng(4); TILE=512
def tile(n,seed):   # smooth noise that repeats every n cells both ways, about 0..1
    g=np.random.default_rng(seed).random((n,n)).astype(np.float32); g=np.tile(g,(3,3)); k=TILE//n; g=cv2.resize(g,(3*n*k,3*n*k),interpolation=cv2.INTER_CUBIC); a=g[n*k:2*n*k,n*k:2*n*k]; a=(a-a.min())/(a.max()-a.min()); return a
T1,T2=[tile(8,s) for s in range(20)],[tile(8,s+50) for s in range(20)]
def noise(t,u,v):   # u,v in cells (8 = one repeat)
    k=t.shape[0]/8; return cv2.remap(t,np.mod(u*k,t.shape[1]).astype(np.float32),np.mod(v*k,t.shape[0]).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def tongue(x,y,L,w,q,seed,sp=2,cell=1.5,base=.16,sway=.32,eat=1.15):
    """heat of one flame: rises along +y from 0 to L, half as wide as w at its widest; q = 0..1 through the loop"""
    u=y/L; f=8.0*q
    a=noise(T1[seed%20],x*cell/w*.55+3.1*seed,y*cell/w*.5-f*sp+1.7*seed)-.5; b=noise(T2[seed%20],x*cell/w*1.15+5.3*seed,y*cell/w*.95-f*(sp+1))-.5
    tall=.86+.34*noise(T1[(seed+7)%20],np.full_like(x[:1,:1],seed*.9),np.full_like(x[:1,:1],8*q))[0,0]; u=u/tall
    cx=(a*1.5+b*.5)*sway*w*3*np.clip(u,0,1.3)**.9
    hw=w*np.where(u<base,np.sqrt(np.clip(1-((base-u)/base)**2,0,1)),np.clip((1.12-u)/(1.12-base),0,1)**.85)
    h=1-np.abs(x-cx)/np.maximum(hw,1e-3); h=np.where((u<0)|(hw<=1e-3),-1,h)
    return h-eat*np.clip(u-.12,0,1.2)*(noise(T2[(seed+3)%20],x*cell/w*.8+9*seed,y*cell/w*.62-f*sp)*.95-.12)-.0*u, u
C=[('#c8321b',0),('#ee7f1f',.30),('#ffcb3d',.56),('#fff3c0',.80)]
rgb=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)
def paint(heat,up,ink=.021,small=260):
    """heat -> an inked, flat-coloured flame. up = 0..1 along the flame, so the bright inside stays low"""
    m=(heat>0).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(m)
    for i in range(1,n):
        if st[i,4]<small: m[l==i]=0
    d=cv2.distanceTransform(1-m,cv2.DIST_L2,5); di=cv2.distanceTransform(m,cv2.DIST_L2,5); t=ink*PX; sd=d-di      # outside +
    A=np.clip(t-sd+.5,0,1); o=np.zeros((H,W,4),np.float32); o[...,:3]=rgb('#1d120d'); o[...,3]=A
    for k,(c,th) in enumerate(C):
        if k==0: q=np.clip(-sd+.5,0,1)
        else:
            e=cv2.GaussianBlur((heat-th-.26*up*(1+.25*k))*(m>0)-(m==0),(0,0),2.2); mm=((e>0)&(di>t*(.9+.5*k))).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(mm)
            for i in range(1,n):
                if st[i,4]<120: mm[l==i]=0
            q=cv2.GaussianBlur(mm.astype(np.float32),(0,0),2.4); q=np.clip((q-.5)*4+.5,0,1)
        o[...,:3]=o[...,:3]*(1-q[...,None])+rgb(c)*q[...,None]
    return o
def over(b,a): al=a[...,3:]; return np.dstack([a[...,:3]*al+b[...,:3]*(1-al), np.maximum(b[...,3:],0)+(1-np.maximum(b[...,3:],0))*al]) if 0 else np.concatenate([(a[...,:3]*al+b[...,:3]*b[...,3:]*(1-al))/np.maximum(al+b[...,3:]*(1-al),1e-4), al+b[...,3:]*(1-al)],2)
def rot(x,y,a): c,s=np.cos(a),np.sin(a); return x*c+y*s,-x*s+y*c
D=np.pi/180
def fireA(q):   # GEAUX's own: a flame living in the middle
    best=None
    for (x0,y0,L,w,sd,le) in [(0,-.63,2.2,.45,1,0),(-.23,-.54,1.35,.25,4,9),(.24,-.54,1.5,.26,9,-8)]:
        x,y=rot(X-x0,Y-y0,le*D); h,u=tongue(x,y,L,w,q,sd,sp=2); best=(h,u) if best is None else (np.maximum(best[0],h),np.where(h>best[0],u,best[1]))
    return paint(*best)
def fireB(q):   # the feathers are fire (worked out a little wide, so no tip runs off the picture)
    best=None; XX,YY=X*1.13,(Y-.1)*1.13+.1
    for i,(a,L,w) in enumerate([(20,2.5,.30),(9,2.36,.29),(-2,2.05,.27),(-14,1.62,.25),(-28,1.2,.23)]):
        for s in(-1,1):
            xx=s*XX; x0,y0=.18,.12-.09*i; bend=.07*np.clip(xx-x0,0,3)**2*(1 if i<4 else .6); x,y=rot(xx-x0,YY-y0-bend,(a-90)*D); h,u=tongue(x,y,L,w,q,2*i+(s>0)+3,sp=2,cell=1.05,base=.2,sway=.17,eat=.8); h=h+.02*(5-i)
            best=(h,u) if best is None else (np.maximum(best[0],h),np.where(h>best[0],u,best[1]))
    return paint(*best)
def fireC(q):   # a ring of fire: the loop. The tips trail back, so it turns CLOCKWISE (GEAUX, Dec 28): two turns a loop, a new drawing every frame
    R=.98; r=np.hypot(X,Y); th=np.arctan2(Y,X); f=8*q; k=8/(2*np.pi)
    sw=1.5*np.clip(r-R,0,2)-q*2*np.pi*2; a=noise(T1[2],(th-sw)*k*2,r*2.0-f*1); b=noise(T2[5],(th-sw)*k*4+2,r*2.6-f*1); c=noise(T1[8],(th-sw)*k*1,np.full_like(r,.0)+f)
    lift=.5+.5*np.clip(Y/np.maximum(r,.01),-1,1); L=(.38+.55*lift)*(.5+1.05*a*(.6+.8*c)); u=(r-(R-.13))/(L+.13); h=1.12-1.12*np.clip(u,0,None)**1.15-1.15*np.clip(u,0,1)*(b-.3); h=np.where(r<R-.13,1-(R-.13-r)/.045*1.2,h); return paint(h,np.clip(u,0,1)*.35)
def fireD(q,ang):   # fire thrown off a turning propeller
    r=np.hypot(X,Y); th=np.arctan2(Y,X); best=None; f=8*q
    for i in range(3):
        ph=np.mod(th-(ang+90+120*i)*D,2*np.pi); arc=ph*np.maximum(r,.3); mid=1.0; LL=2.15; u=arc/LL   # behind the blade, going against its turn
        a=noise(T1[6],r*2.3+1.3*0,arc*1.5-f*3); b=noise(T2[7],r*3.6,arc*2.2-f*4); hw=.42*np.clip(1-u,0,1)**.75*(1+.2*(a-.5)); c=mid+.16*u+.34*(a-.5)*u; h=1-np.abs(r-c)/np.maximum(hw,1e-3)-1.0*u*(b*.95-.1); h=np.where(u<1,h,-1)
        best=(h,u) if best is None else (np.maximum(best[0],h),np.where(h>best[0],u,best[1]))
    return paint(*best)
def shift(im,dx,dy,k=1,a=0): M=cv2.getRotationMatrix2D((W/2,H/2),a,k); M[:,2]+=(dx*PX,-dy*PX); p=im.copy(); p[...,:3]*=p[...,3:]; p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA if k<1 else cv2.INTER_LINEAR); p[...,:3]/=np.maximum(p[...,3:],1e-4); return p
async def shots(L):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000); R=[]
        for j in L:
            d=await g.evaluate('a=>flat(...a)',j); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1).astype(np.float32); a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA); a[...,3]/=255; R.append(a)
        await b.close(); return R
def go(which,frames):
    V=[W,H,UW,CY]; J=[['pin',k,*V] for k in 'abcd']+[['prop',0,*V]]+[['gf',0,W,H,UW*1.0,CY,-30,20,s*24] for s in range(5)]; S=asyncio.run(shots(J)); base=dict(zip('abcd',S[:4])); prop=S[4]; gf=S[5:]; E=np.zeros((H,W,4),np.float32); res={}
    # the propeller art is drawn round its own middle, so it can be turned in place
    pc=shift(prop,0,-0,1); midy=(CY)
    def turn(im,a,k=1): M=cv2.getRotationMatrix2D((W/2,H/2+CY*PX),a,k); p=im.copy(); p[...,:3]*=p[...,3:]; p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_LINEAR); p[...,:3]/=np.maximum(p[...,3:],1e-4); return p
    for k in which:
        F=[]
        for n in frames:
            q=(n-n%2)/N
            if k=='a': o=over(base['a'],fireA(q))
            if k=='b': o=over(fireB(q),base['b'])
            if k=='c':
                f=fireC(n/N); o=over(f,base['c']); fl=gf[(n*2)%5]; b=.03*np.sin(2*np.pi*n/N*2); s=shift(fl,.02,.02+b,.42,2*np.sin(2*np.pi*n/N)); M=cv2.getRotationMatrix2D((W/2,H/2+CY*PX),1.5*np.sin(2*np.pi*n/N),.52); M[1,2]+=-b*PX; p=fl.copy(); p[...,:3]*=p[...,3:]; p=cv2.warpAffine(p,M,(W,H),flags=cv2.INTER_AREA); p[...,:3]/=np.maximum(p[...,3:],1e-4); o=over(o,p)
            if k=='d': ang=-120*10*n/N; o=over(over(base['d'],fireD(q,ang)),turn(prop,ang,.9))
            if k=='c': o=shift(o,0,.1,.92)
            o=np.concatenate([np.clip(o[...,:3],0,255),np.clip(o[...,3:],0,1)*255],2); F.append(o)
        res[k]=F
    return res
def small(o,w): p=o.copy(); p[...,:3]*=p[...,3:]/255; h=round(H*w/W); p=cv2.resize(p,(w,h),interpolation=cv2.INTER_AREA); p[...,:3]/=np.maximum(p[...,3:]/255,1e-3); return np.clip(p,0,255).astype(np.uint8)
if __name__=='__main__':
    from PIL import Image
    look=sys.argv[1]=='look'; which=sys.argv[2] if len(sys.argv)>2 else 'abcd'; fr=[0,8,16,24,32] if look else range(N); R=go(which,fr)
    if look:
        w=480; S=Image.new('RGB',(len(fr)*(w+6),len(which)*(round(H*w/W)+6)),'#efdcb4')
        for j,k in enumerate(which):
            for i,o in enumerate(R[k]): im=Image.fromarray(small(o,w),'RGBA'); S.paste(im,(i*(w+6),j*(im.height+6)),im)
        S.save('/tmp/s.jpg',quality=92)
    else:
        for k in which: np.save(OUT+k+'.npy',np.stack([small(o,600) for o in R[k]]))
