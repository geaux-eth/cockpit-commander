# the picked ace wings and the Blazing Wings pin -> art/duel
import sys; sys.argv=['x']; from fire import *; from PIL import Image
D='/home/claude/cockpit-commander/art/duel/'
def im(a): q=Image.fromarray(np.concatenate([a[...,:3],a[...,3:]*255],2).astype(np.uint8),'RGBA'); return q.crop(q.getbbox())
S=asyncio.run(shots([['gw',i,1200,520,5.9,0] for i in range(1,8)]))
for i,a in enumerate(S,1):
    q=im(a); q.save(OUT+f'g{i}.png')
    if i<5: q.resize((330,round(330*q.height/q.width)),3).save(D+f'wings{i}.webp',quality=92); print(i,q.size)
F=[Image.fromarray(o,'RGBA') for o in np.load(OUT+'c.npy')]; b=[f.getbbox() for f in F]; x=(min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)); F=[f.crop(x).resize((460,round(460*(x[3]-x[1])/(x[2]-x[0]))),3) for f in F]
F[0].save(D+'blazeBurn.webp',save_all=True,append_images=F[1:],duration=42,loop=0,quality=68,method=4); import os; print('pin',F[0].size,os.path.getsize(D+'blazeBurn.webp')//1024,'KB'); Image.open(D+'wings0.webp').size
q=Image.fromarray(np.load(OUT+'c.npy')[8],'RGBA').crop(x); q.resize((460,F[0].height),3).save(D+'blaze.webp',quality=92)
