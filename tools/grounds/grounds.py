import os
# the ground under each place, seen from straight above, painted soft with no outlines (like the Agarica sea). Loops top to bottom.
# grounds.py [name ...]  ->  art/grounds/<name>.webp (800 x 2240: 400 x 1120 in the game)
import sys,numpy as np,cv2
W,H=800,2240; O='/home/claude/cockpit-commander/art/grounds/'
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def noise(cell,seed,octs=4,gain=.5,sx=1.):
    r=np.random.RandomState(seed); out=np.zeros((H,W),np.float32); a=1; tot=0
    for o in range(octs):
        gy=max(2,round(H/cell*2**o)); gx=max(2,round(W/cell/sx*2**o)); g=r.rand(gy,gx).astype(np.float32); g=np.pad(g,((2,2),(2,2)),'wrap'); fy=(Y[:,0]/H*gy+2); fx=(X[0]/W*gx+2)
        m=cv2.remap(g,np.tile(fx,(H,1)).astype(np.float32),np.tile(fy[:,None],(1,W)).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_WRAP); out+=a*m; tot+=a; a*=gain
    return out/tot
def warp(h,amt,cell,seed): 
    a=(noise(cell,seed,3)-.5)*2*amt; b=(noise(cell,seed+1,3)-.5)*2*amt; g=np.pad(h,((80,80),(80,80)),'wrap'); return cv2.remap(g,(X+a+80).astype(np.float32),(Y+b+80).astype(np.float32),cv2.INTER_LINEAR)
def grow(a,k): return np.pad(a,((k,k),(k,k))+((0,0),)*(a.ndim-2),'wrap')
def blur(a,s): k=int(s*3)+2; return cv2.GaussianBlur(grow(a,k),(0,0),s)[k:-k,k:-k]
def light(h,k=1.): # sun from the upper left
    gy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; n=np.sqrt(gx*gx+gy*gy+1); return (gx*.55+gy*.55+.63)/n   # rising toward lower right = lit
def shade_(h,slope=.6,steps=60,st=1.5): # cast shadow to the lower right
    s=np.zeros_like(h)
    for i in range(1,steps):
        d=int(round(i*st)); s=np.maximum(s,np.clip((np.roll(np.roll(h,d,0),int(d*.6),1)-h-d*slope)/3,0,1))
    return blur(s,1.2)
def tones(v,cols,seed=5,rough=.06): # a few flat tones with brushy edges
    v=np.clip(v+(noise(26,seed,3)-.5)*rough*2+(noise(7,seed+9,2)-.5)*rough,0,.9999)*len(cols); i=v.astype(int); f=np.clip((v-i-.5)*9+.5,0,1)[...,None]; C=np.array([[int(c[k:k+2],16) for k in(5,3,1)] for c in cols],np.float32); j=np.clip(i+1,0,len(cols)-1); i=np.clip(i,0,len(cols)-1); lo=np.clip(v-i-.86,0,.14)[...,None]/.14; return C[i]*(1-lo)+C[j]*lo
def bgr(c): return np.array([int(c[k:k+2],16) for k in(5,3,1)],np.float32)
def mix(a,b,m): m=m[...,None] if m.ndim==2 else m; return a*(1-m)+b*m
def sm(a,b,v): t=np.clip((v-a)/(b-a),0,1); return t*t*(3-2*t)
def out(img,name,q=84):
    img=img+(noise(5,77,2)-.5)[...,None]*7+(noise(170,78,3)-.5)[...,None]*13; img=np.clip(img,0,255).astype(np.uint8); g=cv2.medianBlur(grow(img,8),3)[8:-8,8:-8]; cv2.imwrite(O+name+'.webp',g,[cv2.IMWRITE_WEBP_QUALITY,q]); print(name,g.shape)
def river(x0,amps,seed): y=Y/H*2*np.pi; return x0+amps[0]*np.sin(y+seed)+amps[1]*np.sin(2*y+seed*2.3)+amps[2]*np.sin(3*y+seed*.7)
def bumps(list_,fn,base=None): # stamp little heightfields, tallest wins
    h=np.full((H,W),-1e3,np.float32) if base is None else base; ID=np.zeros((H,W),np.float32)
    for k,(cx,cy,R,z) in enumerate(list_):
        r=int(R*1.3)+2; ys=np.arange(int(cy)-r,int(cy)+r+1); xs=np.arange(max(0,int(cx)-r),min(W,int(cx)+r+1)); 
        if len(xs)<2: continue
        yy,xx=np.meshgrid(ys-cy,xs-cx,indexing='ij'); v=fn(xx,yy,R,z,k).astype(np.float32); ix=np.ix_(ys%H,xs); cur=h[ix]; m=v>cur; cur[m]=v[m]; h[ix]=cur; q=ID[ix]; q[m]=(k*0.61803)%1; ID[ix]=q
    return h,ID
def scatter(n,rmin,seed,keep=None,mind=None):
    r=np.random.RandomState(seed); P=[]
    for _ in range(n*14):
        x,y=r.rand()*W*1.06-W*.03,r.rand()*H; 
        if keep is not None and not keep[int(y)%H,int(np.clip(x,0,W-1))]: continue
        if all((x-a)**2+min(abs(y-b),H-abs(y-b))**2>(mind or rmin)**2 for a,b in P): P.append((x,y))
        if len(P)>=n: break
    return P

def timber():
    rv=np.abs(X-river(470,(120,60,24),1.1)+(noise(120,3)-.5)*50); w=46+18*(noise(300,8)-.5); wat=1-sm(w,w+3,rv); bank=1-sm(w+12,w+17,rv+(noise(30,9)-.5)*18); clear=noise(430,21,3); cl=sm(.60,.63,clear)*(1-bank)
    base=tones(noise(90,12),['#4c5a2c','#566432','#5f6d37'],3); grass=tones(noise(70,14),['#8a8a45','#97964d','#a3a056'],4); img=mix(base,grass,np.maximum(cl,bank*(1-wat))); img=mix(img,bgr('#b79a63'),bank*(1-wat)*sm(.45,.55,noise(60,31))*.8)
    r=np.random.RandomState(4); keep=(rv>w+30)&(clear<.6); P=scatter(560,0,6,keep,mind=39); P=[(x,y,r.uniform(27,41),0) for x,y in P]
    def pine(xx,yy,R,z,k):
        a=np.arctan2(yy,xx)+k*1.7; d=np.hypot(xx,yy)/R; n=9+k%4; edge=1-.16*np.abs(np.sin(a*n/2+d*2.2)); q=d/edge; t=q*3.1; tier=np.floor(t); v=(1-q)*R*1.5+(1-(t-tier))*4.2; return np.where(q<1,v+20,-1e3)
    h,ID=bumps(P,pine); on=h>-900; hh=np.where(on,h,0); s=shade_(hh,.9,46,1.3); l=light(hh,.8); v=l*.72+ID*.2+.02; t=tones(v,['#24371f','#2d4426','#37522d','#446336','#557640'],7,.05); img=img*(1-.45*s[...,None]); img=mix(img,t*(1-.16*s[...,None]),blur(on.astype(np.float32),.6))
    wt=tones(noise(120,15,4,sx=.4),['#3d6d74','#47797f','#52868b'],6); sp=sm(.70,.73,noise(26,18,2,sx=2.4)); wt=mix(wt,bgr('#9fc0b8'),sp*.55); wt=wt*(1-.28*(sm(w-13,w,rv))[...,None]); img=mix(img,wt*(1-.25*s[...,None]),wat*(1-blur(on.astype(np.float32),.6)))
    for (cx,cy) in [(170,560),(655,1660)]: tower(img,cx,cy)
    out(img,'timber')
