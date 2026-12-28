import asyncio,sys,json,threading,functools,http.server
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
def serve(d):
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=d)); threading.Thread(target=sv.serve_forever,daemon=True).start(); return sv.server_port
async def opened(p,d,lead='n1189',w=390,h=844,dpr=2,basics=True):
    port=serve(d); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,has_touch=True); g=await c.new_page(); g.errs=[]; g.on('pageerror',lambda e:(g.errs.append(str(e)),print('ERR',str(e)[:300])))
    await g.goto(f'http://127.0.0.1:{port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(900)
    await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(1200)
    if await g.query_selector('[data-act=filmSkip]'): await g.click('[data-act=filmSkip]',force=True); await g.wait_for_timeout(2200)
    if lead:
        await g.evaluate(f"window.__game.briefSel('{lead}')"); await g.wait_for_timeout(1500); await g.click(f'[data-act=pickLeader][data-id={lead}]',force=True); await g.fill('#sqn','Eastway Aces'); await g.click('[data-act=confirmNames]',force=True); await g.wait_for_timeout(1000)
        if basics: await g.evaluate("window.__game.S.basics=true")
    return b,g
