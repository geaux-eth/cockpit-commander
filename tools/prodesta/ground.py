"""Prodesta's ground (mission 7): a brick works seen from above, painted by the rule of Dec 31: flat shapes, clean edges, two or three tones, light from the upper left, flat shadows, no blur. The buildings are the map's own (tools/worlds/works.js), set down on it.
One scale: 3.76 px a meter. A rail line is 1.5 m wide (6 px), a worker's house 8 m (28 px), a saw-tooth hall 30 x 48 m, a stack 29 m tall. 400 x 1120 in the game, loops on itself."""
import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/cockpit-commander/tools/gloom'); import ground as G
from ground import P,Z,W,H,GW,GH,rgb,noise,smooth,shift,grow,shrink; from PIL import Image
S='/home/claude/cockpit-commander/tools/prodesta/src/'
G.C.update(e0='#7d6a58',e1='#8a7661',e2='#97836c',e3='#a4917a',pv='#8b8379',pv2='#968e83',pv3='#7e766d',ln='#6e665f',sh='#4b4150',bl='#6a5a4b',sl='#5b4a3e',ir='#4d484b',ir2='#9a948c',cn0='#3f5058',cn1='#4a5f67',cn2='#5b737a',ed='#a39a8b',ed2='#6c645c',gr0='#66693f',gr1='#767a4b',soot='#675a50')
def ribbon(s,pts,w):
    Q=np.array(pts,float); m=s.new(); d=np.gradient(Q,axis=0); d/=np.hypot(*d.T)[:,None]; n=np.stack([-d[:,1],d[:,0]],1)*w/2; s.poly(m,list(Q+n)+list((Q-n)[::-1])); return m
def curve(pts,n=24):
    P0=[pts[0]]+list(pts)+[pts[-1]]; o=[]
    for a,b,c,d in zip(P0[:-3],P0[1:-2],P0[2:-1],P0[3:]):
        a,b,c,d=map(np.array,(a,b,c,d)); o+=[tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in np.linspace(0,1,n,endpoint=False)]
    return o+[tuple(pts[-1])]
def rails(s,r,pts):
    C=curve(pts); Q=np.array(C); d=np.hypot(*(Q[1:]-Q[:-1]).T); T=np.concatenate([[0],np.cumsum(d)]); f=lambda t:np.array([np.interp(t,T,Q[:,0]),np.interp(t,T,Q[:,1])]); s.put(ribbon(s,C,12.5),'e0'); s.put(ribbon(s,C,10.5),'bl'); m=s.new()
    for t in np.arange(1.5,T[-1],3.3): a,b=f(t-1),f(t+1); u=(b-a)/np.hypot(*(b-a)); n=np.array([-u[1],u[0]]); p=f(t); s.poly(m,[p-n*4.3-u*.75,p+n*4.3-u*.75,p+n*4.3+u*.75,p-n*4.3+u*.75])
    s.put(m,'sl'); dd=np.gradient(Q,axis=0); dd/=np.hypot(*dd.T)[:,None]; n=np.stack([-dd[:,1],dd[:,0]],1)
    for k in(-2.7,2.7): s.put(ribbon(s,Q+n*k+[.5,.7],1.0),'ir'); s.put(ribbon(s,Q+n*k,.85),'ir2')
def pave(s,r,x0,y0,x1,y1,q=14):   # a yard of big stone slabs: some lighter, some darker, a few cracked
    m=s.new(); s.poly(m,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]); s.put(grow(m,1.2),'ed2'); s.put(m,'pv'); a,b,l=s.new(),s.new(),s.new()
    for j,y in enumerate(np.arange(y0,y1,q)):
        s.poly(l,[(x0,y-.3),(x1,y-.3),(x1,y+.3),(x0,y+.3)])
        for x in np.arange(x0-(q*.7 if j%2 else 0),x1,q*1.5):
            c=min(x1,x+q*1.5); x_=max(x,x0); k=r.rand(); s.poly(l,[(x-.3,y),(x+.3,y),(x+.3,y+q),(x-.3,y+q)]) if x>x0 else None
            if c>x_ and k<.34: s.poly(a if k<.17 else b,[(x_,y),(c,y),(c,min(y1,y+q)),(x_,min(y1,y+q))])
    s.put(a,'pv2',m); s.put(b,'pv3',m); s.put(l,'ln',m,.55); return m