def poly(img,pts,c,al=1.,blur_=0):
    m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(pts)*16).astype(np.int32)],255,cv2.LINE_AA,4); m=m.astype(np.float32)/255*al; 
    if blur_: m=blur(m,blur_)
    img[:]=mix(img,bgr(c),m)
def tower(img,cx,cy,s=1.):
    R=lambda x0,y0,x1,y1:[(cx+x0*s,cy+y0*s),(cx+x1*s,cy+y0*s),(cx+x1*s,cy+y1*s),(cx+x0*s,cy+y1*s)]
    poly(img,R(-20,-10,96,86),'#1d2414',.4,5); poly(img,R(-56,-46,56,46),'#6b4526'); 
    for i in range(9): poly(img,R(-54+i*12.2,-44,-44+i*12.2,44),'#9a6b3f' if i%2 else '#8d6038')
    a=[(cx-44*s,cy-36*s),(cx+44*s,cy-36*s),(cx+44*s,cy+36*s),(cx-44*s,cy+36*s)]; p,q=(cx-12*s,cy),(cx+12*s,cy); poly(img,[a[0],a[1],q,p],'#c5744a'); poly(img,[a[0],p,a[3]],'#b9673f'); poly(img,[a[1],a[2],q],'#9b5233'); poly(img,[a[2],a[3],p,q],'#8d492d')
def daggers(name='daggers',peaks=0,wide=0,o={}):
    a=noise(330,41,5,.52); rg=1-np.abs(warp(noise(230,43,4,.5),40,140,44)-.5)*2; side=np.abs(X-river(400,(70,40,18),.6))/400; side=side*(1,.66,.44)[wide] if not o else np.abs(X-river(400,(70,40,18),.6)-o.get('sh',0)*np.sin(np.pi*sm(260,1980,Y))**2)/400*(.66+(.44-.66)*(1-sm(420,1800,Y))*o.get('open',0)) if o.get('open')!=9 else np.abs(X-river(400,(70,40,18),.6))/400*.44; m=warp(side,46,170,47); cl=peaks*sm(180,560,Y+(noise(120,64,3)-.5)*160)*(1-sm(1700,2060,Y+(noise(120,65,3)-.5)*160)); m=m+cl*.95; land=sm(.50,.62,m*.8+a*.42-.02*rg); h=np.clip((m*.8+a*.42-.55),0,1)*(rg**5)*430+land*6; h=np.where(land>.02,h,0)
    isl=[(330,300,64,150),(470,980,80,190),(560,1030,46,110),(300,1540,58,150),(262,1590,38,90),(500,2010,52,130)]
    if wide: isl=[[(150,300,58,150),(664,1000,70,180),(690,1100,44,110),(170,1650,56,150)],[(70,420,60,150),(740,1330,70,180)]][wide-1]
    isl=o.get('isl',isl)
    def spire(xx,yy,R,z,k): an=np.arctan2(yy,xx)+k; d=np.hypot(xx,yy)/R/(1-.2*np.abs(np.sin(an*2.5+k))-.09*np.abs(np.sin(an*5.3))); return np.where(d<1,(1-d)**1.15*z+6,-1e3)
    if peaks:   # range after range of knife-edged mountains: long ridge lines with peaks and saddles, spurs running down both sides, a lit face and a dark face
        isl=[q for q in isl if cl[int(q[1])%H,int(q[0])]<.02]; rp=np.random.RandomState(o.get('seed',23)); hd=np.zeros((H,W),np.float32); wx=(noise(70,83,3)-.5)*26; wy=(noise(70,84,3)-.5)*26; XX,YY=X+wx,Y+wy
        for r0 in range(14):
            x=-90.; y=360+r0*158+rp.uniform(-20,20)-o.get('dn',0)*430; V=[]; k=r0%2
            while x<W+110: V.append((x,y,rp.uniform(150,225) if k%2 else rp.uniform(70,104))); k+=1; x+=rp.uniform(46,82); y+=rp.uniform(44,96)*(-1 if k%2 else 1)-rp.uniform(12,30)*(1-2*o.get('dn',0))
            S=0.
            for (x0,y0,h0),(x1,y1,h1) in zip(V,V[1:]):
                L=np.hypot(x1-x0,y1-y0); u=np.clip(((XX-x0)*(x1-x0)+(YY-y0)*(y1-y0))/(L*L),0,1); d=np.hypot(XX-x0-u*(x1-x0),YY-y0-u*(y1-y0)); sd=np.sign((XX-x0)*(y1-y0)-(YY-y0)*(x1-x0)); q=(S+u*L+d*.45)/44+sd*.23; tri=np.abs(q-np.floor(q)-.5)*2; e=h0+(h1-h0)*u-d*1.75+(tri-.5)*np.minimum(d*1.3,52); hd=np.maximum(hd,e.astype(np.float32)); S+=L
        hd=hd+10+noise(34,85,3)*10; h=np.maximum(h*(1-cl),hd*sm(.15,.85,cl))
    hs,_=bumps(isl,spire); h=np.maximum(h,np.where(hs>-900,hs,0)); l=light(h,.55); s=shade_(h,1.05,95,1.6); on=sm(1.5,4.5,h)
    wt=tones(noise(210,52,4,sx=.6),['#2f5970','#37647b','#417187','#4c7d92'],6); wt=mix(wt,bgr('#b9d3d6'),sm(.71,.74,noise(24,58,2,sx=2.8))*.5); sh=blur((h>2).astype(np.float32),9); wt=mix(wt,bgr('#6f9fac'),sm(.05,.4,sh)*.5); wt=mix(wt,bgr('#dfeaea'),sm(.10,.14,sh+(noise(16,59,2)-.5)*.12)*(1-sm(.2,.26,sh))*.55)
    rock=tones(l*.8+.08,['#3f4853','#566270','#75818c','#98a2a8'],9,.05); snow=tones(l*.8+.12,['#8fa6b6','#b9cad3','#dfe7e8','#f5f4ec'],10,.04); sn=sm(24,40,h-cl*46+(noise(40,61,3)-.5)*46); t=mix(rock,snow,sn); img=mix(wt,t,on); img=mix(img,img*.0+bgr('#1f3850'),s*.42)
    img=mix(img,bgr('#8fa0ab'),on*.26)   # quieter rock and snow, so what flies over it stands out
    r=np.random.RandomState(9)
    for _ in range(26):
        x,y=r.randint(120,680),r.randint(0,H); 
        if h[y%H,x]>1 or sh[y%H,x]>.12: continue
        n=r.randint(5,8); R=r.uniform(10,24); P=[(x+R*r.uniform(.7,1.1)*np.cos(k/n*6.283),y+R*r.uniform(.7,1.1)*np.sin(k/n*6.283)*.8) for k in range(n)]
        if y>40 and y<H-40: poly(img,[(a+4,b+6) for a,b in P],'#1f3f55',.45,2); poly(img,P,'#dce8e8'); poly(img,[(x+(a-x)*.72-2,y+(b-y)*.72-2) for a,b in P],'#f6f7f1')
    if not peaks and not wide:
        for q in [(410,640,.25),(372,1330,-.2),(440,1760,.1)]: longship(img,*q)
    out(img,name)
    if o: open('/tmp/ground_'+name+'.txt','w').write(','.join(''.join('1' if on[r*32:r*32+32,c*32:c*32+32].mean()>.35 else '0' for c in range(25)) for r in range(70)))
