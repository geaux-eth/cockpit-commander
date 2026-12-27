import cv2,numpy as np
D='/home/claude/cockpit-commander/art/brief/seat/'
for n,f in (('bear','bear_front_v2_src.png'),('cock','cock_front_src.png'),('rac','rac_front_src.png')):
    im=cv2.imread(D+f); print(n,im.shape); w=im.shape[1]//6
    c=im[:,2*w-10:3*w+14].copy(); bg=np.median(c[:6].reshape(-1,3),0); d=np.linalg.norm(c.astype(float)-bg,axis=2)
    a=(d>90)
    ys,xs=np.where(a); c=c[ys.min()-4:ys.max()+5,xs.min()-4 if xs.min()>4 else 0:xs.max()+5]; d=np.linalg.norm(c.astype(float)-bg,axis=2)
    lum=c.max(axis=2); m=((lum>52)&(d>110)).astype(np.uint8)
    k,L,st,ce=cv2.connectedComponentsWithStats(m,connectivity=4)
    np.savez(f'{n}.npz',c=c,L=L,bg=bg); rng=np.random.default_rng(3); col=rng.integers(60,255,(k,3)); col[0]=0
    v=col[L].astype(np.uint8); v=cv2.resize(v,None,fx=3,fy=3,interpolation=cv2.INTER_NEAREST)
    for i in range(1,k):
        if st[i,4]>60: cv2.putText(v,str(i),(int(ce[i][0]*3)-12,int(ce[i][1]*3)+5),0,.55,(0,0,0),4); cv2.putText(v,str(i),(int(ce[i][0]*3)-12,int(ce[i][1]*3)+5),0,.55,(255,255,255),1)
    cv2.imwrite(f'L_{n}.png',v)