def paint(o,seed,name):
    s=P(); r=np.random.RandomState(seed); s.im[:]=rgb(G.C['e1']); n=noise(120,90,seed); s.put(n>.55,'e2'); s.put(n<.42,'e0'); s.put(noise(60,40,seed+1)>.66,'e3')
    s.put(noise(50,46,seed+3)>.69,'gr0'); s.put(noise(50,46,seed+3)>.72,'gr1')
    for pts,w in o['canal']:   # the works' canal: a stone lip, flat water, his spindles of light
        C=curve(pts); s.put(shift(ribbon(s,C,w+9),1.5,2.5),'sh',al=.35); s.put(ribbon(s,C,w+9),'ed'); s.put(ribbon(s,C,w+5),'ed2'); m=ribbon(s,C,w); s.put(m,'cn1'); n=noise(70,40,seed+8); s.put(n>.55,'cn2',m); s.put(n<.42,'cn0',m); Q=np.array(C); s.put(m&(1-shift(m,4,5)),'cn0'); g=s.new()
        for _ in range(46): p=Q[r.randint(len(Q))]; x,y,L=p[0]+r.uniform(-.38,.38)*w,p[1]+r.normal(0,8),r.uniform(2,5); s.poly(g,[(x-L,y),(x-L*.2,y-.7),(x+L,y+.1),(x+L*.1,y+.7)])
        s.put(g,'ed',m,.7)
    for q in o['yard']: pave(s,r,*q)
    for pts in o['rail']: rails(s,r,pts)
    for x,y,w,h in o.get('bridge',[]): m=s.new(); s.poly(m,[(x-w/2,y-h/2),(x+w/2,y-h/2),(x+w/2,y+h/2),(x-w/2,y+h/2)]); s.put(shift(m,3,5),'sh',al=.45); s.put(m,'ed2'); q=s.new(); [s.poly(q,[(X,y-h/2+1.4),(X+2.6,y-h/2+1.4),(X+2.6,y+h/2-1.4),(X,y+h/2-1.4)]) for X in np.arange(x-w/2+.6,x+w/2-2,3.3)]; s.put(q,'b2')
    for x,y,R_ in o.get('soot',[]): m=s.new(); s.poly(m,smooth([(x+np.cos(a)*R_*r.uniform(.7,1.2),y+np.sin(a)*R_*.8*r.uniform(.7,1.2)) for a in np.linspace(0,6.283,12)[:-1]])); s.put(m,'soot'); s.put(shrink(m,3.5),'sl',al=.5)
    im=cv2.resize(s.im,(GW*3,GH*3),interpolation=cv2.INTER_AREA).astype(np.float32); K=3
    def each(a,x,y,f):
        h,w=a.shape[:2]; x0,y0=int(round(x*K-w/2)),int(round(y*K-h/2))
        for oy in(-GH*K,0,GH*K):
            a0,a1=max(0,y0+oy),min(GH*K,y0+oy+h); c0,c1=max(0,x0),min(GW*K,x0+w)
            if a0<a1 and c0<c1: f(np.s_[a0:a1,c0:c1],np.s_[a0-y0-oy:a1-y0-oy,c0-x0:c1-x0])
    pcs=[]; cast=np.zeros((GH*K,GW*K),np.float32)
    for n,x,y,*e in ([] if 'bare' in sys.argv else sorted(o['put'],key=lambda q:q[2])):
        a=np.asarray(Image.open(S+n+'.png').convert('RGBA')).copy(); ys,xs=np.where(a[...,3]>8); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
        if e and e[0]: a=np.asarray(Image.fromarray(a).rotate(e[0],expand=True,resample=Image.BICUBIC)).copy()
        pcs.append((a,x,y)); hh=dict(stk=26,stk2=30,furn=24,cog=18,shed=12,shed2=12,tank=13,crane=20,hou=8,hou2=8,loco=4,ore=3).get(n.split('_')[0],2); al=a[...,3].astype(np.float32)/255
        for u in np.linspace(0,1,max(2,hh)):   # a flat shadow lying away from the light, as long as the thing is tall
            def f(D,Q): cast[D]=np.maximum(cast[D],al[Q])
            each(al,x+hh*.62*u,y+hh*.80*u,f)
    c=(cast>.5).astype(np.float32)[...,None]; im=im*(1-c*.42)+rgb(G.C['sh']).astype(np.float32)*c*.42
    for a,x,y in pcs:
        col=a[...,2::-1].astype(np.float32); al=a[...,3:].astype(np.float32)/255; g=col.mean(2,keepdims=True); col=(g+(col-g)*.78); col=col*.80+np.array([92,104,116],np.float32)*.20   # quieter than what flies over it
        def f(D,Q): im[D]=im[D]*(1-al[Q])+col[Q]*al[Q]
        each(a,x,y,f)
    im=cv2.resize(im,(GW*2,GH*2),interpolation=cv2.INTER_AREA); g=np.random.RandomState(9).rand(GH*2//3+2,GW*2//3+2).astype(np.float32); im=np.clip(im+(cv2.resize(g,(GW*2,GH*2))-.5)[...,None]*5,0,255).astype(np.uint8)
    if 'bare' in sys.argv: cv2.imwrite('/home/claude/worlds/pr_bare.png',im); import json; json.dump([list(q) for q in o['put']],open('/home/claude/worlds/pr_put.json','w')); return im
    cv2.imwrite(f'/home/claude/cockpit-commander/art/grounds/{name}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,86]); return im
PD0=dict(canal=[([(196,-60),(200,60),(176,180),(150,300),(168,430),(206,560),(214,700),(190,830),(176,960),(196,1060),(200,1180),(176,1300)],46)],
  yard=[(20,40,142,300),(262,330,392,560),(30,640,150,900),(256,880,384,1086)],
  rail=[[(246,-60),(250,60),(240,180),(222,300),(232,430),(262,600),(272,700),(246,830),(232,960),(246,1060),(250,1180),(240,1300)],[(8,-60),(9,300),(7,620),(9,900),(8,1180),(8,1300)]],
  bridge=[(190,118,78,20),(182,508,82,18),(200,758,80,20)],soot=[(330,120,40),(70,560,30),(330,770,44),(60,980,38)],
  put=[('shed_0',82,150),('stk2_0',46,272),('stk_0',82,276),('stk2_0',118,272),('furn_0',330,96),('coal_0',368,190),('coal_0',288,176),('tank_0',300,256),('tank_0',356,262),('rub_0',386,306),
    ('cog_0',326,392),('shed2_0',330,500),('stk_0',280,450),('stk_0',376,450),('hou_0',30,360),('hou2_0',66,372),('hou_0',102,356),('hou2_0',34,436),('hou_0',72,452),('hou2_0',108,440),('hou_0',136,498),
    ('crane_0',244,862,90),('shed2_0',58,700),('stk2_0',128,690),('shed2_0',60,860),('tank_0',126,846),('furn_0',330,690),('coal_0',356,800),('coal_0',300,812),('rub_0',384,620),
    ('shed_0',320,980),('stk_0',276,1060),('stk2_0',312,1068),('stk_0',350,1060),('hou2_0',34,960),('hou_0',72,948),('hou2_0',110,966),('hou_0',40,1030),('hou2_0',80,1040),('hou_0',118,1030),('rub_0',140,1090),
    ('loco_0',241,172,4),('ore_0',245,150,4),('ore_0',247,132,2),('ore_0',249,114,2),('ore_0',250,96),('ore_0',250,78),('loco_0',246,838,12),('ore_0',251,816,14),('ore_0',256,796,14),('ore_0',261,776,14),('ore_0',265,756,12)])
# his own yard, in the middle of the works: the canal goes round it, the ore line runs in across the stones. Same top and bottom edges as PD0, so it drops in anywhere
PDY=dict(canal=[([(196,-60),(200,60),(172,165),(104,258),(54,345),(36,440),(34,560),(36,690),(52,790),(120,870),(176,960),(196,1060),(200,1180),(176,1300)],46)],
  yard=[(68,404,388,716),(20,40,142,230),(256,900,384,1086)],rail=[[(246,-60),(250,60),(240,180),(222,300),(226,430),(230,560),(228,700),(230,830),(232,960),(246,1060),(250,1180),(240,1300)],[(8,-60),(9,300),(7,620),(9,900),(8,1180),(8,1300)]],
  bridge=[(190,118,78,20)],soot=[(330,300,34),(300,800,36),(90,960,30)],put=[q for q in PD0['put'] if not 330<q[2]<880 and not(q[0]=='tank_0' and q[2]>200)]+[('coal_0',330,300),('tank_0',110,840-560+30),('hou_0',340,770),('hou2_0',372,782),('hou_0',306,786)])
if __name__=='__main__' and 'yard' in sys.argv:
    sys.argv.append('bare'); import shutil,json; shutil.move('/home/claude/worlds/pr_put.json','/tmp/pp.json'); shutil.move('/home/claude/worlds/pr_bare.png','/tmp/pb.png'); paint(PDY,5,'prY'); shutil.move('/home/claude/worlds/pr_bare.png','/home/claude/worlds/pr_yard.png'); shutil.move('/home/claude/worlds/pr_put.json','/home/claude/worlds/pr_puty.json'); shutil.move('/tmp/pp.json','/home/claude/worlds/pr_put.json'); shutil.move('/tmp/pb.png','/home/claude/worlds/pr_bare.png'); sys.exit()
if __name__=='__main__': im=paint(PD0,5,'pr0'); cv2.imwrite('/tmp/pr0.jpg',np.hstack([im[:1120],im[1120:]]))
