# Orpington's message card in flight: the grey name strip becomes his shirt's green and gets taller. strip.py -> n_form.webp
import re,base64,io,sys; from PIL import Image; import numpy as np
s=open('/home/claude/cockpit-commander/master.html').read()
src=re.search(r"UIK\.n_form = 'data:image/webp;base64,([^']+)'",open(sys.argv[1]).read() if len(sys.argv)>1 else s)[1]
a=np.array(Image.open(io.BytesIO(base64.b64decode(src))).convert('RGBA')).astype(float)
o=re.search(r"ORP_CUT = '(data:image/\w+;base64,)([^']+)'",s); p=np.array(Image.open(io.BytesIO(base64.b64decode(o[2]))).convert('RGBA')).reshape(-1,4)
g=p[(p[:,3]>250)&(p[:,1]>p[:,0]+18)&(p[:,1]>p[:,2]+12)][:,:3]; q,n=np.unique(g//6,axis=0,return_counts=True); green=g[(g//6==q[n.argmax()]).all(1)].mean(0); print('shirt green',green.round(),len(g))
ADD=30; cut=33; mid=np.concatenate([a[cut-11:cut][::-1],a[cut-11:cut],a[cut-11:cut][::-1]])[:ADD]; b=np.concatenate([a[:cut],mid,a[cut:]])
r=b[...,:3]; H=b.shape[0]; ys,xs=np.mgrid[:H,:b.shape[1]]; box=(ys>=14)&(ys<=52+ADD)&(xs>=15)&(xs<=803)
grey=np.array([100.,118,126]); cream=np.array([247.,223,178]); core=b[30:50,100:700,:3].reshape(-1,3); grey=np.median(core,0); 
t=np.clip(((r-cream)*(grey-cream)).sum(-1)/((grey-cream)**2).sum(),0,1.25); dark=r.sum(-1)<170; m=box&~dark
L=(r.sum(-1)/grey.sum()); new=np.where(t[...,None]>=.75,green*(1+(L[...,None]-1)*.55),cream*(1-t[...,None])+green*t[...,None]); w=np.where(t<.18,0,1)[...,None]*m[...,None]
b[...,:3]=r*(1-w)+np.clip(new,0,255)*w; im=Image.fromarray(b.clip(0,255).astype('uint8')); print(im.size); im.save('/tmp/n_form2.webp',quality=92,method=6); im.save('/tmp/n_form2.png')
