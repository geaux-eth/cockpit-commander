import asyncio,base64,http.server,threading,functools,sys,cv2,numpy as np
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/para')); threading.Thread(target=sv.serve_forever,daemon=True).start()
COL={10:(122,112,52),20:(150,138,70),30:(158,147,64),44:(251,226,170),45:(196,170,118),40:(251,226,170),41:(196,170,118),50:(251,226,170),51:(196,170,118),60:(251,226,170),61:(196,170,118),70:(196,196,200),75:(214,214,218),80:(200,200,204),90:(205,205,205)}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print(e)); g.on('console',lambda e:print(e.text) if e.type=='error' else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/p.html'); await g.wait_for_function('window.ready',timeout=20000)
        for n,(y,pi,w) in {'pack':(35,7,'"pack"'),'worn':(35,7,'true'),'loose':(35,7,'false')}.items():
            d=await g.evaluate(f'shot({y},{pi},{w})'); im=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1); id_=im[...,2].astype(int)*(im[...,3]>0); np.save(n+'.npy',id_)
            ids=np.zeros_like(id_); o=np.zeros(id_.shape+(4,),np.uint8)
            if n=='pack': id_=np.where(id_>=40,0,id_); np.save(n+'.npy',id_)
            for k,c in COL.items(): m=abs(id_-k)<=0; o[m]=(c[2],c[1],c[0],255)
            e=np.zeros(id_.shape,np.uint8); key=np.where(id_==41,41,id_)
            e[:,1:]|=(key[:,1:]!=key[:,:-1]).astype(np.uint8); e[1:]|=(key[1:]!=key[:-1]).astype(np.uint8)
            e=cv2.dilate(e,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); a=cv2.GaussianBlur(e*255,(0,0),1.2)
            o[...,:3]=(o[...,:3]*(1-a[...,None]/255.)).astype(np.uint8); o[...,3]=np.maximum(o[...,3],a); cv2.imwrite(n+'.png',o)
        await b.close()
asyncio.run(main())
a=[]
for n in('worn','loose'):
    o=cv2.imread(n+'.png',-1).astype(float); al=o[...,3:]/255; a.append((o[...,:3]*al+np.array([255,255,0])*(1-al)).astype(np.uint8))
cv2.imwrite('/home/claude/shots/para.png',cv2.resize(cv2.hconcat(a),None,fx=.55,fy=.55,interpolation=cv2.INTER_AREA))
