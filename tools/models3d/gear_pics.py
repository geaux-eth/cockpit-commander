# Remakes the pilots' gear pictures and the model shop's small pictures from the 3D models: gear_pics.py jacket,case,...
import sys,asyncio,base64,http.server,threading,functools,cv2,numpy as np
from playwright.async_api import async_playwright
H='/home/claude/cockpit-commander/tools/models3d'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=H)); threading.Thread(target=sv.serve_forever,daemon=True).start()
dec=lambda d:cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text) if m.type=='error' else None)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready')
        for i in sys.argv[1].split(','):
            a=dec(await g.evaluate('a=>shot(...a)',[i,None,None,900,700])); y,x=np.where(a[...,3]>8); a=a[y.min():y.max()+1,x.min():x.max()+1]; q=min(300/a.shape[1],150/a.shape[0]); f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(round(a.shape[1]*q),round(a.shape[0]*q)),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); cv2.imwrite('/home/claude/cockpit-commander/art/models/gear_'+i+'.webp',np.clip(f,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,90]); print(f.shape)
            from PIL import Image
            t=dec(await g.evaluate('a=>shot(...a)',[i,None,None,640,480])); Image.fromarray(cv2.cvtColor(t,cv2.COLOR_BGRA2RGBA)).resize((240,180),Image.LANCZOS).save('/home/claude/cockpit-commander/model-shop/t/'+i+'.webp',quality=88)
        await b.close()
asyncio.run(main())
