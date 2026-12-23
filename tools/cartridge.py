"""Make the moving cartridge (art/cartridge.gif, 800x500; the still, art/cartridge-1600.png, is GEAUX's approved picture with the logo swapped)
from the game's own title scene (sky, sea, clouds) plus the logo art/logo-squad-leader.png. Usage: cartridge.py [phase 0-17 for the still]"""
import asyncio, base64, io, math, os, re, sys, tempfile
from PIL import Image
from playwright.async_api import async_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); N=18; PH=int(sys.argv[1]) if len(sys.argv)>1 else 0; LW=758; CY=455
s=open(f'{R}/master.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('const W = 360, H = 640,','const W = 1600, H = 1000,'); r('YH: 300, U: 360 / 1600','YH: 612, U: 1'); r('function drawTitle(noLogo) {','function drawTitle(noLogo) { noLogo = true;')
r('window.__game = { ','window.__title = () => { cv.width = W; cv.height = H; cx.setTransform(1, 0, 0, 1, 0, 0); drawTitle(true); return cv.toDataURL("image/png").slice(22) }; window.__game = { ')
async def main():
    f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(s); f.close()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1600,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f.name); await pg.wait_for_timeout(2500); await pg.evaluate("window.requestAnimationFrame=()=>0"); await pg.wait_for_timeout(200)
        lg=Image.open(f'{R}/art/logo-squad-leader.png'); lh=round(LW*lg.height/lg.width); lg=lg.resize((LW,lh),Image.LANCZOS); fr=[]
        t0=await pg.evaluate("window.__game.TT.t0")
        for i in range(N):
            im=Image.open(io.BytesIO(base64.b64decode(await pg.evaluate("t=>{window.__game.TT.t0=t;return window.__title()}",t0-3.2*i/N)))).convert('RGB')
            bob=0 if i==PH else round(math.sin((i-PH)/N*2*math.pi)*9); im.paste(lg,((1600-LW)//2,CY-lh//2+bob),lg); fr.append(im)
        g=[x.resize((800,500),Image.LANCZOS) for x in fr]; pal=g[PH].quantize(255,method=Image.MEDIANCUT); q=[x.quantize(palette=pal,dither=Image.NONE) for x in g]
        q[0].save(f'{R}/art/cartridge.gif',save_all=True,append_images=q[1:],duration=180,loop=0,optimize=True); print(errs,os.path.getsize(f'{R}/art/cartridge.gif')//1024,'KB'); await b.close()
    os.unlink(f.name)
asyncio.run(main())
