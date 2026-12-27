import asyncio,base64,http.server,threading,functools,cv2,numpy as np,sys
from playwright.async_api import async_playwright
H='/home/claude/r3'
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=H)); threading.Thread(target=sv.serve_forever,daemon=True).start()
def dec(d):
    a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1); return a
async def page(p):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); g.on('console',lambda m:print(m.text[:200]) if m.type=='error' else 0)
    await g.goto(f'http://127.0.0.1:{sv.server_port}/m.html'); await g.wait_for_function('window.ready',timeout=20000); return b,g
async def main():
    async with async_playwright() as p:
        b,g=await page(p); S=2   # render at twice the drawing's size
        J={'interiorHot':(592,887,50,0,5.74/1*0+(443.5-300)/50),'interiorCold':(592,887,50,0,(443.5-300)/50),'gear':(120,120,50,0,0),'stump':(140,120,50,-.3,0),'socket':(120,120,50,0,0)}
        for k,(w,h,u,cx,cz) in J.items(): cv2.imwrite(f'boss/{k}.png',dec(await g.evaluate('a=>top_(...a)',[k,w*S,h*S,u*S,cx,cz,0,5])))
        for r in range(8): cv2.imwrite(f'boss/rk{r}.png',dec(await g.evaluate('a=>top_(...a)',['rocket',120,330,70,0,0,r*22.5+10,5])))
        for k in ('sightO','sightI','lockO','lockI'): cv2.imwrite(f'boss/{k}.png',dec(await g.evaluate('a=>top_(...a)',[k,256,256,88,0,0,0,6])))
        for n in range(24): cv2.imwrite(f'boss/ri{n}.png',dec(await g.evaluate('a=>spin_(...a)',['rocket',336,336,n*15,12,7,1])))
        await b.close()
if __name__=='__main__': asyncio.run(main())
