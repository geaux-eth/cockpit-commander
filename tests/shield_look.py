# Films the shield close up on each aircraft: pick it up, fly with it, take the hit. Usage: shield_look.py build.html out_dir [bubble]
import asyncio, sys, base64, os
from playwright.async_api import async_playwright
OUT=sys.argv[2]; BUB=len(sys.argv)>3; os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); n=0; errs=[]
        for ty in ('cock','bear','rac'):
            g=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=3); g.on('pageerror',lambda e:errs.append(str(e)))
            await g.goto('file://'+sys.argv[1]); await g.wait_for_timeout(900); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(200)
            await g.evaluate("window.__game.briefSel('n1189')"); await g.click('[data-act=pickLeader][data-id=n1189]'); await g.fill('#sqn','A'); await g.click('[data-act=confirmNames]'); await g.wait_for_timeout(400)
            await g.evaluate("""([ty,bub])=>{window.__bubble=bub;window.__film=1;const g=window.__game;window.requestAnimationFrame=()=>0;let s=11;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
              g.S.deployed=['n1358','n1189','n1654'];g.launch(0);const F=g.F;F.cur=F.crew.findIndex(c=>c.p.type===ty);
              const cv=document.querySelector('canvas'),k=cv.width/360,tc=document.createElement('canvas');tc.width=540;tc.height=760;const tx=tc.getContext('2d');
              const go=(d)=>{F.crew.forEach(c=>{c.hp=c.max;c.p.xp=0});if(!window.__hit)for(const b of g.eb)if(Math.hypot(b.x-F.x,b.y-F.y)<60)b.gone=true;for(const e of g.en)if(Math.hypot(e.x-F.x,e.y-F.y)<62)e.x+=e.x<F.x?-90:90;F.x=180+34*Math.sin(F.t*1.5);F.y=430;F.pow=1;g.step(d)};
              for(let i=0;i<60*13;i++){F.inv=.001;go(1/60)} F.inv=0;let n=0;
              window.__f=()=>{const t=n/30;if(n===12)g.drop('S',F.x,F.y-62);if(n===96){window.__hit=1;g.hitMe()}else window.__hit=0;go(1/60);go(1/60);if(n<96||n>99)0;g.draw();const w=150,h=w*760/540;tx.imageSmoothingQuality='high';tx.drawImage(cv,(F.x-w/2)*k,(F.y-h*.6)*k,w*k,h*k,0,0,540,760);n++;return [tc.toDataURL('image/jpeg',.93).slice(23),+F.shield.toFixed(2)]}}""",[ty,BUB])
            for i in range(126):
                j,sh=await g.evaluate("()=>__f()"); open(f'{OUT}/{n:04d}.jpg','wb').write(base64.b64decode(j)); n+=1
                if i in (30,90,97,100): print(ty,i,sh)
            await g.close()
        print('errors',errs[:3]); await b.close()
asyncio.run(main())
