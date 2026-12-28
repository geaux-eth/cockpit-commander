# each ace: his aircraft, the quiet set, the full-colour set
import asyncio,base64,cv2,numpy as np,sys; sys.argv=['x']; from fire import *; from PIL import Image
def im(a,w=None): p=np.concatenate([a[...,:3],a[...,3:]*255],2).astype(np.uint8); q=Image.fromarray(p,'RGBA'); return q.crop(q.getbbox())
S=asyncio.run(shots([['aw',[i,s],1200,520,5.6,0] for i in range(6) for s in(1,0)])); D='/home/claude/cockpit-commander/art/duel/'
for i in range(6): im(S[2*i]).save(OUT+f'q{i}.png'); im(S[2*i+1]).save(OUT+f'f{i}.png')
w=Image.new('RGB',(3*640,2*620),'#efdcb4')
for i in range(6):
    x,y=(i%3)*640,(i//3)*620
    for j,f in enumerate((f'q{i}',f'f{i}')): a=Image.open(OUT+f+'.png'); a=a.resize((500,round(500*a.height/a.width)),3); w.paste(a,(x+70,y+20+j*190),a)
w.save('/tmp/s2.jpg',quality=92)