# Mission 3 in one piece (Dec 30): every one of these has the same edges, so they follow each other in any order; dg5 opens out onto the sea and joins daggersS
def dg0(): daggers('dg0',0,1,{'isl':[(150,300,58,150),(664,1000,70,180),(170,1650,56,150)]})
def dg1(): daggers('dg1',0,1,{'sh':150,'isl':[(360,620,54,150),(660,1500,66,180)]})
def dg2(): daggers('dg2',1,1,{'seed':23})
def dg3(): daggers('dg3',1,1,{'seed':61,'dn':1})
def dg5(): daggers('dg5',0,1,{'open':1,'isl':[(110,560,56,150),(700,900,70,180),(150,1500,60,160)]})
def dg6(): daggers('dg6',0,2,{'open':9,'isl':[(70,420,60,150),(740,1330,70,180)]})
def daggersM(): daggers('daggersM',1)
def daggersF(): daggers('daggersF',0,1)   # Mission 3: a fjord wide enough for real ships
def daggersS(): daggers('daggersS',0,2)   # and the open water at its mouth, for DRAKKEN
def longship(img,cx,cy,rot,s=1.15):
    c,sn=np.cos(rot),np.sin(rot); T=lambda L:[(cx+(x*c-y*sn)*s,cy+(x*sn+y*c)*s) for x,y in L]
    hull=[(0,-62),(9,-44),(14,-20),(15,8),(12,34),(5,52),(0,60),(-5,52),(-12,34),(-15,8),(-14,-20),(-9,-44)]; poly(img,[(x+11,y+15) for x,y in T(hull)],'#16324a',.5,3); poly(img,[(a,b) for a,b in T([(-3,62),(3,62),(12,104),(-12,104)])],'#cfe0e0',.35,3); poly(img,T(hull),'#6b4326'); poly(img,T([(x*.72,y*.86) for x,y in hull]),'#a9764a')
    for i in range(6): 
        for e in(-1,1): poly(img,[(cx+((e*14+6*np.cos(k/12*6.283))*c-((-26+i*11)+6*np.sin(k/12*6.283))*sn)*s,cy+((e*14+6*np.cos(k/12*6.283))*sn+((-26+i*11)+6*np.sin(k/12*6.283))*c)*s) for k in range(12)],['#b5483a','#e6d9bd','#58789a'][i%3])
    for i in range(7): poly(img,T([(-35+i*10,-9),(-25+i*10,-9),(-25+i*10,9),(-35+i*10,9)]),'#b5483a' if i%2==0 else '#efe3c8')
    poly(img,T([(-37,-12),(37,-12),(37,-8),(-37,-8)]),'#5a3920')
def canyon(name='canyon',o={}):
    rx=river(400,(120,60,30),2.2)+(noise(150,71)-.5)*70+o.get('sh',0)*np.sin(np.pi*sm(240,2000,Y))**2; d=np.abs(X-rx); w=62+24*(noise(260,72)-.5); m=(d-w)/250+ (warp(noise(300,73,5,.55),40,130,74)-.5)*1.15; h=np.clip(m,0,1.1); lv=5; q=h*lv; st=np.floor(q)+sm(.0,.16,q-np.floor(q)); hh=np.where(m>0,st*26+noise(60,75,3)*5,0); hh=blur(hh.astype(np.float32),1.2)
    # tall buttes on their own
    P=o.get('P',[(150,380,86,120),(660,760,100,150),(130,1240,78,120),(690,1500,70,110),(210,1960,96,150),(640,2110,60,90)])
    def butte(xx,yy,R,z,k): an=np.arctan2(yy,xx)+k*2; dd=np.hypot(xx,yy)/R/(1-.11*np.sin(an*3+k)-.07*np.sin(an*7+k*2)); return np.where(dd<1,40+z*sm(1,.72,dd)*.6+z*.4*sm(.66,.5,dd),-1e3)
    b,_=bumps(P,butte); hh=np.maximum(hh,np.where(b>-900,b,0)); l=light(hh,.34); s=shade_(hh,.95,90,1.5); strata=(np.sin(hh*.42+noise(80,79)*3)*.5+.5)*.16; steep=1-sm(.5,.62,np.where(l>.63,1.26-l,l)); top=tones(noise(140,76,4)*.7+.15,['#bd7b46','#c98a50','#d59a5c','#dfab6c'],8); cl=tones(np.clip(l*.8+strata,0,1),['#a4613b','#b06b41','#bf7a4b','#cc8a56','#d89a63'],9,.04); img=mix(top,cl,np.clip(steep*1.4,0,1)*.8); wat=(1-sm(-.02,.02,(d-w)/250+(noise(70,81)-.5)*.12)); sand=(1-sm(.04,.09,(d-w)/250+(noise(50,82)-.5)*.1)); img=mix(img,tones(noise(60,83),['#d8b077','#e2be88'],5),sand*(hh<40))
    wt=tones(noise(130,84,4,sx=.45),['#3f8d92','#4b9b9d','#5caaa8'],6); wt=mix(wt,bgr('#c4e2d3'),sm(.70,.73,noise(24,85,2,sx=.4))*.55); img=mix(img,wt,wat*(hh<30)); img=mix(img,bgr('#8a4a30'),blur(s.astype(np.float32),3)*.30)
    r=np.random.RandomState(12)
    for _ in range(90):
        x,y=r.randint(10,W-10),r.randint(20,H-20)
        if wat[y,x]>.05 or steep[y,x]>.3: continue
        R=r.uniform(4,9); poly(img,[(x+3+R*np.cos(k),y+4+R*np.sin(k)) for k in np.arange(0,6.28,.7)],'#4a2a1c',.4,1.5); poly(img,[(x+R*np.cos(k)*(1+.2*np.sin(k*4)),y+R*np.sin(k)) for k in np.arange(0,6.28,.5)],r.choice(['#7d8243','#8c8c4a','#a5613c'])) 
    if o.get('sun'):   # the crying sun itself: its two streams run into the river
        q=cv2.imread('/tmp/cs/cssun_0.png',-1).astype(np.float32); q[...,:3]*=q[...,3:]/255; q=cv2.resize(q,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); h_,w_=q.shape[:2]; y0=o['sun']; x0=int(np.clip(rx[min(H-1,y0+h_-40),400]-w_/2,6,W-w_-6)); a=q[...,3]/255; sh=np.zeros((H,W),np.float32); sh[y0+22:y0+22+h_,x0+16:x0+16+w_]=a; img=mix(img,bgr('#5a2f1c'),blur(sh,5)*.45); R_=img[y0:y0+h_,x0:x0+w_]; q[...,:3]=np.where(a[...,None]>.01,q[...,:3]/np.maximum(a[...,None],.01),0); s_=1 if img.max()>2 else 255.; o['m']=(x0,y0,a); img[y0:y0+h_,x0:x0+w_]=R_*(1-a[...,None])+q[...,:3]/s_*a[...,None]; wat[y0:y0+h_,x0:x0+w_]*=(a<.5)
    out(img,name)
    if o: M_=np.zeros((H,W)); ('m' in o) and M_.__setitem__((slice(o['m'][1],o['m'][1]+o['m'][2].shape[0]),slice(o['m'][0],o['m'][0]+o['m'][2].shape[1])),o['m'][2]); open('/tmp/ground_'+name+'.txt','w').write(','.join(''.join('2' if M_[r*32:r*32+32,c*32:c*32+32].mean()>.2 else '0' if wat[r*32:r*32+32,c*32:c*32+32].mean()>.25 else '1' for c in range(25)) for r in range(70)))
