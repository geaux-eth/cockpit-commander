# livelook.py <build> <out.jpg> <w>x<h> "js to run at 6s" t1,t2..(seconds after) : photographs one moment
import asyncio,sys,base64,cv2,numpy as np; from playwright.async_api import async_playwright; from livetest import page
async def m():
    async with async_playwright() as p:
        w,h=map(int,sys.argv[3].split('x')); b,g=await page(p,sys.argv[1],w,h); R=[]
        await g.evaluate("([j,h])=>{T.mode='test';T.hi=h;while(T.g.t<4)T.upd(1/60);T.g.cd=99;while(T.g.t<6)T.upd(1/60);eval(j)}",[sys.argv[4],h*2])
        for t in map(float,sys.argv[5].split(',')):
            r=await g.evaluate('t=>{while(T.g.t<6+t)T.upd(1/60);T.draw();return T.st.c.toDataURL("image/jpeg",.92)}',t); R.append(cv2.imdecode(np.frombuffer(base64.b64decode(r.split(',')[1]),np.uint8),1))
        await b.close(); H=900; cv2.imwrite(sys.argv[2],np.hstack([cv2.resize(x,(int(x.shape[1]*H/x.shape[0]),H),interpolation=cv2.INTER_AREA) for x in R]))
asyncio.run(m())
