"""Record the Briefing Room's three flying videos (GEAUX, Dec 23: watch a quick video of each plane, not a playable demo) from real play on Mission 1.
Needs a build with __game.clearRadio. Usage: fly_clips.py build.html -> art/clips/fly_{cock,bear,rac}.mp4. Re-record when missions with land and sea targets have real art."""
import asyncio, base64, subprocess, sys, os
from playwright.async_api import async_playwright
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','art','clips'); FPS=30; SECS=7
TYPES_=sys.argv[2].split(',') if len(sys.argv)>2 else ['cock','bear','rac']; Y0,HH=96,320   # the part of the screen that's filmed: no score, no HUD
START={}
async def film(b,ty):
    pg=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('file://'+sys.argv[1]); await pg.wait_for_timeout(800); await pg.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(900)
    if await pg.query_selector('[data-act=filmSkip]'): await pg.click('[data-act=filmSkip]',force=True); await pg.wait_for_timeout(1800)
    await pg.evaluate("window.__game.briefSel('n1189')"); await pg.click('[data-act=pickLeader][data-id=n1189]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(400)
    await pg.evaluate("""([ty,y0,hh])=>{const g=window.__game;window.requestAnimationFrame=()=>0;let s=7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};
      g.S.basics=true;g.S.deployed=['n1358','n1189','n1654'];g.launch(ty==='bear'?1:0);const F=g.F;F.cur=F.crew.findIndex(c=>c.p.type===ty);F.y=372;g.S.cleared={0:true};const v={x:0,side:1,sw:0};
      const cv=document.querySelector('canvas'),k=cv.width/360,tc=document.createElement('canvas');tc.width=720;tc.height=hh*2;const tx=tc.getContext('2d');
      const spd={cock:470,bear:300,rac:370}[ty];
      window.__one=()=>{F.inv=ty?Math.max(F.inv,0):0;F.crew.forEach(c=>{c.hp=c.max;c.p.xp=0});F.shield=0;for(const b of g.eb)if(Math.hypot(b.x-F.x,b.y-F.y)<44)b.gone=true;for(const e of g.en)if(!e.dead&&Math.hypot(e.x-F.x,e.y-F.y)<(e.r||12)+26)e.x+=e.x<F.x?-9:9;g.clearRadio();
        let tg=null,bd=1e9;for(const e of g.en){if(e.dead||e.y<20||e.y>350)continue;const d=Math.abs(e.x-F.x)+(390-e.y)*.25;if(d<bd){bd=d;tg=e}}
        v.sw-=1/60;if(v.sw<=0){v.side=-v.side;v.sw={cock:.95,bear:1.35,rac:1.1}[ty]*(.8+.5*Math.random())}   /* long fast sweeps from side to side, so the banks show; between them he settles on whoever is there */
        let want=180+v.side*{cock:112,bear:88,rac:104}[ty];if(tg&&Math.abs(tg.x-want)<70)want=tg.x;for(const it of g.items)if(it.k==='F')it.gone=true;F.form=0;want=Math.max(50,Math.min(310,want));
        const a=Math.max(-spd,Math.min(spd,(want-F.x)*6.5));v.x+=(a-v.x)*.12;F.x+=v.x/60;F.y=372+9*Math.sin(F.t*.8);F.pow=1;F.inv=0.0001;g.step(1/60)};
      window.__shot=()=>{g.draw();tx.drawImage(cv,0,y0*k,360*k,hh*k,0,0,720,hh*2);return tc.toDataURL('image/jpeg',.93).slice(23)};
      window.__n=()=>F.form>0?-9:g.en.filter(e=>!e.dead&&e.y>y0-40&&e.y<350).reduce((q,e)=>q+(e.type==='twr'?9:e.type==='tank'?6:e.type==='truck'?5:e.type==='pit'?4:e.type==='bomber'?5:e.type==='gun'?4:e.type==='fighter'?2:1),0)}""",[ty,Y0,HH])
    if ty not in START:   # first pass: find the busiest seven seconds, then film them in a fresh, identical flight
        c=await pg.evaluate("()=>{const a=[];for(let i=0;i<60*118;i++){__one();if(i%30===0)a.push(__n())}return a}")
        w=[sum(c[i:i+14])+3*min(c[i:i+14]) for i in range(24,len(c)-14)]; t0=(24+max(range(len(w)),key=w.__getitem__))/2 if len(sys.argv)<4 else float(sys.argv[3]); START[ty]=t0; print(ty,'busiest at',t0,'average',sum(c[int(t0*2):int(t0*2)+14])/14)
        await pg.close(); return await film(b,ty)
    await pg.evaluate("t=>{for(let i=0;i<t*60;i++)__one()}",START[ty])
    await pg.wait_for_timeout(600)
    o=f'{OUT}/fly_{ty}.mp4'
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-vf','scale=540:480:flags=area','-c:v','libx264','-profile:v','main','-crf','29','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',o],stdin=subprocess.PIPE)
    for n in range(FPS*SECS):
        ff.stdin.write(base64.b64decode(await pg.evaluate("()=>{__one();__one();return __shot()}")))
    ff.stdin.close(); assert ff.wait()==0; print(ty,os.path.getsize(o)//1024,'KB',errs); await pg.close()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for ty in TYPES_: await film(b,ty)
        await b.close()
asyncio.run(main())
