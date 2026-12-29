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
        out(await pic('coin',0,-22,8,700,700),'coin',120)
        S=Image.new('RGB',(2300,460),'#f0dfb6'); q=10
        for x in L: S.paste(x,(q,10),x); q+=x.width+14
        S.crop((0,0,q,460)).save('/tmp/w.jpg'); await b.close()
asyncio.run(m())
