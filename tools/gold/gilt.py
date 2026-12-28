# the Golden Gunner's gold: bodywork only. Glass, tires, propeller blades, ink and the N badge stay. The same sums run in the game (gilt() in master.html).
import numpy as np
R=[(0,(0x6b,0x43,0x0c)),(.22,(0x96,0x62,0x14)),(.42,(0xc8,0x8c,0x22)),(.62,(0xe9,0xb4,0x3c)),(.84,(0xff,0xdb,0x7a)),(1.01,(0xff,0xf0,0xbe))]
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def gilt(a):
    f=a[...,:3].astype(np.float32)/255; r,g,b=f[...,0],f[...,1],f[...,2]; l=.3*r+.59*g+.11*b; mx=f.max(2); mn=f.min(2); sat=(mx-mn)/np.maximum(mx,1e-3)
    navy=ss(.015,.06,b-r); ink=ss(.13-.08*navy,.24-.12*navy,l); glass=navy*ss(.46,.56,l); rubber=(1-navy)*(1-ss(.30,.40,sat))*(1-ss(.30,.40,l)); k=ink*(1-glass)*(1-rubber)
    m=(a[...,3]>128)&(k>.8); med=np.median(l[m]) if m.any() else .5; p=np.log(.58)/np.log(np.clip(med,.2,.85)); v=np.clip(l,1e-3,1)**p
    G=np.stack([np.interp(v,[q[0] for q in R],[q[1][c] for q in R]) for c in range(3)],-1); o=a.copy(); o[...,:3]=np.clip(a[...,:3]*(1-k[...,None])+G*k[...,None],0,255); return o
