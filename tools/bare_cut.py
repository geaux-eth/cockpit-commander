import cv2,numpy as np
from scipy import ndimage as nd
CH=dict(bear=[196,197,284,270,283,267,395,437,434,455,456,492,487,491,459],
 cock=[186,271,296,278,364,290,311,308,461,510,506,495,490,516,532,525,600,605,559,609,588,628,529,58,257,31],
 rac=[162,247,238,231,230,277,313,434,464,507,514,534,544,557,577,619,631,624,596,208,370,473])
OUT={}
for n in CH:
    z=np.load(f'{n}.npz'); c,L,bg=z['c'],z['L'],z['bg']; ar=np.bincount(L.ravel()); H,W=L.shape
    xs=nd.find_objects(L); keep=np.zeros(L.shape,bool)
    mid={'bear':(0,W),'cock':(55,W-20),'rac':(0,W-60)}[n]
    for i in range(1,L.max()+1):
        if ar[i]>60 and i not in CH[n]:
            s=xs[i-1]
            if n!='bear' and (s[1].start>W-75 or s[1].stop<30 and n=='cock'): continue
            keep|=L==i
    chair=np.isin(L,CH[n]); d=np.linalg.norm(c.astype(float)-bg,axis=2)
    dk=nd.distance_transform_edt(~keep); dc=nd.distance_transform_edt(~chair)
    small=(~keep)&(~chair)
    m=keep|(small&(dk<5.6)&(d>110))
    blk=(c.max(2)<=52)&(d>110)&~chair; disk=np.hypot(*np.mgrid[-5:6,-5:6])<=5; th=nd.binary_dilation(nd.binary_opening(blk,disk),disk,iterations=1)&blk; m|=th&(dk<34)&((n!='rac')|(np.arange(H)[:,None]<H*.4))
    claw=blk&(dk<9)&(np.arange(H)[:,None]>H*.86)&(dc>7); m|=claw
    # small holes inside him
    inv,k=nd.label(~m); a=np.bincount(inv.ravel())
    for i in range(1,k+1):
        if a[i]<90 or (d[inv==i].min()>110 and not chair[inv==i].any() and not (inv==i)[0].any()): m|=inv==i
    lab,k=nd.label(m); a=np.bincount(lab.ravel()); a[0]=0; m=lab==a.argmax()
    sm=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.7)>.5; m=(sm|keep)&(m|sm)
    # colour: darken whatever chair/backdrop bleed sits in the outline ring
    out=c.copy(); ring=m&~keep; lum=c.max(2); out[ring&(lum>70)]=(16,16,18)
    al=cv2.GaussianBlur(m.astype(np.float32),(0,0),.75); al=np.clip((al-.18)/.64,0,1)
    fill=~m; 
    idx=nd.distance_transform_edt(~m,return_indices=True)[1]; out=out[idx[0],idx[1]]
    r=np.dstack([out,(al*255).astype(np.uint8)]); ys,xx=np.where(al>.02); r=r[ys.min():ys.max()+1,xx.min():xx.max()+1]
    cv2.imwrite(f'bare_{n}.png',r); print(n,r.shape)
