# cuts GEAUX's Dreadnought drawing into parts and builds what shows once each one is gone. All in the drawing's own pixels (592 x 887)
import cv2,numpy as np,json,os
B='/home/claude/r3/boss/'; H,W=887,592; O=B+'parts/'; os.makedirs(O,exist_ok=True)
rd=lambda n:cv2.imread(B+n+'.png',-1).astype(np.float32)
def clean_key(a):   # leftover pink from the backdrop
    b,g,r,al=[a[...,k] for k in range(4)]; m=(np.minimum(b,r)-g>38)&(b>85)&(r>85); yy,xx=np.mgrid[:H,:W]; m&=~((abs(xx-292)<46)&(yy>600)&(yy<672)); a[...,3][m]=0; return a
S={k:clean_key(rd(k)) for k in('clean','dam','crit')}
def poly(p,soft=1):
    m=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(m,[np.round(np.array(p,np.float32)*4).astype(np.int32)],255); return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
mir=lambda p:[(583-x,y) for x,y in p]
EN=[[(22,262),(134,268),(134,318),(127,322),(126,338),(100,337),(22,345)],[(22,380),(110,386),(139,388),(139,432),(131,436),(131,463),(105,453),(22,460)],[(42,498),(100,503),(149,505),(150,550),(144,554),(146,581),(122,572),(42,580)]]
TL=[(190,16),(218,16),(222,30),(222,14),(247,14),(253,42),(264,53),(270,64),(268,80),(261,92),(259,109),(246,115),(228,119),(205,111),(191,94),(187,70),(194,50),(190,36)]
TC=[(264,203),(269,197),(283,197),(289,204),(289,226),(294,226),(294,204),(300,197),(314,197),(319,204),(319,231),(331,241),(335,258),(329,278),(311,291),(292,295),(272,291),(255,278),(249,258),(254,240),(264,231)]
BL=[(200,633),(216,637),(233,651),(241,675),(241,696),(231,711),(215,717),(198,750),(185,757),(168,753),(163,742),(150,738),(140,724),(158,700),(160,684),(159,676),(164,662),(180,644)]
FL=[(136,8),(168,8),(168,30),(177,142),(169,152),(161,146),(158,136),(146,148),(120,132),(105,150),(66,172),(50,137),(78,100),(88,72),(120,52),(143,46)]
A1=[(292,50),(312,60),(316,78),(325,92),(327,113),(341,128),(353,155),(353,168),(342,180),(325,167),(292,159),(258,167),(241,180),(230,168),(231,155),(243,128),(257,113),(259,92),(267,78),(272,60)]
A2=[(241,180),(258,167),(292,159),(325,167),(342,180),(359,200),(368,222),(364,240),(379,262),(384,290),(378,311),(362,322),(345,308),(320,295),(292,290),(264,295),(240,307),(222,322),(206,312),(199,290),(204,265),(219,241),(215,222),(224,200)]
A3=[(222,322),(240,307),(264,295),(292,290),(320,295),(345,308),(362,322),(376,345),(384,370),(385,390),(377,411),(358,425),(345,409),(320,398),(292,394),(262,398),(240,409),(226,425),(207,411),(199,390),(201,365),(209,343)]
A4=[(226,425),(240,409),(262,398),(292,394),(320,398),(345,409),(358,425),(367,450),(369,485),(363,515),(355,532),(335,512),(292,501),(250,512),(228,534),(221,515),(214,485),(217,450)]
HA=[(246,421),(251,417),(333,417),(338,421),(338,499),(333,505),(251,505),(246,499)]
P={}
for i,e in enumerate(EN): P[f'e{i}']=e; P[f'e{i+3}']=mir(e)
P.update(fl=FL,fr=mir(FL),tl=TL,tr=mir(TL),tc=TC,bl=BL,br=mir(BL),a1=A1,a2=A2,a3=A3,a4=A4,h=HA)
M={k:poly(v) for k,v in P.items()}
for k in ('a1',): M[k]*=(1-np.maximum(M['tl'],M['tr']))
M['a2']=M['a2']*(1-0); M['a4']=np.clip(M['a4'],0,1)
over=lambda d,s:None
def comp(dst,src,mask=None):   # src over dst (both straight-alpha float BGRA)
    a=src[...,3:]/255*(1 if mask is None else mask[...,None]); da=dst[...,3:]/255; oa=a+da*(1-a); rgb=(src[...,:3]*a+dst[...,:3]*da*(1-a))/np.maximum(oa,1e-4); return np.dstack([rgb,oa*255])
