import asyncio,base64,sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *
J=[('ringback',420,260,3.9,30,0,8),('ringfront',420,260,3.9,30,0,8),('ringall',420,360,4.2,60,0,7)]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/jobs.html'); await g.wait_for_function('window.ready',timeout=30000)
        for j in J: open(f'm_{j[0]}.png','wb').write(base64.b64decode((await g.evaluate('a=>shot(...a)',list(j))).split(',')[1]))
        await b.close()
asyncio.run(m())
