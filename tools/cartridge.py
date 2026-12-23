"""Make the moving cartridge (art/cartridge.gif, 800x500; the still, art/cartridge-1600.png, is GEAUX's approved picture with the logo swapped)
from the game's own title scene (sky, sea, clouds) plus the logo art/logo-squad-leader.png. Usage: cartridge.py [phase 0-17 for the still]"""
import asyncio, base64, io, math, os, re, sys, tempfile
from PIL import Image
from playwright.async_api import async_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); N=18; PH=int(sys.argv[1]) if len(sys.argv)>1 else 0; LW=758; CY=455
s=open(f'{R}/master.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('const W = 360, H = 640,','const W = 1600, H = 1000,'); YH=int(os.environ.get('YH','590')); r('YH: 300, U: 360 / 1600',f'YH: {YH}, U: 1'); r('cx.drawImage(TI.sky, 0, 0, W, YH + 1)','cx.drawImage(TI.sky, 0, YH + 1 - W * TI.sky.naturalHeight / TI.sky.naturalWidth, W, W * TI.sky.naturalHeight / TI.sky.naturalWidth)'); r('cx.createLinearGradient(0, YH, 0, YH + 150)','cx.createLinearGradient(0, YH, 0, YH + 667)'); r('cx.fillRect(0, YH - 1, W, 151)','cx.fillRect(0, YH - 1, W, 668)'); r('i < 24','i < 13'); r('(i + rnd1() * .8) / 24','(i + rnd1() * .8) / 13'); r('function drawTitle(noLogo) {','function drawTitle(noLogo) { noLogo = true;')
r('window.__game = { ','window.__title = () => { TPAT = null; cv.width = W; cv.height = H; cx.setTransform(1, 0, 0, 1, 0, 0); drawTitle(true); return cv.toDataURL("image/png").slice(22) }; window.__game = { ')
async def main():
    f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(s); f.close()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1600,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f.name); await pg.wait_for_timeout(2500); await pg.evaluate("window.requestAnimationFrame=()=>0"); await pg.wait_for_timeout(200)
        if os.environ.get('PROBE'):
            Image.open(io.BytesIO(base64.b64decode(await pg.evaluate("()=>window.__title()")))).convert('RGB').save(os.environ['PROBE']); await b.close(); return
        lg=Image.open(f'{R}/art/logo-squad-leader.png'); lh=round(LW*lg.height/lg.width); lg=lg.resize((LW,lh),Image.LANCZOS); fr=[]
        t0=await pg.evaluate("window.__game.TT.t0")
        for i in range(N):
            im=Image.open(io.BytesIO(base64.b64decode(await pg.evaluate("t=>{window.__game.TT.t0=t;return window.__title()}",t0-3.2*i/N)))).convert('RGB')
            bob=0 if i==PH else round(math.sin((i-PH)/N*2*math.pi)*9); im.paste(lg,((1600-LW)//2,CY-lh//2+bob),lg); fr.append(im)
        d=tempfile.mkdtemp()
        for i,x in enumerate(fr): x.resize((800,500),Image.LANCZOS).save(f'{d}/{i:02d}.png')
        import subprocess, shutil
        G=f'{R}/art/cartridge.gif'; subprocess.run(['ffmpeg','-v','error','-y','-framerate','100/18','-i',f'{d}/%02d.png','-vf','split[a][b];[a]palettegen=max_colors=255:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',G],check=True)
        if shutil.which('gifsicle'): subprocess.run(['gifsicle','-O3','--lossy=90','--colors=176','-b',G],check=True)
        print(errs,os.path.getsize(f'{R}/art/cartridge.gif')//1024,'KB'); await b.close()
    os.unlink(f.name)
asyncio.run(main())
