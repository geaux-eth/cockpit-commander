import sys,asyncio,base64,io; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        for k in ('ace','he','bo'):
            for pl in (0,1):
                for n,y,pt in (('q',-38,24),('t',180,89.9)):
                    x=Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>extra(...a)',[k,2,y,pt,1000,1000,pl])).split(',')[1]))).convert('RGBA'); x.crop(x.getbbox()).save(f'/tmp/pl_{k}{pl}{n}.png')
        await b.close()
asyncio.run(m())
