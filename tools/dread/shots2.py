from film import *; import cv2,numpy as np
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'film2.html'); im=[]
        async def sh(): im.append(cv2.imdecode(np.frombuffer(base64.b64decode(await g.evaluate('__shot()')),np.uint8),1))
        await g.evaluate("for(let i=0;i<60*30;i++)__one()"); await sh(); await g.evaluate("window.__game.tray(true);for(let i=0;i<40;i++)__one()"); await sh()
        await g.evaluate("window.__god=0;const F=window.__game.F;F.crew[F.cur].hp=2;F.crew[1].hp=3;window.__game.tray(false);for(let i=0;i<70;i++)__one();F.crew[F.cur].hp=2;window.__game.say('Good flying. Keep the pressure on.',4);for(let i=0;i<50;i++){F.inv=1;__one()}"); await sh()
        await g.evaluate("(()=>{window.__god=1;const G=window.__game;G.clearRadio();for(let i=0;i<60*150&&!G.F.air;i++)__one()})()")
        for n in (24,60,40,55,60,50,60,24,60,120): await g.evaluate(f"for(let i=0;i<{n};i++)__one()"); await sh()
        print(g.errs[:3]); im=[cv2.resize(i,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA) for i in im]
        while len(im)%7: im.append(im[0]*0)
        cv2.imwrite('/tmp/s.png',np.vstack([np.hstack(im[k:k+7]) for k in range(0,len(im),7)])); await b.close()
asyncio.run(main())
