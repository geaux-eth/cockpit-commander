import asyncio,http.server,threading,functools,subprocess,sys,os,json,csv
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
R=sys.argv[1] if len(sys.argv)>1 else '/home/claude/nt3d/site'
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=R)); threading.Thread(target=sv.serve_forever,daemon=True).start(); T={t['id']:t for t in csv.DictReader(open('/home/claude/tokens.csv'))}
os.chdir('/home/claude/full'); from look import get
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True)
        g.on('pageerror',lambda e:print('ERR',str(e)[:500])); g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' and 'Failed to load' not in e.text else None); g.on('response',lambda r:print('404',r.url) if r.status==404 and 'favicon' not in r.url else None)
        async def rt(r):
            u=r.request.url
            if 'cloudfront' in u: await r.fulfill(path=get(u.split('/')[-1][:-4]),headers={'access-control-allow-origin':'*','content-type':'image/png'})
            elif 'metadata' in u: t=T[u.split('/')[-1]]; await r.fulfill(json=dict(attributes=[dict(trait_type=k,value=v) for k,v in t.items() if k!='id' and v]),headers={'access-control-allow-origin':'*'})
            elif 'kit.css' in u: await r.fulfill(body='',content_type='text/css')
            else: await r.continue_()
        await g.route('**/*',rt); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.__t&&__t.now&&document.getElementById("msg").hidden',timeout=90000); print('first ms',await g.evaluate('__t.full.ms'))
        await g.evaluate('__t.set(45)'); await g.wait_for_timeout(1500); await g.screenshot(path='s1.png')
        i=2
        for n,y in [(1358,180),(585,130),(2471,10),(3691,200),(31,315),(8000,0)]:
            await g.fill('#n',str(n)); await g.click('#f button'); await g.wait_for_timeout(200); await g.wait_for_function('document.getElementById("msg").hidden',timeout=90000); await g.evaluate(f'__t.set({y})'); await g.wait_for_timeout(1800); await g.screenshot(path=f's{i}.png',clip=dict(x=0,y=0,width=390,height=400)); print(n,await g.evaluate('[__t.full.ms,__t.lim]')); i+=1
        await b.close()
asyncio.run(m())
