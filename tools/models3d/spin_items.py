# Renders each power-up as a full 360-degree spin (24 frames in a row) and the pause key, from the 3D models -> art/models/
OUT='/home/claude/cockpit-commander/art/models'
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
        N=24; C=112
        await g.evaluate('()=>{window.INK=3.6}')   # bolder outlines: these are seen small
        for k,i in {'P':'ammo','S':'armor','B':'bigbomb','H':'repair','F':'helmet'}.items():
            fr=[]
            for n in range(N):
                a=dec(await g.evaluate("([i,y])=>{const m=null;return shot(i,y,i==='bigbomb'?4:13,448,448)}",[i,360*n/N])); f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(C,C),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); fr.append(np.clip(f,0,255).astype(np.uint8))
            cv2.imwrite(OUT+f'/pu_{k}.webp',cv2.hconcat(fr),[cv2.IMWRITE_WEBP_QUALITY,86]); print(k)
        await g.evaluate('()=>{window.INK=2}'); a=dec(await g.evaluate('a=>shot(...a)',['pausekey',0,0,480,480])); y,x=np.where(a[...,3]>8); a=a[y.min():y.max()+1,x.min():x.max()+1]; f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(160,160),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); cv2.imwrite(OUT+'/pausekey.webp',np.clip(f,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,92])
        await b.close()
asyncio.run(main())
