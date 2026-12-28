# medals, cabinet, and the clans' bombers and helicopters -> art/duel. what: pins | cab | craft
import sys; W=sys.argv[1:]; sys.argv=['x']
from ex import *; import numpy as np, json, cv2
O='/home/claude/cockpit-commander/art/duel/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        async def pic(k,a,y,pt,w=900,h=900): return Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>extra(...a)',[k,a,y,pt,w,h])).split(',')[1]))).convert('RGBA')
        def out(x,n,h=None,w=None,q=90):
            x=x.crop(x.getbbox()); r=(h/x.height) if h else w/x.width; x=x.convert('RGBa').resize((round(x.width*r),round(x.height*r)),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=q); print(n,x.size); return x
        if 'pins' in W:
            for i in range(6): out(await pic('bp',i,0,0),f'bomb{i}',h=330); out(await pic('rp',i,0,0),f'rotor{i}',h=300)
            out(await pic('gw',7,0,0),'wings5',w=330)
        if 'cab' in W:
            B={}
            for n,pt,w in (('cabRoom',10,760),('cabClose',0,1900)):
                x=out(await pic('cab',0,0,pt,2400,1700),n,w=w); a=np.array(x).astype(int); gr=(abs(a[...,0]-0x4c)<14)&(abs(a[...,1]-0x5b)<14)&(abs(a[...,2]-0x45)<14); nn,_,st,_=cv2.connectedComponentsWithStats(gr.astype(np.uint8)); L=sorted([st[i][:4].tolist() for i in range(1,nn) if st[i][4]>gr.sum()/20],key=lambda q:(q[1]>x.height*.4,q[0])); B[n]=[x.width,x.height,L]
            json.dump(B,open('/home/claude/r4/cab.json','w')); print(json.dumps(B))
        if 'craft' in W:
            for i in range(6): out(await pic('bo',i,-38,24),f'bomber{i}',w=420); out(await pic('he',i,-38,20),f'heli{i}',w=420); out(await pic('bo',i,180,89.9),f'topB{i}',w=300); out(await pic('he',i,180,89.9),f'topR{i}',w=300)
        await b.close()
asyncio.run(m())
