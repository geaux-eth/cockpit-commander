# the photo desk's moving backgrounds: 48 drawings of a world, the last 8 dissolving into the first 8, so 40 go round without a cut -> lf/<world>_<sq|dc>/00.png. lp.txt = banners, lq.txt = squares
import asyncio,base64,sys,os,time,cv2,numpy as np; from lshoot import page
from playwright.async_api import async_playwright
P=eval(open('lp.txt').read()); Q=eval(open('lq.txt').read())
async def m():
    async with async_playwright() as p:
        b,g=await page(p,1.1)
        for n in sys.argv[1:]:
            for k in ('sq','dc'):
                c=(P if k=='dc' else Q)[n]; a,z,fv,px,py=c[:5]; os.makedirs(f'lf/{n}_{k}',exist_ok=True); t0=time.time(); F=[]
                for i in range(48):
                    d=await g.evaluate('a=>shot(...a)',[n,a+(z-a)*i/47,fv,px,py]); im=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); s=im.shape[1]/1152
                    if k=='dc': im=im[int(c[6]*s):int((c[6]+406.6)*s)]; im=cv2.resize(im,(1020,360),interpolation=cv2.INTER_AREA)
                    else: im=im[:,int(216*s):int(936*s)]; im=cv2.resize(im,(512,512),interpolation=cv2.INTER_AREA)
                    F.append(im)
                for i in range(40): w=max(0,1-(i+.5)/8); cv2.imwrite(f'lf/{n}_{k}/{i:02d}.png',cv2.addWeighted(F[i],1-w,F[40+i],w,0) if w>0 else F[i])
                print(n,k,round(time.time()-t0),'s',flush=True)
        await b.close()
asyncio.run(m())
