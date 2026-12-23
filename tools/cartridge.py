"""Make the moving cartridge (art/cartridge.gif, 800x500; the still, art/cartridge-1600.png, is GEAUX's approved picture with the logo swapped)
from the game's own title scene (sky, sea, clouds) plus the logo art/logo-squad-leader.png. Also a 30 fps video. One loop is 6.4 s: the clouds go round twice and the sea exactly once (SEA .5), so nothing jumps where it repeats (Dec 23: 18 frames at 5.5 fps with the title's .4 sea looked glitchy). Usage: cartridge.py"""
import asyncio, base64, io, math, os, re, sys, tempfile
from PIL import Image
from playwright.async_api import async_playwright
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); SECS=6.4; LW=758; CY=455
s=open(f'{R}/master.html').read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('const W = 360, H = 640,','const W = 1600, H = 1000,'); YH=int(os.environ.get('YH','590')); r('YH: 300, U: 360 / 1600',f'YH: {YH}, U: 1'); r('cx.drawImage(TI.sky, 0, 0, W, YH + 1)','cx.drawImage(TI.sky, 0, YH + 1 - W * TI.sky.naturalHeight / TI.sky.naturalWidth, W, W * TI.sky.naturalHeight / TI.sky.naturalWidth)'); r('cx.createLinearGradient(0, YH, 0, YH + 150)','cx.createLinearGradient(0, YH, 0, YH + 667)'); r('cx.fillRect(0, YH - 1, W, 151)','cx.fillRect(0, YH - 1, W, 668)'); r('SEA: .4','SEA: .5'); r('i < 24','i < 13'); r('(i + rnd1() * .8) / 24','(i + rnd1() * .8) / 13'); r('function drawTitle(noLogo) {','function drawTitle(noLogo) { noLogo = true;')
r('window.__game = { ','window.__title = () => { TPAT = null; cv.width = W; cv.height = H; cx.setTransform(1, 0, 0, 1, 0, 0); drawTitle(true); return cv.toDataURL("image/png").slice(22) }; window.__game = { ')
async def main():
    f=tempfile.NamedTemporaryFile('w',suffix='.html',delete=False); f.write(s); f.close()
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1600,'height':1000}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+f.name); await pg.wait_for_timeout(2500); await pg.evaluate("window.requestAnimationFrame=()=>0"); await pg.wait_for_timeout(200)
        if os.environ.get('PROBE'):
            Image.open(io.BytesIO(base64.b64decode(await pg.evaluate("()=>window.__title()")))).convert('RGB').save(os.environ['PROBE']); await b.close(); return
        lg=Image.open(f'{R}/art/logo-squad-leader.png'); lh=round(LW*lg.height/lg.width); lg=lg.resize((LW,lh),Image.LANCZOS)
        import subprocess, shutil
        t0=await pg.evaluate("window.__game.TT.t0"); G=f'{R}/art/cartridge.gif'; V=f'{R}/art/cartridge.mp4'
        async def frames(fps):
            for i in range(round(SECS*fps)):
                t=i/fps; im=Image.open(io.BytesIO(base64.b64decode(await pg.evaluate("t=>{window.__game.TT.t0=t;return window.__title()}",t0-t)))).convert('RGB').resize((1600,1000))
                y=CY-lh/2+9*math.sin(t/3.2*2*math.pi); k=math.floor(y); f=y-k   # the bob moves by parts of a pixel, not whole ones
                L=Image.new('RGBA',(LW,lh+1)); L.paste(lg,(0,0)); L2=Image.new('RGBA',(LW,lh+1)); L2.paste(lg,(0,1)); im.paste(Image.blend(L,L2,f),((1600-LW)//2,k),Image.blend(L,L2,f)); yield im
        enc=lambda size,fps,*o: subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r',str(fps),'-i','-',*o],stdin=subprocess.PIPE)
        async def run(size,fps,*o):
            e=enc(size,fps,*o)
            async for im in frames(fps): e.stdin.write(im.resize(size,Image.LANCZOS).tobytes())
            e.stdin.close(); assert e.wait()==0
        await run((1280,800),30,'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',V)
        await run((800,500),20,'-vf','split[a][b];[a]palettegen=max_colors=255:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',G)
        if shutil.which('gifsicle'): subprocess.run(['gifsicle','-O3','--lossy=20','-b',G],check=True)
        print(errs,os.path.getsize(f'{R}/art/cartridge.gif')//1024,'KB'); await b.close()
    os.unlink(f.name)
asyncio.run(main())