# Mission 4: the canyon in four stretches with the same edges, so they follow each other in any order
def cs0(): canyon('cs0',{'sh':0,'P':[(150,380,86,120),(660,760,100,150),(130,1240,78,120),(690,1500,70,110),(210,1960,80,140)]})
def cs1(): canyon('cs1',{'sh':-115,'P':[(640,420,92,140),(700,1000,80,120),(560,1500,96,150),(110,1880,70,110)]})
def cs2(): canyon('cs2',{'sh':170,'P':[(120,520,84,130),(210,960,100,150),(110,1420,82,120),(320,1700,64,100)]})
def cs3(): canyon('cs3',{'sh':60,'sun':640,'P':[(130,330,70,110),(120,1640,84,130),(690,1780,72,110)]})
def aether():
    r=np.random.RandomState(20); land=tones(noise(240,91,4),['#7fa9ad','#8bb5b3','#9abfae','#a8c6a4'],6,.08); img=mix(land,bgr('#cfe3e2'),np.full((H,W),.45,np.float32)); dens=warp(noise(360,93,4,.5),50,160,94)
    P=[]; 
    for _ in range(5200):
        x,y=r.rand()*W*1.1-W*.05,r.rand()*H; v=dens[int(y)%H,int(np.clip(x,0,W-1))]
        if v>.47: P.append((x,y,r.uniform(18,34)+min(1,(v-.47)/.12)*r.uniform(8,46),min(1,(v-.47)/.12)*46))
    def puff(xx,yy,R,z,k): d2=(xx*xx+yy*yy)/(R*R); return np.where(d2<1,np.sqrt(np.clip(1-d2,0,1))*R*.8+z,-1e3)
    h,_=bumps(P,puff); on=h>-900; hh=np.where(on,h,-14).astype(np.float32); hh=blur(hh,1.6); l=light(hh,.62); s=shade_(np.where(on,hh,-40).astype(np.float32),.8,80,1.6); v=l*.66+np.clip(hh/110,0,1)*.34; t=tones(v,['#8fa9bb','#a9bcc6','#c4cfcf','#d9d8c9','#e6dfcb'],7,.03); t=mix(t,bgr('#8fa6bd'),s*.38); img=mix(img,bgr('#6d96a6'),s*.35); img=mix(img,t,blur(on.astype(np.float32),1.1))
    for q in [(250,470,1.15),(300,520,.8),(560,1330,1.2),(516,1392,.75),(612,1384,.7),(200,1900,.95)]: turret(img,*q)
    out(img,'aether',80)
def aeSea(name,sd,cut):   # Mission 5, Aetheris (Dec 31): the cloud sea far below. Drawn the way the title sky's clouds are: flat scalloped shapes in a few tones, never lit balls (GEAUX, Dec 31: "Everything here looks like 3D models")
    img=tones(noise(260,91+sd,4),['#41627a','#486b81','#507488'],6,.08); dens=warp(noise(400,93+sd,4,.5),60,170,94+sd); r=np.random.RandomState(20+sd)
    def discs(P,k,ox,oy):   # the union of the puffs, each k of its size and slid up toward the light
        m=np.zeros((H+400,W),np.uint8)
        for x,y,R in P:
            for q in (y,y+H,y-H):
                if -200<q<H+200: cv2.circle(m,(int((x+ox*R)*8),int((q+oy*R+200)*8)),int(R*k*8),255,-1,cv2.LINE_AA,3)
        return warp(m[200:-200].astype(np.float32)/255,9,46,700)   # a brush's edge, not a compass's
    hl=noise(150,97+sd,3); at=lambda q:hl[int(q[1])%H,int(np.clip(q[0],0,W-1))]
    T=[('#5a7189','#667d94','#7088a0'),('#6b8096','#8096a8','#93a5b2'),('#7d90a1','#97a6b1','#b0b4b5')]
    for t,(c,n,lo,hi) in enumerate(((cut-.02,900,22,52),(cut+.05,640,26,66),(cut+.12,420,24,72))):
        P=[]
        for _ in range(round(n*H/2240)*3):
            x,y=r.rand()*W*1.16-W*.08,r.rand()*H; v=dens[int(y)%H,int(np.clip(x,0,W-1))]
            if v>c: P.append((x,y,r.uniform(lo,lo+(hi-lo)*min(1,(v-c)/.07+.25))))
        m=discs(P,1,0,0); s=np.roll(np.roll(blur(m,5),26+t*8,0),16+t*5,1); img=img*(1-.24*(s*(1-m)))[...,None]; a,b,d=T[t]; img=mix(img,bgr(a),m); img=mix(img,bgr(b),discs(P,.86,-.13,-.17)*m); img=mix(img,bgr(d),discs([q for q in P if at(q)>.5],.74,-.2,-.26)*m)
        if t==2: img=mix(img,bgr('#c4bdb1'),discs([q for q in P if at(q)>.58],.6,-.27,-.36)*m)
    out(img,name,95)
def ae0():   # painted as one sky twice as tall, then cut in two, so the pair runs on without a seam
    global H,Y,X; h0=H; H=4480; Y,X=np.mgrid[0:H,0:W].astype(np.float32); aeSea('ae',0,.46); H=h0; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    g=cv2.imread(O+'ae.webp'); os.remove(O+'ae.webp'); [cv2.imwrite(O+f'ae{i}.webp',g[(1-i)*2240:(2-i)*2240],[cv2.IMWRITE_WEBP_QUALITY,80]) for i in (0,1)]
def turret(img,cx,cy,s):
    C=lambda R,dx=0,dy=0:[(cx+dx+R*s*np.cos(k),cy+dy+R*s*np.sin(k)) for k in np.linspace(0,6.283,40)[:-1]]
    poly(img,C(48,22,30),'#7d93ab',.45,5); poly(img,C(50),'#d9cdb2')
    for i in range(12): a=i/12*6.283; poly(img,[(cx+s*(50*np.cos(a)+7*np.cos(k)),cy+s*(50*np.sin(a)+7*np.sin(k))) for k in np.arange(.78,6.28,1.57)],'#efe5cc')
    poly(img,C(42),'#b9aa8c'); n=16
    for i in range(n): a,b=i/n*6.283,(i+1)/n*6.283; l=.5+.5*np.cos((a+b)/2-3.93); c=['#b07f22','#c8932b','#dba838','#efc558'][min(3,int(l*4))]; poly(img,[(cx-4*s,cy-6*s),(cx+37*s*np.cos(a),cy+37*s*np.sin(a)),(cx+37*s*np.cos(b),cy+37*s*np.sin(b))],c)
    poly(img,C(5,-4*s,-6*s),'#fff1c4')
