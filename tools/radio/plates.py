# wide metal plates from his plate drawing: corners kept, the plain metal run on between them, his paint chips put back at their own size
from PIL import Image; import numpy as np
p=Image.open('plate.webp').convert('RGBA'); a=np.array(p).astype(float); h,w=a.shape[:2]; c=62
def clean(ax):
    best=None
    for i in range(c,(w if ax else h)-c):
        v=a[:,i] if ax else a[i]; m=np.median(a[:,c:w-c],1) if ax else np.median(a[c:h-c],0); d=np.abs(v-m).sum()
        if best is None or d<best[0]: best=(d,i)
    return best[1]
X=clean(1)
def plate(W,H,name,chips):
    c2=60; o=np.zeros((H,W,4)); col=a[:,X]
    mid=np.median(a[45:h-45,110:w-110,:].reshape(-1,4),0)
    top=col[:c2]; bot=col[h-c2:]; o[:]=mid; o[:c2]=top[:,None]; o[H-c2:]=bot[:,None]
    row=np.array([np.median(a[50:h-50,x],0) for x in range(w)]); o[c2:H-c2,:c2]=row[None,:c2]; o[c2:H-c2,W-c2:]=row[None,w-c2:]
    o[:c2,:c2]=a[:c2,:c2]; o[:c2,W-c2:]=a[:c2,w-c2:]; o[H-c2:,:c2]=a[h-c2:,:c2]; o[H-c2:,W-c2:]=a[h-c2:,w-c2:]
    im=Image.fromarray(o.clip(0,255).astype('uint8')); r=Image.open('n_radio0.webp').convert('RGBA')
    for (box,xy) in chips: q=r.crop(box); im.paste(q,xy,q)
    im.save(name); print(name,im.size)
S=60/17
plate(int(250*S),int(118*S),'plC.png',[]); plate(int(350*S),int(118*S),'plD.png',[])
b=Image.new('RGB',(1400,900),(90,150,170))
for i,n in enumerate(('plC.png','plD.png')): q=Image.open(n); b.paste(q,(10,10+i*440),q)
b.save('/tmp/pl.png')
