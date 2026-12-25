import asyncio,base64,http.server,threading,functools,sys,json
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/w3')); threading.Thread(target=sv.serve_forever,daemon=True).start()
async def run(jobs,sheet=None,cols=6,cell=(320,250)):
    out=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda e:print('LOG',e.text[:300]) if e.type in('error','warning') and '404' not in e.text else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready',timeout=30000)
        for j in jobs:
            try: d=await g.evaluate('a=>shot(...a)',j[1:]); open(j[0],'wb').write(base64.b64decode(d.split(',')[1])); out.append(j[0])
            except Exception as e: print('FAIL',j[1],str(e)[:300])
        await b.close()
    return out
def contact(fs,cols,out,bg=(203,216,210)):
    from PIL import Image
    I=[Image.open(f) for f in fs]; w,h=I[0].size; S=Image.new('RGB',(cols*w,-(-len(I)//cols)*h),bg)
    for i,im in enumerate(I): S.paste(im,((i%cols)*w,(i//cols)*h),im)
    S.save(out)
