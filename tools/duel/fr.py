import asyncio,base64,sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/loop.html'); await g.wait_for_function('window.ready',timeout=30000)
        for n in range(48):
            d=await g.evaluate('a=>shot(...a)',[n*7.5,0]); open(f'f/{n:02d}.png','wb').write(base64.b64decode(d.split(',')[1]))
        await b.close()
asyncio.run(m())
