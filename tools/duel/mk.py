import asyncio,base64,sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *
J=[('bridge',540,600,5.4,90,0,6),('gun',380,420,3.8,90,180,6),('guntop',380,420,3.8,90,180,6),('raft',460,340,4.6,48,0,6),('raftfront',460,340,4.6,48,0,6)]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:300]))
        g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/jobs.html'); await g.wait_for_function('window.ready',timeout=30000)
        for j in J: open(f'm_{j[0]}.png','wb').write(base64.b64decode((await g.evaluate('a=>shot(...a)',list(j))).split(',')[1]))
        await b.close()
asyncio.run(m())
