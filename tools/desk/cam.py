import sys,asyncio,base64,io,shutil; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
shutil.copy(__file__.replace('cam.py','cam.html'),'/home/claude/w3/cam.html')
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/cam.html'); await g.wait_for_function('window.ready',timeout=30000); d=await g.evaluate('shot(900,900)'); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); x=x.crop(x.getbbox()); x=x.convert('RGBa').resize((240,round(240*x.height/x.width)),Image.LANCZOS).convert('RGBA'); x.save('/home/claude/cockpit-commander/art/desk/camera.webp',quality=92); print(x.size); q=Image.new('RGB',x.size,'#b98a55'); q.paste(x,(0,0),x); q.save('/home/claude/r7/cam.png'); await b.close()
asyncio.run(m())
