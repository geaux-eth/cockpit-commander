# WHO=bear = fly the bomber (or cock, rac)
# flies straight to a boss and photographs its arrival, with what's playing: boss_arrival.py <build> <out> <drakken|...> [pc]
import sys,os,asyncio,http.server,threading,functools; from playwright.async_api import async_playwright
B,O=sys.argv[1:3]; WHO=sys.argv[3]; PC='pc' in sys.argv; os.makedirs(O,exist_ok=True)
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
        st=lambda:g.evaluate("()=>{const v=document.querySelector('#film video'),b=__game.bf();return [...__game.st(),v?+v.currentTime.toFixed(2):null,b&&b.n?+(b.n.context.currentTime-b.at-b.v.currentTime).toFixed(3):null,!!document.querySelector('#film .b3'),__game.F&&__game.F.air?+__game.F.air.t.toFixed(1):null]}")
        for n in (1,2):
            await g.goto(f'http://127.0.0.1:{sv.server_port}/test/index.html?job={WHO}&who={os.environ.get("WHO","cock")}'); await g.wait_for_selector('[data-act=loadGo]',timeout=90000); await g.click('[data-act=loadGo]')
            t0=None; last=None
            for i in range(900):
                q=await st()
                if q[:2]!=last: print(n,i,q); last=q[:2]
                if q[1]=='film':
                    if n==2: await asyncio.sleep(1); print('second time',await st()); await g.click('[data-act=filmSkip]'); await asyncio.sleep(.8); print('after skip',await st()); break
                    if t0 is None or q[7]-t0>float(os.environ.get('EVERY','1.9')): t0=q[7]; print(q); await g.screenshot(path=f'{O}/film_{int(t0*10):03d}.png')
                elif t0 is not None: break
                await asyncio.sleep(.12)
            if n==1:
                for k in range(14): print(await st()); await g.screenshot(path=f'{O}/fight_{k:02d}.png'); await asyncio.sleep(.5)
        print('errors',er[:4]); await b.close()
asyncio.run(main())
