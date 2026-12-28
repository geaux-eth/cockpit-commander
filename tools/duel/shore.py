import numpy as np, cv2
# the far shore: painted bands, no outlines, big because the convoy is big
W,H=1080,1500; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def edge(y0,a,ph): t=X/W*2*np.pi; return y0+a*(np.sin(t*1.1+ph)*1+.5*np.sin(t*2.3+ph*2)+.22*np.sin(t*5.1+ph))
im=np.zeros((H,W,4),np.float32)
def put(m,c,al=1.): m=np.clip(m,0,1)[...,None]*al; im[...,:3]=im[...,:3]*(1-m)+np.array(c,np.float32)*m; im[...,3:]=np.maximum(im[...,3:],m) if al==1 else im[...,3:]+(1-im[...,3:])*m
A=lambda e:(e-Y)+.5
put(A(edge(1370,40,.5)),[13,160,165]); put(A(edge(1275,32,.8)),[46,177,174]); put(A(edge(1210,26,1.0)),[112,203,188]); put(A(edge(1160,24,1.1)),[246,212,136]); put(A(edge(985,34,1.6)),[147,163,62])
# the road the convoy is heading for
c=540+0*Y; w=112-np.clip((1160-Y)/1160,0,1)*10+6*np.sin(Y/60); road=np.clip(w-np.abs(X-c-26*np.sin((1000-np.minimum(Y,1000))/260)),0,1)*np.clip(1175-Y,0,1); put(road,[203,170,118]); 
for s in(-44,44): put(road*np.clip(9-np.abs(X-c-s-26*np.sin((1000-np.minimum(Y,1000))/260)),0,1),[180,146,98])
g=np.random.default_rng(5); dk=np.array([78,122,70.])
for (bx,by,br) in [(120,760,120),(250,860,85),(70,900,80),(960,800,130),(840,890,80),(1020,640,120),(150,480,150),(320,560,80),(900,420,140),(780,520,75),(120,180,150),(960,130,150),(300,250,80)]:
    m=np.zeros((H,W),np.float32)
    for k in range(9): a=k/9*6.283; q=br*.55; m=np.maximum(m,np.clip(br*.42*g.uniform(.85,1.15)-np.hypot(X-bx-np.cos(a)*q,(Y-by-np.sin(a)*q*.72)),0,1))
    m=np.maximum(m,np.clip(br*.62-np.hypot(X-bx,(Y-by)/.8),0,1)); put(m,dk)
    m2=np.zeros((H,W),np.float32)
    for k in range(6): a=k/6*6.283+.4; q=br*.3; m2=np.maximum(m2,np.clip(br*.26*g.uniform(.85,1.1)-np.hypot(X-bx+br*.1-np.cos(a)*q,(Y-by+br*.16-np.sin(a)*q*.7)),0,1))
    put(m2,dk*1.0+np.array([18,22,-6]))
o=np.dstack([im[...,2],im[...,1],im[...,0],im[...,3]*255]); cv2.imwrite('b2/lp/shore.png',np.clip(o,0,255).astype(np.uint8))