def place(canvas,im,cx,cy,sc,rot=0,flip=False,vis=None):
    im=im.copy(); im[...,:3]*=im[...,3:]/255
    if flip: im=im[:,::-1]
    h,w=im.shape[:2]; A=cv2.getRotationMatrix2D((w/2,h/2),rot,sc); A[0,2]+=cx-w/2; A[1,2]+=cy-h/2
    if sc<1: k=max(1,int(round(1/sc))); im=cv2.blur(im,(k,k)) if k>1 else im
    q=cv2.warpAffine(im,A,(W,H),flags=cv2.INTER_LINEAR); a=q[...,3:]; q=np.dstack([np.where(a>1,q[...,:3]*255/np.maximum(a,1),0),a[...,0]]); return comp(canvas,q,vis)
stump,socket=rd('stump'),rd('socket'); ihot,icold=[cv2.resize((lambda a:np.dstack([a[...,:3]*a[...,3:]/255,a[...,3]]))(rd(k)),(W,H),interpolation=cv2.INTER_AREA) for k in('interiorHot','interiorCold')]
rng=np.random.default_rng(4)
# the opening along her back, with splintered plank ends left round the edge
op=np.clip(M['a1']+M['a2']+M['a3']+M['a4'],0,1); op=cv2.morphologyEx(op,cv2.MORPH_CLOSE,np.ones((9,9)))
lim=poly([(150,52),(440,52),(440,540),(150,540)]); op*=lim
cs,_=cv2.findContours((op>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cs,key=len)[:,0,:].astype(np.float32); n=len(c)
cen=np.stack([np.full(n,292.),np.clip(c[:,1],120,470)],1); d=cen-c; d/=np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1); jag=[]; i=0; out=False
while i<n:
    # mostly a rough edge, with a snapped board end sticking in every so often
    if out: 
        w=int(rng.integers(7,12)); L=rng.uniform(8,17)
        for t,q in((0,1.5),(1,L*rng.uniform(.75,1)),(int(w*.45),L*.62),(int(w*.6),L),(w,1.5)): jag.append(c[(i+t)%n]+d[(i+t)%n]*q)
        i+=w+2; out=False
    else: jag.append(c[i]+d[i]*rng.uniform(1,3.2)); i+=int(rng.integers(7,13)); out=rng.random()<.3