def gloom():
    n=warp(noise(300,101,5,.5),46,150,102); land=sm(.545,.565,n); h=np.clip((n-.55)*260,0,40)+land*3; h=h+land*noise(40,105,3)*9; l=light(h.astype(np.float32),.7); s=shade_(h.astype(np.float32),.7,30,1.3)
    wt=tones(noise(200,106,4,sx=.6),['#2a2c40','#30334a','#383b54','#40445e'],6); wt=mix(wt,bgr('#7d80a0'),sm(.70,.73,noise(26,108,2,sx=2.6))*.38); near=blur(land,12); wt=mix(wt,bgr('#4b4a63'),sm(.08,.5,near)*.6)
    mud=tones(l*.8+.1,['#2c2a30','#3a3639','#494541','#5a544a'],9); moss=tones(l*.8+.1,['#2f3a33','#3b483b','#4a5945'],10); g=mix(mud,moss,sm(.48,.55,noise(80,110))); img=mix(wt,g,land); img=mix(img,bgr('#14121f'),s*.5); r=np.random.RandomState(31)
    for _ in range(130):
        x,y=r.randint(6,W-6),r.randint(24,H-24)
        if land[y,x]>.02 or near[y,x]<.04: continue
        R=r.uniform(7,14); a0=r.rand()*6.28; P=[(x+R*np.cos(a0+k),y+R*.9*np.sin(a0+k)) for k in np.linspace(.35,5.93,16)]+[(x,y)]; poly(img,[(a+2,b+3) for a,b in P],'#14152a',.5,1.5); poly(img,P,r.choice(['#4c6350','#58705a','#64785a']))
    sh=np.zeros((H,W),np.uint8); tr=np.zeros((H,W),np.uint8); hi=np.zeros((H,W),np.uint8)
    def limb(x,y,a,L,w,d):
        n=5; 
        for i in range(n):
            a+=r.uniform(-.38,.38); x1,y1=x+np.cos(a)*L/n,y+np.sin(a)*L/n; ww=max(1,int(round(w*(1-i/n*.45)))); 
            for m,dx,dy,t in((sh,13,18,ww),(tr,0,0,ww),(hi,-ww*.22,-ww*.22,max(1,ww//3))): cv2.line(m,(int((x+dx)*8),int((y+dy)*8)),(int((x1+dx)*8),int((y1+dy)*8)),255,t,cv2.LINE_AA,3)
            if d and i>0: limb(x1,y1,a+r.choice([-1,1])*r.uniform(.5,1.1),L*.55,w*.5,d-1)
            x,y=x1,y1
    for x,y in scatter(46,0,33,(land>.5)&(Y>130)&(Y<H-130),mind=118):
        for k in range(r.randint(5,8)): limb(x,y,k*1.05+r.rand(),r.uniform(48,84),r.uniform(6,9),2)
        cv2.circle(tr,(int(x),int(y)),9,255,-1,cv2.LINE_AA)
    img=mix(img,bgr('#12101c'),blur(sh.astype(np.float32)/255,1.6)*.45); img=mix(img,bgr('#1d1822'),tr.astype(np.float32)/255); img=mix(img,bgr('#5b5468'),hi.astype(np.float32)/255*(tr>120)*.8)
    mist=sm(.5,.78,warp(noise(330,120,4,sx=2.2),60,200,121)); img=mix(img,bgr('#8b78a8'),blur(mist,6)*.34); img=img*.9+bgr('#a9a6cf')*.24; out(img,'gloom')
def agarica(keepcap=lambda x,y,R:True,ret=False):   # the Mushroom Gnomes' meadow: giant caps, a dirt road and a stream (GEAUX, Dec 28: raids and thefts happen on land)
    n=noise(260,201,4); img=tones(n,['#5f7b33','#6d8a3a','#7c9843','#8ba54d'],5); img=mix(img,bgr('#a9b65c'),sm(.62,.66,noise(120,203))*.7)
    rv=np.abs(X-river(150,(60,34,14),.4)+(noise(120,205)-.5)*34); w=30; wat=1-sm(w,w+3,rv); bank=1-sm(w+9,w+14,rv+(noise(30,206)-.5)*14); img=mix(img,bgr('#c3a869'),bank*(1-wat)); wt=tones(noise(110,207,4,sx=.4),['#4a8a8d','#559799','#63a5a4'],6); wt=mix(wt,bgr('#b4d6cb'),sm(.70,.73,noise(24,208,2,sx=2.4))*.6)*(1-.25*sm(w-10,w,rv))[...,None]; img=mix(img,wt,wat)
    keep=(rv>w+44); P=scatter(48,0,211,keep,mind=122); r=np.random.RandomState(212); P=[(x,y,r.uniform(24,50),0) for x,y in P]; P=[q if keepcap(*q[:3]) else (-900,q[1],q[2],0) for q in P]
    def cap(xx,yy,R,z,k): d=np.hypot(xx,yy)/R; return np.where(d<1,np.sqrt(np.clip(1-d*d,0,1))*R*.62+14,-1e3)
    h,ID=bumps(P,cap); on=h>-900; hh=np.where(on,h,0); sd=shade_(hh,.8,60,1.4); img=img*(1-.26*sd[...,None]); l=light(hh,.8); red=tones(l*.85+.1,['#97463a','#ad5346','#bf6555','#cd7a68'],7,.03); brn=tones(l*.85+.1,['#7d6340','#8d724b','#9c8159','#ab9168'],8,.03); al=blur(on.astype(np.float32),.8); img=mix(img,mix(red,brn,(ID>.62).astype(np.float32)),al)
    for k,(x,y,R,_) in enumerate(P):
        rr=np.random.RandomState(300+k)
        for j in range(rr.randint(5,9)):
            a,d=rr.rand()*6.28,R*np.sqrt(rr.rand())*.8; q=R*rr.uniform(.09,.17)*(1-.35*d/R); cx,cy=x+d*np.cos(a),(y+d*np.sin(a)); f=1-.42*(d/R)**2; pts=[(cx+q*np.cos(t)*(f if abs(np.cos(a))>.7 else 1),cy+q*np.sin(t)*(f if abs(np.sin(a))>.7 else 1)) for t in np.linspace(0,6.28,14)]; poly(img,pts,'#dccda4')
    if ret: return img
    out(img,'agarica')
# ---- each clan's airfield, laid over its own ground. LAY = where things stand (game units, the same list as in master.html)
LAY=dict(gun=[(56,90),(306,330),(56,650),(56,1000)],hangar=[(290,130),(290,480),(72,830)],tank=[(70,235),(292,700)],dump=[(66,440),(296,880)],light=[(118,330),(244,590),(118,560),(240,800)],prize=[(284,1016)])
KIND=[('timbered','agarica',['#a58a5a','#b59a68','#c4aa77'],'#8c7044','#f3e2bd','#5d4a2c'),('plank','timberA',['#8d6038','#9a6b3f','#a87848'],'#6d4727','#e3d3a0','#3b2817'),('slab','daggers',['#8b959d','#9aa4ab','#a9b2b7'],'#6f7a83','#f5f4ec','#39444d'),('slab','canyon',['#c98f58','#d49c64','#deaa74'],'#a86f40','#f6e3bd','#6b4226'),('slab','aether',['#e9dfc6','#f1e9d4','#f8f2e2'],'#d3c7a6','#dba838','#9a8a5e'),('slab','gloom',['#4d4763','#58516f','#645c7c'],'#3b3650','#c9b6e6','#1b1826')]
def field(i):
    kind,g,C,line,mark,edge=KIND[i]; src=cv2.imread(O+g+'.webp').astype(np.float32); img=src.copy()
    e=316+(noise(150,400+i,3)-.5)*56; d=np.abs(X-400)-e; on=1-sm(-1.5,1.5,d); sh=blur(np.roll(np.roll(on,14,0),12,1),5); img=img*(1-.45*(sh*(1-on))[...,None])
    slab=tones(noise(120,410+i,4),C,5,.05)
    if kind=='plank':
        st=np.floor(Y/20); slab=slab*(1+.05*np.sin(st*12.9898*3.1))[...,None]; ln=(np.mod(Y,20)<1.8)|((np.mod(X+st*97.,148)<1.8)); slab=mix(slab,bgr(line),blur(ln.astype(np.float32),.5)*.9)
    elif kind=='slab':
        st=np.floor(Y/70); ln=(np.mod(Y,70)<2)|((np.mod(X+(st%2)*46,92)<2)); slab=mix(slab,bgr(line),blur(ln.astype(np.float32),.5)*.85); cr=sm(.505,.5,np.abs(noise(70,420+i,3)-.5)+.497)*0; slab=mix(slab,bgr(line),cr)
    else: slab=mix(slab,bgr(line),sm(.60,.64,noise(44,421,3))*.35)
    rim=sm(-13,-10,d); slab=mix(slab,bgr(edge),rim*.85); img=mix(img,slab,on)
    rw=np.abs(X-400)-66; run=1-sm(-1,1,rw); dark=bgr(line)*.86; img=mix(img,tones(noise(90,430+i,3),['#%02x%02x%02x'%tuple(int(min(255,max(0,v*k))) for v in dark[::-1]) for k in (.92,1.,1.08)],3),run*.94)
    img=mix(img,bgr(mark),(1-sm(0,1.5,np.abs(rw+6)-1.6))*.85); da=(np.abs(X-400)<3)&(np.mod(Y,112)<58); img=mix(img,bgr(mark),blur(da.astype(np.float32),.6)*.9)
    px=lambda x,y:((x+20)*2,y*2)
    def pad(x,y,R,ring=False):
        x,y=px(x,y); dd=np.hypot(X-x,Y-y)-R; img[:]=mix(img,bgr(line)*.93,(1-sm(-1,1,dd))*.8); 
        if ring: img[:]=mix(img,bgr(mark),(1-sm(0,1.5,np.abs(dd+8)-2))*.95)
    for x,y in LAY['prize']:
        X0,Y0=px(x,y); t=(np.abs(Y-Y0)<15)&(X>466)&(X<X0); img=mix(img,bgr(line)*.93,blur(t.astype(np.float32),.8)*.8); pad(x,y,74,True)
    for k,R in(('hangar',0),('tank',41),('dump',37),('gun',41)):
        for x,y in LAY[k]:
            if R: pad(x,y,R)
            X0,Y0=px(x,y+ (41 if k=='hangar' else 0))
            if k=='hangar': t=(np.abs(Y-Y0)<13)&(np.abs(X-400)>64)&((X>400)==(X0>400))&(np.abs(X-400)<abs(X0-400)+13); img=mix(img,bgr(line)*.93,blur(t.astype(np.float32),.8)*.8)
    out(img,f'field{i}',82)
def fields():
    for i in range(6): field(i)
coast=lambda x:(970+30*np.sin(x/52+.4)+17*np.sin(x/21+1.3))*2   # x in game units; the same line is in master.html (COAST)
def finish(img): img=img+(noise(5,77,2)-.5)[...,None]*7+(noise(170,78,3)-.5)[...,None]*13; img=np.clip(img,0,255).astype(np.uint8); return cv2.medianBlur(grow(img,8),3)[8:-8,8:-8]
def shore():   # where Agarica's meadow meets the sea (GEAUX, Dec 28: water and a little land first, then land and mushrooms): the last 420 of the tile, cut to a coast, see-through below it
    c=coast(X/2-20)+(noise(70,501,3)-.5)*16; d=c-Y; img=agarica(lambda x,y,R:y+R*1.5<coast(x/2-20)-34 or y<900,True); n=noise(40,502,3)
    sand=tones(noise(60,503,3)*.6+sm(0,90,d)*.4,['#c9ad72','#d8c08a','#e3d0a0'],4,.05); img=mix(img,sand,1-sm(46,56,d+(n-.5)*26)); wet=1-sm(5,16,d+(n-.5)*8); img=mix(img,bgr('#a98f5c'),wet*.75); img=finish(img).astype(np.float32)
    foam=(1-sm(0,3,np.abs(d+7)-4.5))*.95; foam2=(1-sm(0,3,np.abs(d+24+(n-.5)*14)-2.2))*.6; shal=(1-sm(0,46,-d))*(d<=0)*.42; a=sm(-1.5,1.5,d); col=np.zeros_like(img)+bgr('#8fd0c8'); col=mix(col,bgr('#f3efdc'),np.maximum(foam,foam2)*(d<2)); al=np.maximum(a,np.maximum(shal,np.maximum(foam,foam2)*(d<2)))
    rgb=mix(col,img,a); o=np.dstack([rgb,al*255])[1400:]; cv2.imwrite(O+'shore.webp',np.clip(o,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86]); print('shore',o.shape)
def hold0():   # the clearing Eastway holds at Agarica, for Ground Crew: 400 x 680 in the game, nothing scrolls
    edge=(414+16*np.sin(X/2/40+.8)+9*np.sin(X/2/17))*2+(noise(60,601,3)-.5)*22; tk=np.abs(X-(400+70*np.sin(Y/210.)))-34+(noise(50,602,3)-.5)*16
    img=agarica(lambda x,y,R:(y+R*1.3<830 and abs(x-(400+70*np.sin(y/210.)))>R+44) or y>1420,True); d=edge-Y; on=1-sm(-2,2,d); road=(1-sm(-2,2,tk))*(Y<1200); C=['#a58a5a','#b59a68','#c4aa77']; dirt=tones(noise(120,603,4),C,5,.05); dirt=mix(dirt,bgr('#8c7044'),sm(.60,.64,noise(44,604,3))*.35); m=np.maximum(on,road)
    img=mix(img,bgr('#5d4a2c'),(np.maximum(1-sm(-2,2,d-9),(1-sm(-2,2,tk-7))*(Y<1200)))*.5); img=mix(img,dirt,m)
    for q in(-13,13): img=mix(img,bgr('#8c7044'),(1-sm(3,5,np.abs(np.abs(X-(400+70*np.sin(Y/210.)))-13)))*(Y<900)*.18)
    def pad(x,y,R): 
        dd=np.hypot(X-(x+20)*2,Y-y*2)-R*2+(noise(30,605,2)-.5)*14; img[:]=mix(img,bgr('#94784a'),(1-sm(-2,2,dd))*.75)
    for q in((180,524,32),(62,470,26),(312,456,21),(322,556,22),(256,592,20),(268,512,17)): pad(*q)
    g=finish(img)[:1360]; cv2.imwrite(O+'hold0.webp',g,[cv2.IMWRITE_WEBP_QUALITY,86]); print('hold0',g.shape)
def farshore():   # where the convoy's bridge ends (Dec 31, to the one scale): meadow, small round trees, the road, the beach. 400 x 500 in the game; the water's edge is 388 down
    c=776+(16*np.sin(X/70+.5)+9*np.sin(X/29+1.3))+(noise(70,701,3)-.5)*16; d=c-Y; n=noise(40,702,3); rx=400+34*np.sin(np.clip(740-Y,0,None)/230.); rd=np.abs(X-rx+(noise(60,703)-.5)*8); road=1-sm(33,37,rd+(noise(16,704)-.5)*8)
    img=mix(tones(noise(120,705,4),['#6d8a3a','#789543','#84a04b'],4),tones(noise(80,706),['#93a84f','#9fb259'],4),sm(.56,.6,noise(210,707,3))); sand=tones(noise(60,708,3)*.6+sm(0,90,d)*.4,['#c9ad72','#d8c08a','#e3d0a0'],4,.05); img=mix(img,sand,1-sm(62,74,d+(n-.5)*30))
    img=mix(img,tones(noise(60,709),['#a58a5a','#b59a68','#c0a673'],8),road); 
    for o in(-13,13): img=img*(1-.14*(1-sm(3,5.5,np.abs(X-rx-o+(noise(40,710)-.5)*6)))*road)[...,None]
    r=np.random.RandomState(8); P=[(x,y,r.uniform(17,30),0) for x,y in scatter(420,0,711,(rd>66)&(d>112)&(noise(230,712,3)>.5),mind=27)]
    def leaf(xx,yy,R,z,k): a=np.arctan2(yy,xx)+k; e=.86+.16*np.abs(np.sin(a*4)); d=np.hypot(xx,yy)/R; q=d/e; g=(noise(9,713,3)-.5)[0:1,0:1]*0+np.sin(a*3+k*2+d*5)*np.sin(d*9+k)*.16; return np.where(q<1,np.sqrt(np.clip(1-q*q,0,1))*R*.9+14+g*R*.7,-1e3)
    h,ID=bumps(P,leaf); on=h>-900; hh=np.where(on,h,0); s=shade_(hh,.9,36,1.3); t=tones(light(hh,.8)*.75+ID*.2,['#38552c','#456636','#547a40','#668d4b'],7,.05); img=img*(1-.42*s[...,None]); img=mix(img,t*(1-.14*s[...,None]),blur(on.astype(np.float32),.6)); img=mix(img,bgr('#a98f5c'),(1-sm(5,16,d+(n-.5)*8))*.75); img=finish(img).astype(np.float32)
    foam=(1-sm(0,3,np.abs(d+7)-4))*.95; foam2=(1-sm(0,3,np.abs(d+24+(n-.5)*14)-2.2))*.6; shal=(1-sm(0,60,-d))*(d<=0)*.45; a=sm(-1.5,1.5,d); col=np.zeros_like(img)+bgr('#8fd0c8'); f=np.maximum(foam,foam2)*(d<2); col=mix(col,bgr('#f3efdc'),f); al=np.maximum(a,np.maximum(shal,f)); q=np.dstack([mix(col,img,a),al*255])[:1000]; cv2.imwrite(O+'farshore.webp',np.clip(q,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,86]); print('farshore',q.shape)
# the same base at the other five places, each on its own ground (GEAUX, Dec 28): the place's painted land above, a clearing below in that land's own dirt, snow, sand, stone or mud
# ---- TIMBERWATCH, mission 2 (GEAUX, Dec 30): two stretches of forest that take turns (same river and road at both ends), then the clearing the fortress stands in.
TP='/home/claude/cockpit-commander/art/timber/'
def wave(x0,a): y=Y/H*2*np.pi; return x0+a[0]*np.sin(y)+a[1]*np.sin(2*y)+a[2]*np.sin(3*y)
ROAD={'a':(520,(80,20,-10)),'b':(520,(-30,75,-10))}; RIV={'a':(150,(50,-18,8)),'b':(150,(-40,30,6))}   # the game drives tanks with the same numbers (ROADS in master.html)
def pineR(xx,yy,R,z,k):
    a=np.arctan2(yy,xx)+k*1.7; d=np.hypot(xx,yy)/R; n=9+k%4; edge=1-.16*np.abs(np.sin(a*n/2+d*2.2)); q=d/edge; t=q*3.1; tier=np.floor(t); v=(1-q)*R*1.5+(1-(t-tier))*4.2; return np.where(q<1,v+20,-1e3)
def pinesOn(img,P,soft=None):
    h,ID=bumps(P,pineR); on=h>-900; hh=np.where(on,h,0); s=shade_(hh,.9,46,1.3); l=light(hh,.8); v=l*.72+ID*.2+.02; t=tones(v,['#24371f','#2d4426','#37522d','#446336','#557640'],7,.05); img=img*(1-.45*s[...,None]); return mix(img,t*(1-.16*s[...,None]),blur(on.astype(np.float32),.6)),on,s
def paste(img,name,cx,cy,k=2/3,dim=.2,sh=(9,13),flip=False):   # a modeled thing standing on the ground: its shadow first, then the thing itself, a little quieter than what flies
    q=cv2.imread(TP+'parts/'+name+'.png',-1).astype(np.float32); q=q[:,::-1] if flip else q; q[...,:3]*=q[...,3:]/255; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); a=q[...,3]/255; h,w=a.shape; x0,y0=int(cx-w/2),int(cy-h/2)
    A=np.zeros((H,W),np.float32); C=np.zeros((H,W,3),np.float32); ys=np.arange(y0,y0+h); xs=np.arange(x0,x0+w); oy=(ys>=0)&(ys<H); ox=(xs>=0)&(xs<W); A[np.ix_(ys[oy],xs[ox])]=a[np.ix_(oy,ox)]; C[np.ix_(ys[oy],xs[ox])]=q[np.ix_(oy,ox)][...,:3]
    S=np.zeros_like(A)
    for i in range(1,9): S=np.maximum(S,np.roll(np.roll(A,int(sh[1]*i/4),0),int(sh[0]*i/4),1))
    img=img*(1-.42*blur(S,2.2)*(1-A))[...,None]; rgb=C/np.maximum(A,.02)[...,None]; rgb=rgb*(1-dim)+bgr('#5d6a3c')*dim; return mix(img,rgb,A)
def forest(kind):
    rx=wave(*ROAD[kind]) if kind!='c' else None; vx=wave(*RIV[kind]) if kind!='c' else None
    if kind=='c':   # the road runs up to the gate, the river leaves by the left edge
        u=np.clip((H-Y)/(H-1180),0,1); e=u*u*(3-2*u); rx=520+(400-520)*e+90/H*2*np.pi*(H-Y)*-1*(1-u)**2*.9; vx=150-38/H*2*np.pi*(H-Y)*(1-u)-330*np.clip((H-Y)/900,0,1)**1.7
    rv=np.abs(X-vx+(noise(110,3)-.5)*34); w=34+12*(noise(300,8)-.5); wat=1-sm(w,w+3,rv); bank=1-sm(w+10,w+15,rv+(noise(30,9)-.5)*16)
    rd=np.abs(X-rx+(noise(60,41)-.5)*9); road=1-sm(27,31,rd+(noise(16,42)-.5)*9); 
    if kind=='c': road=road*sm(1058,1086,Y)
    base=tones(noise(90,12),['#4c5a2c','#566432','#5f6d37'],3); grass=tones(noise(70,14),['#7f8142','#8b8c49','#989650'],4); dirt=tones(noise(60,44),['#8f7448','#9c8052','#a98c5c'],8); ew=1-sm(70,260,np.minimum(Y,H-Y)); clear=noise(430,21 if kind=='a' else 27,3)*(1-ew)+noise(430,21,3)*ew; cl=sm(.62,.65,clear)*(1-bank)
    huts={'a':[('hut_0',340,524,0),('hut_0',402,600,1),('piles_0',330,1500,1),('hut_0',676,1760,1),('piles_0',704,1860,0)],'b':[('piles_0',330,420,0),('hut_0',318,612,0),('hut_0',384,680,1),('hut_0',692,1080,1),('hut_0',712,1176,0),('piles_0',344,1690,1)],'c':[]}[kind]
    yard=np.zeros((H,W),np.float32)
    for n,x,y,f in huts: yard=np.maximum(yard,1-sm(56,70,np.hypot(X-x,(Y-y)*1.12)+(noise(30,51)-.5)*36))
    if kind=='c': yard=np.maximum(yard,1-sm(.99,1.03,((np.abs(X-400)/272)**3.+(np.abs(Y-895)/218)**3.)+(noise(50,52)-.5)*.10))
    img=mix(base,grass,np.maximum(np.maximum(cl,bank*(1-wat)),yard)); img=mix(img,dirt,yard*sm(.44,.52,noise(70,53))*.85); img=mix(img,bgr('#b79a63'),bank*(1-wat)*sm(.45,.55,noise(60,31))*.8)
    img=mix(img,dirt*1.06,road); 
    for o in (-11,11): img=img*(1-.13*(1-sm(2.6,5,np.abs(X-rx-o+(noise(40,45)-.5)*6)))*road)[...,None]
    img=img*(1-.16*(sm(22,29,rd)*road))[...,None]
    keep=(rv>w+20)&(rd>48)&(clear<.62)&(yard<.05); ek=(np.abs(X-wave(*RIV['a'])+(noise(110,3)-.5)*34)>w+20)&(np.abs(X-wave(*ROAD['a'])+(noise(60,41)-.5)*9)>48)&(noise(430,21,3)<.62)&(np.minimum(Y,H-Y)<36); r=np.random.RandomState(4); E0=[(x,y,r.uniform(20,31),0) for x,y in scatter(90,0,71,ek,mind=29)]; P=[p for p in scatter(1050,0,6 if kind=='a' else 16 if kind=='b' else 26,keep&(np.minimum(Y,H-Y)>=36),mind=29) if all((p[0]-a[0])**2+min(abs(p[1]-a[1]),H-abs(p[1]-a[1]))**2>840 for a in E0)]; P=E0+[(x,y,r.uniform(20,31),0) for x,y in P]
    img,on,s=pinesOn(img,P); wt=tones(noise(120,15,4,sx=.4),['#3d6d74','#47797f','#52868b'],6); sp=sm(.70,.73,noise(26,18,2,sx=2.4)); wt=mix(wt,bgr('#9fc0b8'),sp*.5); wt=wt*(1-.28*(sm(w-13,w,rv))[...,None]); img=mix(img,wt*(1-.25*s[...,None]),wat*(1-blur(on.astype(np.float32),.6)))
    for n,x,y,f in huts: img=paste(img,n,x,y,k=2/3*.66,sh=(7,9),flip=bool(f))
    if kind=='c': img=paste(img,'fort_0',400,900,k=2/3*.66,dim=.12,sh=(6,8))
    img=img*.95; out(img,'timber'+kind.upper())
def rgba(img,a,name,x0,y0,x1,y1): img=np.clip(img,0,255); q=np.dstack([img,np.clip(a,0,1)*255])[y0:y1,x0:x1].astype(np.uint8); cv2.imwrite(TP+name+'.png',q); print(name,q.shape)
def caps():   # the treetops that hide a gun: the forest's own pines, in two halves that pull apart; and the bare patch a tower or a gun pit stands on
    base=np.zeros((H,W,3),np.float32)+bgr('#2d4426'); r=np.random.RandomState(9)
    for n,P in (('capL',[(-34,-30),(-52,6),(-20,4),(-36,40),(-8,-46),(-10,34)]),('capR',[(30,-34),(52,2),(20,-2),(36,36),(8,18),(56,-30)])):
        L=[(400+x,1000+y,r.uniform(27,35),i*3) for i,(x,y) in enumerate(P)]; h,ID=bumps(L,pineR); on=h>-900; img,_,_=pinesOn(base,L); rgba(img*.95,blur(on.astype(np.float32),.6),n,300,900,500,1100)
    d=np.hypot(X-400,(Y-1000)*1.1)+(noise(38,61)-.5)*46; a=1-sm(78,92,d); g=mix(tones(noise(70,14),['#7f8142','#8b8c49','#989650'],4),tones(noise(60,44),['#8f7448','#9c8052','#a98c5c'],8),sm(.42,.5,noise(50,62))*(1-sm(50,70,d))); g=g*(1-.34*(1-sm(0,26,(X-400+90)*.6+(Y-1000+80)*.8-10)))[...,None]; g=g*(1-.3*sm(64,84,d))[...,None]; rgba(g*.95,a,'glade',290,890,510,1110)
def timberA(): forest('a')
def timberB(): forest('b')
def timberC(): forest('c')
HOLD={1:('timber',['#8f7448','#a08352','#ae9160'],'#46381f',.0),2:('daggers',['#c9d5da','#dbe4e5','#ebf0ec'],'#5d7684',.0),3:('canyon',['#c58f56','#d29d62','#dcab72'],'#6d3a24',.0),4:('aether',['#c9bda0','#d6cbae','#e2d8bd'],'#8392a4',.0),5:('gloom',['#4e4850','#5a535a','#675f66'],'#1c1a28',.0)}
def holdN(i,off={1:560,2:300,3:300,4:700,5:200}):
    global out; nm,C,ed,_=HOLD[i]; keep=[]; o0=out; out=lambda img,name,q=84: keep.append(img); globals()[nm](); out=o0; img=np.roll(keep[0],-off[i],0).astype(np.float32)
    edge=(396+16*np.sin(X/2/40+.8+i)+9*np.sin(X/2/17+i*2))*2+(noise(60,601+i,3)-.5)*22; d=edge-Y; on=1-sm(-2,2,d)
    dirt=tones(noise(120,603+i,4),C,5,.05); dk=bgr(C[0])*.84; dirt=mix(dirt,dk,sm(.60,.64,noise(44,604+i,3))*.35)
    if i==4:   # stone paving on the clouds, the same stone as the fortress
        gx,gy=X/2+4*np.sin(Y/90),Y/2; row=np.floor(gy/26); jx=((gx+row%2*21)%42); jy=gy%26; dirt=mix(dirt,bgr('#a2967c'),np.maximum(1-sm(.6,1.4,np.minimum(jx,42-jx)),1-sm(.6,1.4,np.minimum(jy,26-jy)))*.7)
    img=mix(img,bgr(ed),blur((1-sm(-2,2,d-16)).astype(np.float32),5)*.5); img=mix(img,bgr(ed),1-sm(-2,2,d-7)); img=mix(img,dirt,on)
    def pad(x,y,R):
        dd=np.hypot(X-(x+20)*2,Y-y*2)-R*2+(noise(30,605,2)-.5)*14; img[:]=mix(img,dk,(1-sm(-2,2,dd))*.7)
    for q in((180,524,32),(62,470,26),(312,456,21),(322,556,22),(256,592,20),(268,512,17)): pad(*q)
    g=finish(img)[:1360]; cv2.imwrite(O+f'hold{i}.webp',g,[cv2.IMWRITE_WEBP_QUALITY,84]); print('hold',i,g.shape,os.path.getsize(O+f'hold{i}.webp')//1024)
def holds():
    for i in HOLD: holdN(i)
for k in (sys.argv[1:] or ['timber','daggers','canyon','aether','gloom']): globals()[k]()
