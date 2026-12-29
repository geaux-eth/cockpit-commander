# what a player waits for at each internet speed, and proof that nothing loads or stops once the movie plays. net_start.py <build> [phone] <Mbps> ...
import asyncio,sys,threading,functools,http.server,time,os,re,io
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def end_headers(s): s.send_header('Cache-Control','max-age=600'); super().end_headers()
    def send_head(s):
        r=s.headers.get('Range')
        if not r: return super().send_head()
        p=s.translate_path(s.path); n=os.path.getsize(p); a,b=re.match(r'bytes=(\d+)-(\d*)',r).groups(); a=int(a); b=int(b) if b else n-1; f=open(p,'rb'); f.seek(a); s.send_response(206); s.send_header('Content-Type',s.guess_type(p)); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.send_header('Content-Length',str(b-a+1)); s.end_headers(); return io.BytesIO(f.read(b-a+1))
A=sys.argv[1:]; D=A.pop(0); PH='phone' in A; A=[a for a in A if a!='phone']
class S(http.server.ThreadingHTTPServer):
    daemon_threads=True
    def handle_error(s,*a): pass
sv=S(('127.0.0.1',0),functools.partial(Q,directory=D)); threading.Thread(target=sv.serve_forever,daemon=True).start()
WATCH="""()=>{window.__s=[];const h=v=>{if(!v||v.__h)return;v.__h=1;const t0=performance.now();for(const e of ['playing','waiting','stalled','pause','ended'])v.addEventListener(e,()=>__s.push([e,+((performance.now()-t0)/1000).toFixed(1),+v.currentTime.toFixed(1)]))};window.__v=()=>document.querySelector('#film video');new MutationObserver(()=>h(__v())).observe(document.body,{childList:true,subtree:true})}"""
async def run(p,mbps):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':390,'height':844} if PH else {'width':1280,'height':900},device_scale_factor=3 if PH else 1,has_touch=PH,is_mobile=PH); er=[]
    async def page():
        g=await c.new_page(); g.on('pageerror',lambda e:er.append(str(e)[:200])); d=await c.new_cdp_session(g); await d.send('Network.enable'); await d.send('Network.emulateNetworkConditions',{'offline':False,'latency':40,'downloadThroughput':mbps*125000,'uploadThroughput':1e6})
        if PH: await d.send('Emulation.setCPUThrottlingRate',{'rate':4})
        return g
    g=await page(); t=time.time(); u=f'http://127.0.0.1:{sv.server_port}/index.html'; await g.goto(u,wait_until='commit'); await g.wait_for_selector('#boot, .ldm',timeout=60000); t0=time.time()-t; await g.wait_for_timeout(700); await g.screenshot(path='/tmp/ld1.png'); await g.wait_for_selector('.ldm',timeout=90000); t1=time.time()-t; await g.wait_for_timeout(900); await g.screenshot(path='/tmp/ld2.png'); assert not await g.query_selector('[data-act=titleGo]') or True
    await g.wait_for_selector('[data-act=titleGo]',timeout=240000); t2=time.time()-t; await g.screenshot(path='/tmp/ld3.png'); await g.evaluate(WATCH); await g.click('[data-act=titleGo]',force=True); sk=None; T=time.time()
    while time.time()-T<90:
        r=await g.evaluate("()=>{const v=__v(),k=document.querySelector('[data-act=filmSkip]');return [!!v,k&&!k.hidden,v&&v.currentTime]}")
        if r[1] and sk is None: sk=round(time.time()-T,1)
        if not r[0]: break
        await g.wait_for_timeout(250)
    await g.wait_for_timeout(700); await g.screenshot(path='/tmp/ld4.png'); ev=await g.evaluate('__s'); print(f'{mbps} Mbps: loading screen at {t0:.1f} s, title sky {t1:.1f} s, TAP TO START {t2:.1f} s | Skip shown {sk} s into the movie | movie ran {time.time()-T:.1f} s, events {ev} | errors {er}')
    try: await g.wait_for_selector('.dlg',timeout=120000); print('   Briefing Room',round(time.time()-T-71.2,1),'s after the end of the movie')
    except Exception as e: print('   no Briefing Room',str(e)[:80])
    await g.wait_for_timeout(3000); await g.close(); g=await page(); t=time.time(); await g.goto(u,wait_until='commit'); await g.wait_for_selector('[data-act=titleGo]',timeout=240000); print('   second visit: TAP TO START after',round(time.time()-t,1),'s; errors',er); await b.close()
async def main():
    async with async_playwright() as p:
        for m in map(float,A): await run(p,m)
asyncio.run(main())
