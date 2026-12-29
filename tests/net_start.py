# what a new player sees at a given internet speed: seconds to the title, stalls in the movie, seconds until everything's down
import asyncio,sys,threading,functools,http.server,json,time
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    protocol_version='HTTP/1.1'
    def log_message(s,*a): pass
    def send_head(s):
        r=s.headers.get('Range')
        if not r: return super().send_head()
        import os,re; p=s.translate_path(s.path); n=os.path.getsize(p); a,b=re.match(r'bytes=(\d+)-(\d*)',r).groups(); a=int(a); b=int(b) if b else n-1; f=open(p,'rb'); f.seek(a); s.send_response(206); s.send_header('Content-Type',s.guess_type(p)); s.send_header('Accept-Ranges','bytes'); s.send_header('Content-Range',f'bytes {a}-{b}/{n}'); s.send_header('Content-Length',str(b-a+1)); s.end_headers(); import io; return io.BytesIO(f.read(b-a+1))
D=sys.argv[1]; sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D)); sv.daemon_threads=True; threading.Thread(target=sv.serve_forever,daemon=True).start()
async def run(p,mbps):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport={'width':1280,'height':900}); g=await c.new_page(); cdp=await c.new_cdp_session(g); await cdp.send('Network.enable'); by=[0]; cdp.on('Network.dataReceived',lambda e:by.__setitem__(0,by[0]+e['dataLength']))
    if mbps: await cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':40,'downloadThroughput':mbps*125000,'uploadThroughput':1e6})
    t=time.time(); await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html',wait_until='commit'); await g.wait_for_selector('[data-act=titleGo]',timeout=120000); t1=time.time()-t; b1=by[0]
    await g.wait_for_timeout(1500); await g.evaluate("()=>{window.__s=[];const o=new MutationObserver(()=>{const v=document.querySelector('#film video');if(v&&!v.__h){v.__h=1;v.__t0=performance.now();v.addEventListener('playing',()=>__s.push(['playing',performance.now()-v.__t0,v.currentTime]));v.addEventListener('waiting',()=>__s.push(['waiting',performance.now()-v.__t0,v.currentTime]))}});o.observe(document.body,{childList:true,subtree:true})}"); await g.click('[data-act=titleGo]',force=True)
    await g.wait_for_timeout(45000); r=await g.evaluate("()=>{const v=document.querySelector('#film video');return {ev:__s.map(e=>[e[0],+(e[1]/1000).toFixed(1),+e[2].toFixed(1)]),now:v&&+v.currentTime.toFixed(1),drop:v&&v.getVideoPlaybackQuality(),art:window.__game&&window.__game.artReady}}"); dq=r.pop('drop'); q=await g.evaluate("()=>{const v=document.querySelector('#film video');const q=v&&v.getVideoPlaybackQuality();return q&&[q.droppedVideoFrames,q.totalVideoFrames]}")
    print(mbps,'Mbps: title',round(t1,1),'s after',round(b1/1e6,1),'MB | after 45 s of movie, it is at',r['now'],'s; dropped/total frames',q,'| art in',r['art'],'| MB so far',round(by[0]/1e6,1)); print('   ',r['ev'][:14]); await b.close()
async def main():
    async with async_playwright() as p:
        for m in map(float,sys.argv[2:]): await run(p,m)
asyncio.run(main())
