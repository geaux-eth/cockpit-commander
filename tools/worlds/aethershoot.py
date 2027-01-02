# python3 timbershoot.py <out dir> [names...] : each piece cut out exactly (magenta and green), at 45 px a unit then halved to 30 (3 px per game pixel)
import asyncio,base64,cv2,numpy as np,sys,os; import shoot; from playwright.async_api import async_playwright
PU=int(os.environ.get('PU','30')); O=sys.argv[1]; only=sys.argv[2:]; os.makedirs(O,exist_ok=True)
async def m():
    async with async_playwright() as p:
        port=shoot.serve(); P={}
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for bg in ('%23ff00ff','%2300ff00'):
            g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500])); await g.goto(f'http://127.0.0.1:{port}/ab.html?bg={bg}&pu={PU}'); await g.wait_for_function('window.ready',timeout=60000); P[bg]=g
        items=await g.evaluate('window.items')
        for n,(N,wu,hu,oz) in items.items():
            if only and n not in only: continue
            for i in range(N):
                I=[]
                for bg in P: d=await P[bg].evaluate(f"shot('{n}',{i})"); I.append(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1).astype(np.float32))
                A,B=I; Z=np.array([255,-255,255],np.float32); al=np.clip(1-((A-B)*Z).sum(-1)/(3*255*245/255.),0,1); al[al>.97]=1; al[al<.03]=0; pm=(A-np.array([255,0,255])*(1-al[...,None])); w,h=round(wu*PU),round(hu*PU); pm=cv2.resize(pm,(w,h),interpolation=cv2.INTER_AREA); a=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA); rgb=pm/np.maximum(a[...,None],.02); cv2.imwrite(f'{O}/{n}_{i}.png',np.dstack([np.clip(rgb,0,255),a*255]).astype(np.uint8))
            print(n,N,end=' ',flush=True)
        await b.close()
asyncio.run(m())
