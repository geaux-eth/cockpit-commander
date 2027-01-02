import asyncio,base64,http.server,threading,functools,sys,time
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve():
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/worlds')); threading.Thread(target=s.serve_forever,daemon=True).start(); return s.server_port
async def page(p,ss=1):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking','--js-flags=--max-old-space-size=3000']); g=await b.new_page(); g.set_default_timeout(300000)
    g.on('pageerror',lambda e:print('ERR',str(e)[:900])); g.on('console',lambda m:print('LOG',m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'favicon' not in m.text else None)
    await g.goto(f'http://127.0.0.1:{serve()}/pv.html?ss={ss}{"&nopl=1" if __import__("os").environ.get("NOPL") else ""}{"&tn=1" if __import__("os").environ.get("TN") else ""}'); await g.wait_for_function('window.ready',timeout=60000); return b,g
async def main():   # shoot.py out.png ss name:t1:t2 ...
    import cv2,numpy as np
    async with async_playwright() as p:
        b,g=await page(p,float(sys.argv[2])); R=[]
        for a in sys.argv[3:]:
            n,*ts=a.split(':')
            for t in ts:
                t0=time.time(); d=await g.evaluate('a=>shot(...a)',[n,float(t)]); im=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1); print(n,t,round(time.time()-t0,2),'s'); R.append(im)
        await b.close()
    h=int(__import__('os').environ.get('HH','900')); R=[cv2.resize(r,(int(r.shape[1]*h/r.shape[0]),h),interpolation=cv2.INTER_AREA) for r in R]
    if __import__('os').environ.get('BW'): R=[cv2.cvtColor(cv2.cvtColor(r,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR) for r in R]
    cv2.imwrite(sys.argv[1],np.hstack(R))
if __name__=='__main__': asyncio.run(main())
