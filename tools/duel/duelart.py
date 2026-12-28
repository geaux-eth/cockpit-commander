# pictures for the duels, medals and cabinet. Writes art/duel/*.webp
import sys,asyncio,base64,io,os; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
O='/home/claude/cockpit-commander/art/duel/'; os.makedirs(O,exist_ok=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        async def pic(k,a,y,pt,w=900,h=900):
            x=Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>extra(...a)',[k,a,y,pt,w,h])).split(',')[1]))).convert('RGBA'); return x.crop(x.getbbox())
        def out(x,n,h=None,w=None,q=88):
            r=(h/x.height) if h else w/x.width; x=x.convert('RGBa').resize((round(x.width*r),round(x.height*r)),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=q); print(n,x.size)
        for i in range(6): out(await pic('ace',i,-38,24),f'ace{i}',w=420)
        for i in range(6): out(await pic('ace',i,180,89.9),f'top{i}',w=260)
        for i in range(8): out(await pic('medal',i,-10,3,700,900),f'medal{i}',h=300)
        C=[['#c0392b','#f5e6c8'],['#3f6b3c','#e9f0c9'],['#3d5f83','#eef1ea'],['#8f5b30','#efb14a'],['#e3b233','#fff8e2'],['#4d3a63','#d9c4ee']]
        for i,c in enumerate(C): out(await pic('wings',c,0,0),f'wings{i}',w=260)
        for n,pt in(('cabRoom',10),('cabClose',0)): out(await pic('cab',0,0,pt,1500,1900),n,h=1500 if n=='cabClose' else 620)
        await b.close()
asyncio.run(m())
