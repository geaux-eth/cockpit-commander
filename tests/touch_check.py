# Finger steering: each aircraft must move at its own speed, engine tiers must count, slow drags must track the finger, and a finger-only bot must clear Mission 1.
import asyncio, sys
from playwright.async_api import async_playwright
SPEED='''()=>{const g=window.__game,c=document.querySelector('canvas');c.setPointerCapture=()=>{};const r=c.getBoundingClientRect();
 const ev=(t,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:1,clientX:r.left+x/360*r.width,clientY:r.top+y/640*r.height,bubbles:true}));
 const out={};
 for(const ty of ['cock','bear','rac'])for(const eng of [0,2]){
  g.launch(0);const F=g.F;F.crew[F.cur]={...F.crew[F.cur]};const p=F.crew[F.cur].p;const keep=[p.type,JSON.stringify(p.up||null)];p.type=ty;(p.up=p.up||{}).engine=eng;
  const go=(per,n)=>{F.x=20;F.y=500;F.to=null;let x=20;ev('pointerdown',x,450);const x0=F.x;for(let i=0;i<n;i++){x+=per;ev('pointermove',x,450);F.inv=1;g.step(1/60)}const v=(F.x-x0)/(n/60);return [v,x,x0]};
  const fast=Math.round(go(25,20)[0]);                       // a hard flick, ~2100 px/s asked for
  const a=F.x;let x=520;let n=0;while(F.x>=a-1&&n<60){x-=8;ev('pointermove',x,450);F.inv=1;g.step(1/60);n++} // turn back
  ev('pointerup',x,450);
  const s=go(2,60),lag=Math.round((60*2*1.4)-(F.x-20));ev('pointerup',s[1],450);
  out[ty+' engine '+(eng+1)]={flick_px_s:fast,turn_back_frames:n,slow_drag_lag_px:lag};
  p.type=keep[0];p.up=JSON.parse(keep[1])||undefined;
 } return out}'''
BOT='''(ty)=>{const g=window.__game,c=document.querySelector('canvas');c.setPointerCapture=()=>{};const r=c.getBoundingClientRect();
 const ev=(t,x,y)=>c.dispatchEvent(new PointerEvent(t,{pointerId:1,clientX:r.left+x/360*r.width,clientY:r.top+y/640*r.height,bubbles:true}));
 g.launch(0);const F=g.F;const p=F.crew[F.cur].p;p.type=ty;let x=180,hits=0,lh=null;ev('pointerdown',x,500);
 for(let i=0;i<60*230;i++){let tg=null,bd=1e9;for(const e of g.en){if(e.dead||e.y<0||e.y>520)continue;const d=Math.abs(e.x-F.x)+(560-e.y)*.3;if(d<bd){bd=d;tg=e}}
  let tx=tg?tg.x:g.boss?g.boss.x:180;for(const b of g.eb){if(b.y>F.y-90&&b.y<F.y+10&&Math.abs(b.x-F.x)<22)tx=F.x+(b.x<F.x?60:-60)}
  x+=Math.max(-7,Math.min(7,(tx-F.x)/1.4));ev('pointermove',x,500);
  const cc=F.crew[F.cur],h=cc?cc.hp:0;if(lh!==null&&h<lh)hits++;lh=h;g.step(1/60);if(g.state!=='play')break}
 return {t:+F.t.toFixed(0),pct:Math.round(100*F.downed/Math.max(1,F.spawned)),hits,state:g.state,ended:F.ended,boss:g.boss?Math.round(100*g.boss.hp/g.boss.maxhp):null}}'''
async def main(path):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for job in ['speed','cock','bear','rac']:
            pg=await b.new_page(viewport={'width':390,'height':844}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file://'+path); await pg.wait_for_timeout(500); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(200)
            await pg.wait_for_function('window.__game',timeout=60000)
            await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(300)
            res=await (pg.evaluate(SPEED) if job=='speed' else pg.evaluate(BOT,job))
            if job=='speed':
                for k,v in res.items(): print(k,v)
            else: print('finger bot',job,res)
            if errs: print('ERRORS',errs[:3])
            await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1]))
