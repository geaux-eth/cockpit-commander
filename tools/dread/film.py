# film.py <strike|boss|stills>  steps the scratch game's own clock and records it; sound is rebuilt from the game's own list of what played when
import asyncio,base64,subprocess,sys,json,os,re
from playwright.async_api import async_playwright
INIT="""()=>{const g=window.__game,S=g.S;window.requestAnimationFrame=()=>0;let s=window.__seed||7;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};window.__STRIKE=1;window.__REC=1;
 S.squadron='A';S.leader='n1358';S.basics=true;S.cleared={0:1};S.deployed=['n1358','n1189','n1654'];S.lead='n1358';g.launch(0);const F=g.F;F.y=500;const v={x:0,y:0};const cv=document.querySelector('canvas');window.__god=1;
 window.__one=(fast)=>{const F=g.F;if(!F)return;F.crew.forEach(c=>{if(window.__god)c.hp=c.max});F.shield=0;
  for(const b of g.eb)if(Math.hypot(b.x-F.x,b.y-F.y)<17&&window.__god)b.gone=true;
  let tg=null,bd=1e9;const B=g.en.find(e=>e.type==='boss');if(B){const T=window.__aim;tg={x:T?T(F.t,B):B.x+44*Math.sin(F.t*1.1)}}else for(const e of g.en){if(e.dead||e.y<10||e.y>430)continue;const d=Math.abs(e.x-F.x)+(480-e.y)*.3;if(d<bd){bd=d;tg=e}}
  let want=tg?tg.x:180+90*Math.sin(F.t*.9);let dodge=0;for(const b of g.eb){const dy=F.y-b.y;if(dy>0&&dy<95&&Math.abs(b.x-F.x)<26)dodge+=(F.x<b.x?-1:1)*(95-dy)*.9}want=Math.max(34,Math.min(326,want+dodge));
  const sp=250,a=Math.max(-sp,Math.min(sp,(want-F.x)*5));v.x+=(a-v.x)*.14;F.x+=v.x/60;F.y=500+10*Math.sin(F.t*.8);if(!F.raid)F.inv=0;g.step(1/60)};
 window.__shot=()=>{g.draw();return cv.toDataURL('image/jpeg',.93).slice(23)}}"""
async def opened(p,url='demo.html',seed=7):
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=2); g.errs=[]; g.on('pageerror',lambda e:g.errs.append(str(e)))
    await g.add_init_script(f'window.__seed={seed}'); await g.goto('file://'+(url if url[0]=='/' else '/home/claude/r3/'+url)); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(900); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(900)
    if await g.query_selector('[data-act=filmSkip]'): await g.evaluate("document.querySelector('[data-act=filmSkip]').click()"); await g.wait_for_timeout(1500)
    await g.evaluate(INIT); return b,g
class Rec:
    def __init__(s,g,o,cap=None): s.g=g;s.o=o;s.ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-crf','25','-preset','medium','-pix_fmt','yuv420p',o],stdin=subprocess.PIPE); s.n=0
    async def go(s,n,ev=None,every=2):
        for i in range(n):
            if ev and i in ev: await s.g.evaluate(ev[i])
            for _ in range(every): await s.g.evaluate('__one()')
            s.ff.stdin.write(base64.b64decode(await s.g.evaluate('__shot()'))); s.n+=1
    def end(s): s.ff.stdin.close(); assert s.ff.wait()==0
