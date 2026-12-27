import asyncio
from rend import *
async def main():
    async with async_playwright() as p:
        b,g=await page(p)
        for t in ('cock','bear','rac'):
            a=dec(await g.evaluate('a=>front_(...a)',[f'bar_{t}',1100,300,200,9])).astype(np.float32); y,x=np.where(a[...,3]>8); a=a[y.min():y.max()+1,x.min():x.max()+1]; print(t,a.shape); w=340; hh=round(a.shape[0]*w/a.shape[1]); a=cv2.resize(a,(w,hh),interpolation=cv2.INTER_AREA); a[...,:3]*=255/np.maximum(a[...,3:],1); cv2.imwrite(f'hud/bar_{t}.webp',np.clip(a,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,94])
        await b.close()
asyncio.run(main())
