import sys,asyncio,base64,io,shutil; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
shutil.copy(__file__.replace('.py','.html'),'/home/claude/w3/ranks.html'); O='/home/claude/cockpit-commander/art/ranks/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500])); await g.goto(f'http://127.0.0.1:{sv.server_port}/ranks.html'); await g.wait_for_function('window.ready',timeout=30000); S=Image.new('RGB',(1100,240),'#f3e2b8')
        for i in range(5):
            d=await g.evaluate('a=>shot(...a)',[f'r{i}',900,900]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').convert('RGBa').resize((220,220),Image.LANCZOS).convert('RGBA'); x.save(O+f'r{i}.webp',quality=92); S.paste(x,(i*220,10),x)
        S.save('/home/claude/r8/ranks.png'); await b.close()
asyncio.run(m())
