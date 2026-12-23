# Film each kind of Mission 1 enemy being shot down over open sea, close up, every few frames. Usage: kill_look.py build.html out_prefix
import asyncio, sys, base64, os, threading, functools, http.server
from playwright.async_api import async_playwright
D,FN=os.path.split(os.path.abspath(sys.argv[1]))
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
SV=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=D)); threading.Thread(target=SV.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=3); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto(f'http://127.0.0.1:{SV.server_port}/{FN}'); await pg.wait_for_function('window.__game&&window.__game.artReady',timeout=60000); await pg.wait_for_timeout(1500); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(300)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(400)
        await pg.evaluate("window.requestAnimationFrame=()=>0"); await pg.wait_for_timeout(100)
        r=await pg.evaluate("""()=>{const g=window.__game,out={};const seen={};g.launch(0);const F=g.F;const cv=document.querySelector('canvas'),k=cv.width/360;
          const shot=(x,y,s)=>{const c=document.createElement('canvas');c.width=c.height=260;c.getContext('2d').drawImage(cv,(x-s/2)*k,(y-s/2)*k,s*k,s*k,0,0,260,260);return c.toDataURL('image/jpeg',.92).slice(23)};
          for(let i=0;i<60*150&&Object.keys(seen).length<6;i++){F.inv=1;F.x=20;F.y=560;F.fireT=9;g.step(1/60);for(const e of g.en){const t=e.type+(e.r|0);if(!seen[t]&&!e.dead&&e.y>150&&e.y<300&&e.x>90&&e.x<270){seen[t]=1;const x=e.x,y=e.y,s=Math.max(120,e.r*5);
              for(const o of g.en)if(o!==e)o.dead=true;g.eb.length=0;g.hurt(e,9999,'cock');const fr=[];for(let j=0;j<120;j++){F.inv=1;F.fireT=9;F.x=20;g.step(1/60);if([1,6,12,20,28,36,46,58,75,95,118].includes(j)){g.draw();fr.push(shot(x,y+j*.7,s))}}out[t]=fr;break}}}return out}""")
        from PIL import Image; import io
        S=Image.new('RGB',(11*200,len(r)*200))
        for a,(t,fr) in enumerate(r.items()):
            for c,f in enumerate(fr): S.paste(Image.open(io.BytesIO(base64.b64decode(f))).resize((198,198)),(c*200,a*200))
        S.save(sys.argv[2]); print(list(r),errs); await b.close()
asyncio.run(main())
