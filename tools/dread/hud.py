import asyncio,cv2,numpy as np
from rend import *
from collections import deque
OUT='/home/claude/r3/hud/'; import os; os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await page(p)
        for t in ('cock','bear','rac'):
            for k in ('arch','cowl','skin'): cv2.imwrite(OUT+f'{k}_{t}.png',dec(await g.evaluate('a=>front_(...a)',[f'{k}_{t}',900,900,150,8])))
        for k in ('dialB','needle'): cv2.imwrite(OUT+k+'.png',dec(await g.evaluate('a=>front_(...a)',[k,900,900,320,8,0])))
        await b.close()
if len(__import__('sys').argv)<2: asyncio.run(main())
# the pilots, cut from their own pictures (flat backdrop)
for t,i in (('cock',1358),('bear',1189),('rac',1654)):
    a=cv2.imread(f'/home/claude/full/p/{i}.png'); a=cv2.resize(a,(720,720),interpolation=cv2.INTER_AREA if a.shape[0]>720 else cv2.INTER_CUBIC); m=np.zeros((722,722),np.uint8); q=a.copy()
    for pt in [(x,y) for x in (2,717) for y in range(2,600,40)]: cv2.floodFill(q,m,pt,(0,0,0),(9,)*3,(9,)*3,4|cv2.FLOODFILL_FIXED_RANGE|cv2.FLOODFILL_MASK_ONLY|(255<<8))
    al=255-m[1:-1,1:-1]; al=cv2.GaussianBlur(cv2.erode(al,np.ones((3,3))),(0,0),.8); cv2.imwrite(OUT+f'pfp_{t}.png',np.dstack([a,al])); print(t,a.shape,(al>128).mean())
S=[]
for n in ('arch_cock','cowl_cock','skin_bear','dialB','needle','pfp_cock','pfp_bear','pfp_rac'):
    a=cv2.imread(OUT+n+'.png',-1); f=a[...,3:]/255.; S.append(cv2.resize((a[...,:3]*(f if 'pfp' in n else 1)+np.array([150,140,60])*(1-f)).clip(0,255).astype(np.uint8),(450,450),interpolation=cv2.INTER_AREA))
cv2.imwrite('/tmp/h.png',np.vstack([np.hstack(S[:4]),np.hstack(S[4:])]))
