# the ring of fire for the photo desk: 24 drawings, one loop, turning clockwise, see-through -> art/desk/ring.webp (5 x 5 cells of 900 x 440, the last one empty; the hole is two thirds of the height)
import sys; sys.argv=['x']; sys.path.insert(0,'/home/claude/cockpit-commander/tools/duel'); import fire,numpy as np,cv2; from PIL import Image
CW,CH=900,440; ZW,ZH=CW*2,CH*2; Y,X=np.mgrid[0:ZH,0:ZW].astype(np.float32); U=1.26; fire.X=(X-ZW/2)/ZH*2*U; fire.Y=.03-(Y-ZH/2)/ZH*2*U; fire.W,fire.H=ZW,ZH; fire.PX=ZH/2/U
S=Image.new('RGBA',(5*CW,5*CH))
for n in range(24):
    o=fire.fireC(n/24); o=np.concatenate([np.clip(o[...,:3],0,255),np.clip(o[...,3:],0,1)*255],2).astype(np.uint8); f=Image.fromarray(o,'RGBA').convert('RGBa').resize((CW,CH),Image.LANCZOS).convert('RGBA'); a=np.asarray(f)[...,3]; e=max(a[:,0].max(),a[:,-1].max()); print(n,'edge',e,end=' ',flush=True); S.paste(f,(n%5*CW,n//5*CH))
S.save('/home/claude/cockpit-commander/art/desk/ring.webp',quality=78,method=6)
import os; print(os.path.getsize('/home/claude/cockpit-commander/art/desk/ring.webp')//1024,'KB'); b=Image.new('RGB',S.size,'#33201a'); b.paste(S,(0,0),S); b.resize((1800,880)).save('/home/claude/r7/ring.png')
