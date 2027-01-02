# walks into Prodesta the way a player does and photographs its opening: prodesta_open.py <build> <out> [squadron name] [pc]
import sys,os,asyncio,http.server,threading,functools; from playwright.async_api import async_playwright
B,O=sys.argv[1:3]; SQ=sys.argv[3] if len(sys.argv)>3 else 'The Vault Aces'; PC='pc' in sys.argv; os.makedirs(O,exist_ok=True)
import re
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):   # a movie is asked for in pieces
        m=re.match(r'bytes=(\d+)-(\d*)',s.headers.get('Range') or ''); s.path=s.path.replace('/test/','/',1); p=s.translate_path(s.path)
        if not m or not os.path.isfile(p): return super().do_GET()
        n=os.path.getsize(p); a=int(m[1]); b=int(m[2] or n-1); s.send_response(206); s.send_header('Content-Type',s.guess_type(p)); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.send_header('Content-Length',str(b-a+1)); s.end_headers(); f=open(p,'rb'); f.seek(a); s.wfile.write(f.read(b-a+1))
async def main():
    sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=B)); threading.Thread(target=sv.serve_forever,daemon=True).start()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--disable-background-networking']); g=await b.new_page(viewport=dict(width=1280,height=800) if PC else dict(width=390,height=693),device_scale_factor=1 if PC else 2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300]))
        for n in (1,2):   # the second time it can be skipped
            await g.goto(f'http://127.0.0.1:{sv.server_port}/test/index.html?job=prodesta&who={os.environ.get("WHO","cock")}'); await g.wait_for_selector('[data-act=loadGo]',timeout=90000); await g.evaluate('q=>__game.sq(q)',SQ); n==1 and await g.screenshot(path=f'{O}/00_orders.png'); await g.click('[data-act=loadGo]'); await g.wait_for_selector('#film video',timeout=60000)
            ct=lambda:g.evaluate("()=>{const v=document.querySelector('#film video');return v?[v.currentTime,v.paused,...(()=>{const M=__game.mg();return [!!M.buf,M.n?+(M.n.context.currentTime-M.at-v.currentTime).toFixed(3):null]})(),document.querySelector('#mgb .dt').textContent,!!document.querySelector('#film .b3')]:null}")
            if n==2: await asyncio.sleep(1.5); print('second time',await ct()); await g.click('[data-act=filmSkip]'); await asyncio.sleep(.6); print('skipped to',await g.evaluate('__game.st()')); break
            for t in (2,4.2,5.2,6.4,7.9,8.6,10,12,14,15,16.2,17.6,20.2,20.9,21.4,25,29,34.4,36.6,38.2):
                while True:
                    c=await ct()
                    if not c or c[0]>=t: break
                    await asyncio.sleep(.03)
                if not c: break
                await g.screenshot(path=f'{O}/{int(t*10):03d}.png'); print(t,c)
            await g.wait_for_function("__game.st()[0]==='play'",timeout=30000); 
            for k in range(4): await asyncio.sleep(1.2); await g.screenshot(path=f'{O}/9{k}_fight.png')
            print('fight',await g.evaluate('__game.st()'))
        print('errors',er[:4]); await b.close()
asyncio.run(main())
