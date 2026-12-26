# the one-of-a-kind Nibbles that stand in a scene of their own: figure (with see-through outside) + the scene with him taken out
import cv2,numpy as np
from PIL import Image
K=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)); out=[]
for n,th in ((2471,70),(4567,80),(4635,70),(8426,60),(3491,70),(4479,80),(4676,0),(7677,60)):
    im=np.array(Image.open(f'site/p/{n}.webp').convert('RGB')); I=im.astype(int)
    if th>0: wall=(im.max(2)<th)
    elif th==0: wall=im.min(2)>200
    else: wall=I[...,1]>I[...,0]+8
    wall=cv2.morphologyEx(wall.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); free=1-wall; ff=np.pad(free,1,constant_values=1); ff[-2:,:]=0
    if n==3491: ff[600:,[0,-1]]=0; ff[600:,1:3]=0; ff[600:,-3:-1]=0
    if n==4635: ff[520:,[0,1,2,-1,-2]]=0
    if n==4676: ff[640:,[0,1,-1,-2]]=0
    k,l=cv2.connectedComponents(ff,connectivity=4); bg=(l==l[0,0])[1:-1,1:-1]; fig=(~bg).astype(np.uint8)
    k,l,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(fig,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))); 
    keep=[i for i in range(1,k) if st[i,4]>(60000 if n in(4676,7677) else 1500)]; fig=np.isin(l,keep).astype(np.uint8)
    if n==7677:
        navy=((I[...,2]>I[...,1]+12)&(I[...,0]>=I[...,1]-6)).astype(np.uint8); q=np.pad(navy,1,constant_values=1); q[-2:,:]=0; _,l=cv2.connectedComponents(q,connectivity=4); fig[(l==l[0,0])[1:-1,1:-1]]=0; fig=cv2.morphologyEx(fig,cv2.MORPH_OPEN,K(3)); k,l,st,_=cv2.connectedComponentsWithStats(fig); fig=(l==1+np.argmax(st[1:,4])).astype(np.uint8)
    hole=cv2.dilate(fig,K(9))
    if n==8426:
        for d in range(0,52,4): hole|=np.roll(np.roll(hole,4,1),1,0)
        hole=cv2.dilate(hole,K(8))
    s=cv2.resize(im,(512,512),interpolation=cv2.INTER_AREA); h=(cv2.resize(hole,(512,512),interpolation=cv2.INTER_NEAREST)>0).astype(np.uint8); back=cv2.resize(cv2.inpaint(s,h,6,cv2.INPAINT_TELEA),(1024,1024),interpolation=cv2.INTER_CUBIC); back[hole==0]=im[hole==0]
    H=hole>0; yy,xx=np.mgrid[0:1024,0:1024]
    if n==8426:   # a plain sky: every row its own colour, his drop shadow included in what goes
        g=np.array([im[y,4] for y in range(1024)]); back=np.repeat(g[:,None],1024,1).astype(np.uint8)
    if n==4635:   # the full moon carries on behind him
        moon=(np.abs(I-np.array(im[150,560])).sum(2)<40)&~H; p=np.argwhere(moon); e=cv2.findContours(cv2.morphologyEx(moon.astype(np.uint8),cv2.MORPH_CLOSE,K(5)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]; q=np.vstack([c[:,0] for c in e]); skyc=(np.abs(I-np.array(im[20,20])).sum(2)<40).astype(np.uint8); q=q[(cv2.dilate(skyc,K(4))[q[:,1],q[:,0]]>0)&(cv2.dilate(hole,K(8))[q[:,1],q[:,0]]==0)]
        A=np.c_[2*q,np.ones(len(q))]; b=(q**2).sum(1); (cx,cy,c0),*_=np.linalg.lstsq(A,b,rcond=None); R0=np.sqrt(c0+cx*cx+cy*cy); print('moon',cx,cy,R0); ins=(xx-cx)**2+(yy-cy)**2<R0*R0
        sky=np.repeat(np.array([im[y,4] if y<520 else im[y,1019] for y in range(1024)])[:,None],1024,1); back=im.copy(); back[H]=sky[H]; back[H&ins]=im[150,560]
    if n==3491:   # the rays run in to where they meet
        best=None
        for cy in range(500,1700,20):
            for cx in (492,512,532):
                an=((np.arctan2(yy-cy,xx-cx)+np.pi)/(2*np.pi)*720).astype(int)%720; v=(~H&(yy<520)); o=I[...,1]; sm=np.bincount(an[v],o[v],720); ct=np.bincount(an[v],minlength=720); s2=np.bincount(an[v],o[v]**2,720); e=(s2-sm*sm/np.maximum(ct,1)).sum()/v.sum()
                if best is None or e<best[0]: best=(e,cx,cy)
        _,cx,cy=best; print('rays',best); an=((np.arctan2(yy-cy,xx-cx)+np.pi)/(2*np.pi)*1440).astype(int)%1440; v=~H&(yy<620); col=np.zeros((1440,3)); 
        for k2 in range(1440):
            t=im[v&(an==k2)]
            col[k2]=np.median(t,0) if len(t)>8 else -1
        ok=[k2 for k2 in range(1440) if col[k2,0]>=0]; col=np.array([col[min(ok,key=lambda j:min(abs(j-k2),1440-abs(j-k2)))] for k2 in range(1440)])
        back=im.copy(); back[H]=col[an][H]
    Image.fromarray(np.dstack([im,fig*255])).save(f'site/cut/solo-{n}.webp',quality=94,method=6,exact=True); Image.fromarray(back).save(f'site/cut/scene-{n}.webp',quality=88,method=6)
    o=back.copy(); f2=im.copy(); f2[fig==0]=(255,0,255); out.append(np.hstack([f2,o])[::2,::2])
Image.fromarray(np.vstack([np.hstack(out[:4]),np.hstack(out[4:])])).resize((2400,600)).save('v.png')
