import sys
from sim import *; from look import *
V=[('over',dict(axis=(.35,.75,.55),fric=.6,L=4.1)),('over',dict(axis=(.8,.5,.35),fric=.6,L=4.1,depth=.6)),
('hook',dict(L=4.3,cs=.12)),('hook',dict(L=4.3,cs=.12,jo=6)),('hook',dict(L=4.3,cs=.12,jo=-6)),('hook',dict(L=4.3,cs=.1,bs=.25,axis=(-.1,-1,-.1))),('hook',dict(L=4.6,cs=.15,bs=.35,jo=10)),('hook',dict(L=4.6,cs=.15,bs=.35,jo=-12))]
i=int(sys.argv[1]); r=run(V[i][0],secs=9,**V[i][1]); np.savez(f'v{i}.npz',X=r[0],F=r[1],s=r[2],band=r[3],N=r[4]); im,_=shot(*r,ss=150); im.save(f'v{i}.png')
