# render.py world world ... -> f/<world>/0000.jpg (colour, 720x1280, 30 fps)
import asyncio,base64,sys,os,time,cv2,numpy as np; from shoot import page
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b,g=await page(p,1.4)
        for n in sys.argv[1:]:
            D=await g.evaluate('n=>dur(n)',n); os.makedirs(f'f/{n}',exist_ok=True); t0=time.time(); N=round(D*30)
            for i in range(N):
                o=f'f/{n}/{i:04d}.jpg'
                if os.path.exists(o): continue
                d=await g.evaluate('a=>shot(...a)',[n,i/30,.97]); im=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); cv2.imwrite(o,cv2.resize(im,(720,1280),interpolation=cv2.INTER_AREA),[1,95])
            print(n,N,round(time.time()-t0),'s',flush=True)
        await b.close()
asyncio.run(main())
