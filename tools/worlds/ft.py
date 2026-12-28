import asyncio,base64,cv2,numpy as np,sys; import shoot; from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto(f'http://127.0.0.1:{shoot.serve()}/ft.html?ss=2&fov={sys.argv[1]}'); await g.wait_for_function('window.ready',timeout=60000); d=await g.evaluate("shot('fort',0,1,0,0)"); cv2.imwrite('/home/claude/r8/fort.png',cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)); await b.close()
asyncio.run(m())
