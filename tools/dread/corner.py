from film import *; import cv2,numpy as np
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'film2.html'); rows=[]
        await g.evaluate("for(let i=0;i<60*30;i++)__one()")
        for k in range(3):
            r=[]
            for hp in (1,.5,0):
                v=await g.evaluate(f"(()=>{{const G=window.__game,F=G.F;window.__god=0;G.clearRadio();F.crew.forEach(c=>{{c.down=false;c.hp=c.maxhp||c.hp}});F.cur={k};const c=F.crew[{k}],m=c.maxhp||c.max||5;c.hp=Math.max(1,Math.round(m*{hp}));for(let i=0;i<45;i++){{F.inv=2;c.hp=Math.max(1,Math.round(m*{hp}));__one()}}return [Object.keys(c).join(),c.hp,m]}})()")
                im=cv2.imdecode(np.frombuffer(base64.b64decode(await g.evaluate('__shot()')),np.uint8),1); h,w=im.shape[:2]; r.append(im[int(h*.78):,:int(w*.42)])
            print(v[1:]); rows.append(np.hstack(r))
        print(g.errs[:3]); cv2.imwrite('/tmp/s.png',np.vstack(rows)); await b.close()
asyncio.run(main())
