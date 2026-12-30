# python3 mapshoot.py <scene> <out.png> [w h ss line fov] : the scene cut out exactly (rendered on magenta and on green)
import asyncio,base64,cv2,numpy as np,sys; import shoot; from playwright.async_api import async_playwright
a=sys.argv; n,out=a[1:3]; w,h=int(a[3]),int(a[4]); ss,line=a[5],a[6]; ex=a[7] if len(a)>7 else ''
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); I=[]; port=shoot.serve()
        for bg in ('%23ff00ff','%2300ff00'):
            g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:600])); g.on('console',lambda e:e.type=='error' and print('CON',e.text[:900])); await g.goto(f'http://127.0.0.1:{port}/ms.html?ss={ss}&line={line}&w={w}&h={h}&bg={bg}{ex}'); await g.wait_for_function('window.ready',timeout=60000); d=await g.evaluate(f"shot('{n}')"); I.append(cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1).astype(np.float32)); await g.close()
        A,B=I; Z=np.array([255,-255,255],np.float32); al=np.clip(1-((A-B)*Z).sum(-1)/(3*255*245/255.),0,1); al[al>.97]=1; al[al<.03]=0; rgb=(A-np.array([255,0,255])*(1-al[...,None]))/np.maximum(al[...,None],.05); cv2.imwrite(out,np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8)); await b.close()
asyncio.run(m())
