# looping pictures: each ace flying (his page after a DOGFIGHT) and the Golden Gunner turning. Writes art/duel/fly*.webp, gunner.webp, gunnerTurn.webp
import sys,asyncio,base64,os,cv2,numpy as np; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
O='/home/claude/cockpit-commander/art/duel/'; look='look' in sys.argv
def small(d,w,h):
    a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:]/255,1e-3); return Image.fromarray(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA))
def trim(F):
    b=[f.getbbox() for f in F]; x=(min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)); return [f.crop(x) for f in F]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        N=48
        if 'pin' in sys.argv:
            F=trim([small(await g.evaluate('a=>burn(...a)',[n,36,1040,560]),520,280) for n in range(36)]); F[0].save(O+'blazeBurn.webp',save_all=True,append_images=F[1:],duration=50,loop=0,quality=74,method=4); print('pin',F[0].size,os.path.getsize(O+'blazeBurn.webp')//1024,'KB'); F[0].save(O+'blaze.webp',quality=90); await b.close(); return
        if 'craft' in sys.argv:
            for st,nm in ((('us','flyU'),) if 'us' in sys.argv else (('fi','flyF'),) if 'fi' in sys.argv else (('bo','flyB'),('he','flyR'))):
                for i in range(6):
                    F=[small(await g.evaluate('a=>fly(...a)',[i,n,N,840,680,st]),400,324) for n in (range(0,N,12) if look else range(N))]
                    for f in F:
                        a=np.asarray(f)[...,3]; e=[x for x,v in(('l',a[:,0]),('r',a[:,-1]),('t',a[0]),('b',a[-1])) if v.max()>20]
                        if e: print('CUT OFF',nm,i,e)
                    if look: [f.save(f'/tmp/{nm}{i}_{n}.png') for n,f in enumerate(F)]; continue
                    F=trim(F); F[0].save(O+f'{nm}{i}.webp',save_all=True,append_images=F[1:],duration=42,loop=0,quality=66,method=4); print(nm,i,F[0].size,os.path.getsize(O+f'{nm}{i}.webp')//1024,'KB',flush=True)
            await b.close(); return
        for i in ([int(q) for q in sys.argv[2:]] if 'only' in sys.argv else range(6)):
            F=[small(await g.evaluate('a=>fly(...a)',[i,n,N,840,680]),420,340) for n in (range(0,N,12) if look else range(N))]
            if look: [f.save(f'/tmp/fl{i}_{n}.png') for n,f in enumerate(F)]; continue
            F=trim(F); F[0].save(O+f'fly{i}.webp',save_all=True,append_images=F[1:],duration=42,loop=0,quality=70,method=4,minimize_size=False); print(i,F[0].size,os.path.getsize(O+f'fly{i}.webp')//1024,'KB',flush=True)
        if not look and 'only' not in sys.argv:
            F=[small(await g.evaluate('a=>extra(...a)',['gold',0,-38+n*360/60,12,800,920]),400,460) for n in range(60)]; F=trim(F); F[0].save(O+'gunnerTurn.webp',save_all=True,append_images=F[1:],duration=66,loop=0,quality=74,method=4); print('gold',F[0].size,os.path.getsize(O+'gunnerTurn.webp')//1024,'KB')
            x=small(await g.evaluate('a=>extra(...a)',['gold',0,-38,12,800,920]),400,460); x.crop(x.getbbox()).save(O+'gunner.webp',quality=90)
        await b.close()
asyncio.run(m())
