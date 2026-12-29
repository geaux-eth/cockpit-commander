# Does every picture load, by the same name and with the same shape, in the split build as in the master? Usage: art_check.py master.html build/index.html
import asyncio, sys, os, threading, functools, http.server
from playwright.async_api import async_playwright
JS="""async()=>{const g=window.__game;for(let i=0;i<120&&!g.artReady;i++)await new Promise(r=>setTimeout(r,250));await new Promise(r=>setTimeout(r,1500));
 const o={};const walk=(n,v,d)=>{if(!v||d>4)return;if(v instanceof HTMLImageElement){o[n]=v.complete&&v.naturalWidth>0?+(v.naturalWidth/v.naturalHeight).toFixed(2):0;return}if(typeof v==='object')for(const k in v)walk(n+'.'+k,v[k],d+1)};
 for(const k in g.art)walk(k,g.art[k],0);return o}"""
def serve(f):   # over http: from Dec 29 the build fetches its art, which a browser won't do straight off the disk
    class Q(http.server.SimpleHTTPRequestHandler):
        def log_message(s,*a): pass
    f=os.path.abspath(f); sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=os.path.dirname(f))); threading.Thread(target=sv.serve_forever,daemon=True).start(); return f'http://127.0.0.1:{sv.server_port}/{os.path.basename(f)}'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); R=[]
        for f in sys.argv[1:3]:
            pg=await b.new_page(); await pg.goto(serve(f)); await pg.wait_for_timeout(1500); R.append(await pg.evaluate(JS)); 
            print(f[-30:],len(R[-1]),'pictures, not loaded:',[k for k,v in R[-1].items() if not v][:20], '| css urls undefined:', await pg.evaluate("[...document.querySelectorAll('style')].filter(s=>/url\\((undefined|null)?\\)/.test(s.textContent)).length")); await pg.close()
        print('missing in build:',sorted(set(R[0])-set(R[1]))[:30],'| shape differs:',[k for k in R[0] if k in R[1] and abs(R[0][k]-R[1][k])>.03][:20]); await b.close()
asyncio.run(main())
