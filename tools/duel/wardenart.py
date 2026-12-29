# the Warden's Star for each place, and the coin that stands for points. Writes art/warden/*.webp
import sys,asyncio,base64,io,os; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
O='/home/claude/cockpit-commander/art/warden/'; os.makedirs(O,exist_ok=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000); L=[]
        async def pic(k,a,y,pt,w=900,h=1100):
            x=Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>extra(...a)',[k,a,y,pt,w,h])).split(',')[1]))).convert('RGBA'); return x.crop(x.getbbox())
        def out(x,n,h): x=x.convert('RGBa').resize((round(x.width*h/x.height),h),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=90); print(n,x.size,os.path.getsize(O+n+'.webp')); L.append(x)
        for i in range(8): out(await pic('wd',i,-10,4),f'warden{i}',420)
        for m in ('compass','lamp'): out(await pic('wd',[0,m],-10,4),f'mid_{m}',420)
        for k,a,y,pt,n,h in (('fmap',0,-9,5,'b_map',420),('want',0,0,0,'b_want',460),('tin',0,-14,2,'b_tin',420),('sup',0,-6,3,'b_star',460)): out(await pic(k,a,y,pt,1100,1100),n,h)
        S=Image.new('RGB',(2700,960),'#cf9a5c'); q=10
        
        for n,x in enumerate(L):
            if n==7: q=10
            S.paste(x,(q,10+(n>6)*470),x); q+=x.width+14
        S.save('/tmp/w.jpg'); await b.close()
asyncio.run(m())