hole=poly(jag); edge=np.clip(poly(jag)*0,0,1); ln=np.zeros((H*4,W*4),np.uint8); cv2.polylines(ln,[np.round(np.array(jag)*4).astype(np.int32)],True,255,13,cv2.LINE_AA); ln=cv2.resize(ln,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
INK=np.array([17,19,24],np.float32)
arms=np.clip(sum(M[f'e{i}'] for i in range(6)),0,1)
def planks(cols,vert=True):   # flat deck boards in the drawing's own browns
    a=np.zeros((H,W,4),np.float32); yy,xx=np.mgrid[:H,:W]; k=((xx+ (yy-440)*0)//17).astype(int); C=np.array(cols,np.float32)[k%len(cols)]; a[...,:3]=C; a[...,3]=255; l=(xx%17<2.2); a[l,:3]=[28,34,48]; return a
BR=[(46,84,126),(40,74,112),(52,92,136)]
def base(kind,hot):
    a=S[kind].copy(); own=a.copy()
    # under the flags: nothing. under the arms: the hull's iron rim ends there and splintered boards stick out
    a[...,3]*=1-np.clip(M['fl']+M['fr'],0,1); a[...,3]*=1-arms
    # stern turrets: the finished drawing already shows one empty mount (top right); use it for both
    cr=S['crit']; tr=np.clip(M['tr'],0,1); a=comp(a*np.dstack([np.ones((H,W,3)),1-tr]),cr,tr); fl=cr[:,::-1]; fl=np.roll(fl,-(W-1-583),axis=1); tl=M['tl']; a=comp(a*np.dstack([np.ones((H,W,3)),1-tl]),fl,tl)
    # bow turrets: boards, then the rim, then a mount
    for side in (0,1):
        m=M['br' if side else 'bl']; q=lambda p:mir(p) if side else p
        hull=poly(q([(150,600),(166,664),(200,742),(214,770),(300,770),(300,600)])); a=a*np.dstack([np.ones((H,W,3)),1-m]); a=comp(a,planks(BR),m*hull)
        rim=np.zeros((H*4,W*4),np.uint8); L=np.array(q([(161,628),(172,668),(190,712),(214,758)]),np.float32)*4; cv2.polylines(rim,[L.astype(np.int32)],False,255,72,cv2.LINE_AA); r1=cv2.resize(rim,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; rim[:]=0; cv2.polylines(rim,[L.astype(np.int32)],False,255,44,cv2.LINE_AA); r2=cv2.resize(rim,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
        ik=np.zeros((H,W,4),np.float32); ik[...,:3]=INK; ik[...,3]=255; st=ik.copy(); st[...,:3]=[88,84,84]; a=comp(a,ik,r1*m); a=comp(a,st,r2*m); a=place(a,socket,583-205 if side else 205,682,.36*1.0)
    # her back: open, showing the insides
    I=(ihot if hot else icold); I=np.dstack([np.where(I[...,3:]>1,I[...,:3]*255/np.maximum(I[...,3:],1),0),I[...,3]])
    fill=planks(BR); a=comp(a,fill,op); a=comp(a,I,hole); ik=np.zeros((H,W,4),np.float32); ik[...,:3]=INK; ik[...,3]=255; a=comp(a,ik,ln)
    rimo=np.zeros((H*4,W*4),np.uint8); cv2.polylines(rimo,[np.round(c*4).astype(np.int32)],True,255,18,cv2.LINE_AA); rimo=cv2.resize(rimo,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; a=comp(a,ik,rimo*lim)
    # a soft inner shadow so the hole reads as deep
    sh=cv2.GaussianBlur(1-hole,(0,0),9); a[...,:3]*=(1-.62*np.clip(sh*1.6-.15,0,1)*hole)[...,None]
    # the canopy, its ring and the flag brackets sit over all that
    keep=poly([(200,540),(250,510),(292,500),(335,510),(383,540),(383,620),(200,620)])*(1-M['a4']); a=comp(a,own,keep)
    k,lab,st,_=cv2.connectedComponentsWithStats((a[...,3]>20).astype(np.uint8)); big=1+np.argmax(st[1:,4]); a[...,3]*=cv2.dilate((lab==big).astype(np.uint8),np.ones((3,3)))   # no scraps left floating
    return a
save=lambda n,a:cv2.imwrite(O+n+'.webp',np.clip(a,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,95])
for k in ('clean','dam','crit'): save('hull_'+k,base(k,1))
# the captain's seat once he has bailed out: dark cockpit, an empty leather seat back
e=base('crit',1); m=poly([(254,612),(262,603),(276,597),(292,596),(308,597),(322,604),(330,614),(333,650),(324,664),(292,671),(260,664),(252,650)]); f=np.zeros((H,W,4),np.float32); f[...,:3]=[22,30,46]; f[...,3]=255; e=comp(e,f,m)
ik=f.copy(); ik[...,:3]=INK; st=f.copy(); st[...,:3]=[58,92,140]; st2=f.copy(); st2[...,:3]=[44,72,112]
rr=lambda x0,y0,x1,y1,r:poly([(x0+r,y0),(x1-r,y0),(x1,y0+r),(x1,y1),(x0,y1),(x0,y0+r)]); e=comp(e,ik,rr(266,616,318,668,10)*m); e=comp(e,st,rr(270,620,314,668,8)*m); e=comp(e,ik,rr(273,642,311,645,1)*m); e=comp(e,st2,rr(273,645,311,664,1)*m)
save('hull_empty',e)
# caps under the middle turret: his red cap, finished where the turret stood, with a mount on it
def undertc(a):
    m=M['tc']; f=np.zeros((H,W,4),np.float32); f[...,:3]=[52,50,200]; f[...,3]=255; a=comp(a*np.dstack([np.ones((H,W,3)),1-m]),f,m); arc=np.zeros((H*4,W*4),np.uint8); pts=np.array([(232,231),(246,224),(264,219),(292,216),(320,219),(338,224),(352,231)],np.float32); 
    cv2.polylines(arc,[(pts*4).astype(np.int32)],False,255,20,cv2.LINE_AA); arc=cv2.resize(arc,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; ik=np.zeros((H,W,4),np.float32); ik[...,:3]=INK; ik[...,3]=255; a=comp(a,ik,arc*m); return place(a,socket,292,258,.42)
def underh(a):   # under the hatch: a square hole in the cap with the firebox glowing in it
    I=ihot; I=np.dstack([np.where(I[...,3:]>1,I[...,:3]*255/np.maximum(I[...,3:],1),0),I[...,3]]); m=M['h']; return comp(a*np.dstack([np.ones((H,W,3)),1-m]),I,m)
info={}
def cut(n,src,m,under=None):
    a=src.copy(); 
    if under is not None: a=under(a)
    a[...,3]*=m; ys,xs=np.where(a[...,3]>4); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1; save(n,a[y0:y1,x0:x1]); info[n]=[int(x0),int(y0),int(x1-x0),int(y1-y0)]
for k in P:
    for v in ('clean','dam'):
        u=undertc if k=='a2' else underh if k=='a4' else None; cut(f'{k}_{v}',S[v],M[k],u)
json.dump(info,open(O+'info.json','w'))
for i,(x,y) in enumerate([(120,302),(126,419),(137,538)]):   # splintered boards where an engine was, only as far in as the arm reached
    for sd in (0,1):
        a=place(np.zeros((H,W,4),np.float32),stump,583-x if sd else x,y,.42,flip=bool(sd)); m=cv2.dilate(M[f'e{i+3*sd}'],np.ones((3,3))); mm=np.ones((H,W),np.float32); 
        e=[136,141,151][i]; 
        if sd: mm[:,:583-e]=0
        else: mm[:,e:]=0
        cut(f's{i+3*sd}_clean',a,mm)
json.dump(info,open(O+'info.json','w'))
gear=rd('gear'); cv2.imwrite(O+'gear.webp',cv2.resize(gear,(80,80),interpolation=cv2.INTER_AREA).astype(np.uint8))
# look: whole, half apart, bare
def bg(a):
    f=a[...,3:]/255; return (a[...,:3]*f+np.array([150,140,60])*(1-f)).astype(np.uint8)
def look(hull,parts,v='clean'):
    a=cv2.imread(O+f'hull_{hull}.webp',-1).astype(np.float32)
    for k in [f's{i}' for i in range(6) if f'e{i}' not in parts]+list(parts):
        v0=v; v='clean' if k[0]=='s' else v0
        x,y,w,h=info[f'{k}_{v}']; p=cv2.imread(O+f'{k}_{v}.webp',-1).astype(np.float32); q=np.zeros((H,W,4),np.float32); q[y:y+h,x:x+w]=p; a=comp(a,q); v=v0
    return bg(a)
ORD=['e0','e1','e2','e3','e4','e5','a1','a2','a3','a4','h','tl','tr','tc','bl','br','fl','fr']
if __name__=='__main__':
    full=look('clean',ORD); d=np.abs(full.astype(int)-bg(S['clean']).astype(int)).max(-1); print('whole ship vs his drawing: pixels off by >40:',(d>40).sum())
    cv2.imwrite('/tmp/b.png',np.hstack([full,look('dam',['e1','e2','e4','a1','a2','a4','tc','tr','br'],'dam'),look('crit',[])]))
