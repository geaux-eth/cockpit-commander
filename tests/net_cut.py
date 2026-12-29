# cuts the connection 14 times while it loads: it must pick up where it left off and still start. net_cut.py <build>
import sys; sys.argv=['x',sys.argv[1],'10']; src=open('/home/claude/cockpit-commander/tests/net_start.py').read(); i=src.index('A=sys.argv[1:]'); j=src.index('async def run('); exec(src[:i]); CUT=[0]
class Q2(Q):
    def copyfile(s,a,o):
        if ('opening.mp4' in s.path or 'art' in s.path or '/a/' in s.path) and CUT[0]<14: CUT[0]+=1; o.write(a.read(900000 if 'opening' in s.path else 3000)); o.flush(); s.close_connection=True; s.connection.shutdown(2); return
        super().copyfile(a,o)
Q=Q2; exec(src[i:j])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=await b.new_page(viewport={'width':1280,'height':900}); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); rq=[]; g.on('request',lambda r:rq.append(r.headers.get('range')) if 'opening' in r.url else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); t=time.time(); await g.wait_for_selector('[data-act=titleGo]',timeout=120000); print('cut',CUT[0],'times; start button after',round(time.time()-t,1),'s; movie asked for in pieces',rq); await g.evaluate(WATCH); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(5000); print(await g.evaluate('[__v().currentTime,__v().duration,__s]')); await g.wait_for_selector('[data-act=filmSkip]:not([hidden])',timeout=60000); await g.click('[data-act=filmSkip]',force=True); await g.wait_for_function('__game.artReady',timeout=30000); print('all pictures in',er); await b.close()
asyncio.run(main())
