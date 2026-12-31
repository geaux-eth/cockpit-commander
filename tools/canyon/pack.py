# /tmp/cs (bossshoot.py) -> art/canyon/*.webp for the game: 3 px a game pixel at the size it's shown; and the steam jets, drawn frame by frame
import json,os,numpy as np,cv2; from PIL import Image
R='/home/claude/cockpit-commander/'; D=R+'art/canyon/'; ZL=.5; ZT=.52; ZG=.56; ZW=.66
L=lambda n,i=0:Image.open(f'/tmp/cs/{n}_{i}.png').convert('RGBA')
def rz(im,z,w=0,h=0):
    a=np.asarray(im).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; w=w or round(im.width*z/6)*6; h=h or round(im.height*z/6)*6; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],.01); return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def save(o,n,q=82): o.save(D+n+'.webp',quality=q,method=6); print(n,o.size,os.path.getsize(D+n+'.webp')//1000,'kB')
def sheet(n,N,cols,z,out,q=82):
    a=[rz(L(n,i),z) for i in range(N)]; w,h=a[0].size; o=Image.new('RGBA',(w*cols,h*-(-N//cols))); [o.paste(m,(i%cols*w,i//cols*h)) for i,m in enumerate(a)]; print('cell',w/3,h/3,end=' '); save(o,out,q)
sheet('csrl',4,4,ZL,'roll'); sheet('csg1',24,6,ZL,'g1'); sheet('cstw',8,4,ZT,'tower'); sheet('csg2',24,6,ZG,'g2'); sheet('wq',9,3,ZW,'wq'); sheet('w3',9,3,ZW,'w3'); sheet('w2',9,3,ZW,'w2')
for n,z,o in (('cslo',ZG,'loco'),('cscar',ZG,'car'),('wtA0',ZW,'w_tail'),('wg0',ZW,'w_gun'),('wb0',ZW,'w_big'),('wbar',ZW,'w_bar'),('we0',ZW,'w_eng'),('csmound',ZW,'mound')): im=rz(L(n),z); print('cell',im.width/3,im.height/3,end=' '); save(im,o)
im=rz(Image.open('/tmp/bs/wfuel_0.png').convert('RGBA'),ZW); print('cell',im.width/3,im.height/3,end=' '); save(im,'w_fuel')
b=L('pbomb'); b=b.crop(b.getbbox()); save(rz(b,.3),'bomb')
# the river trestle, wide enough for the whole screen
t=L('cstrack'); a=np.asarray(t); xs=np.flatnonzero(a[t.height//2-36:t.height//2+36,:,3].max(0)>200); P=11*30; X0=int(xs[0])+24; g=t.crop((X0,0,X0+P*4,t.height)); o=Image.new('RGBA',(P*8,t.height)); o.paste(g,(0,0)); o.alpha_composite(g,(P*4,0)); o=rz(o,ZG); print('cell',o.width/3,o.height/3,end=' '); save(o,'trestle')
# WARPATH's own line, one length of it (it repeats)
src=open(R+'tools/worlds/boss_scenes.py').read(); K=3; W,H=1080,1920; exec(src[src.index('def straight'):src.index('def rail')]); s=straight(); s=rz(s,ZW); print('cell',s.width/3,s.height/3,end=' '); save(s.convert('RGBA'),'line',80)
# pickups, 24 turns each, at the other power-ups' size
for n in ('Bbig','Brack','Bfire'):
    A=[np.asarray(L(n,i)) for i in range(24)]; m=np.max([x[...,3] for x in A],0); ys,xs=np.where(m>8); c=max(abs(ys-270).max(),abs(xs-270).max())+6; o=Image.new('RGBA',(132*24,132))
    for i in range(24): o.paste(rz(L(n,i).crop((270-c,270-c,270+c,270+c)),1,132,132),(132*i,0))
    save(o,'pu_'+n,86)
# a jet of steam blowing to the right: 3 frames opening, 6 that repeat, 4 dying away. 250 x 92 game px, 2.4 px each
w,h=600,220; r=np.random.RandomState(5); TX=2400
OV=400
def ns(cy,cx,H_=h,W_=TX+400): q=r.rand(int(H_/cy)+3,int(W_/cx)).astype(np.float32); q=np.hstack([q,q[:,:3]]); return cv2.resize(q,(W_,H_),interpolation=cv2.INTER_CUBIC)
N=ns(40,110)*.6+ns(18,46)*.3+ns(8,17)*.14-.52; k_=np.linspace(0,1,OV)[None]; N=np.hstack([N[:,TX:]*(1-k_)+N[:,:OV]*k_,N[:,OV:TX]]); Y,X=np.mgrid[0:h,0:w].astype(np.float32); u=X/w; F_=[]
def fr(ph,grow,die):
    n=N[:,(np.arange(w)-int(ph))%TX]; wd=(16+62*np.clip(u,0,1)**.8)*(1-.25*die); d=1-np.abs(Y-h/2)/wd+n*(.45+1.5*u+die*1.6)-np.clip((u-.72*grow)/.2,0,3)**2-die*(1.1-.35*u); d-=np.clip((u-.93)/.06,0,1)*2
    o=np.zeros((h,w,4),np.float32); e=cv2.dilate((d>0).astype(np.uint8),cv2.getStructuringElement(2,(5,5))); o[e>0]=(48,42,40,235)
    for t,c in ((0,(188,199,204)),(.24,(222,229,229)),(.5,(247,249,246))): o[d>t]=c+(250,)
    return Image.fromarray(np.clip(cv2.GaussianBlur(o,(0,0),.7),0,255).astype(np.uint8),'RGBA')
S=TX/6
F_=[fr(-S*(3-i)*.5,[.25,.55,.85][i],0) for i in range(3)]+[fr(S*i,1,0) for i in range(6)]+[fr(S*(6+i*.5),1,[.3,.6,.95,1.3][i]) for i in range(4)]
o=Image.new('RGBA',(w*3,h*5)); [o.paste(f,(i%3*w,i//3*h)) for i,f in enumerate(F_)]; save(o,'jet',78)
json.dump({k:open(f'/tmp/ground_cs{k}.txt').read().split(',') for k in (0,1,2,3)},open(R+'tools/canyon/land.json','w'))
