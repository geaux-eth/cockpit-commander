import asyncio, json
from playwright.async_api import async_playwright
JS = r'''()=>{
 const g=window.__game, S=g.S, out=[];
 const crewIdx = type => g.F.crew.findIndex(c=>c.p.type===type);
 for (const type of ['cock','bear','rac']) for (let gt=0; gt<3; gt++) for (let pw=1; pw<=4; pw++) {
   // boss: time to kill from full health, plane parked under it, invincible
   g.launch(0); S.pilots.forEach(p=>p.up={armor:0,engine:0,guns:gt});
   let i=crewIdx(type); g.F.swapT=0; if(i>0) g.swapTo(i); g.F.swapFx=null; g.F.swapT=0;
   g.F.t=67.5; let n=0; while(!g.boss && n<60*20){g.F.inv=9;g.step(1/60);n++}
   const bs=g.boss; let t=0; if(bs){ bs.hp=bs.maxhp; while(bs.hp>0 && !bs.dead && t<180){ g.F.pow=pw; g.F.inv=9; g.F.x=bs.x; g.F.y=Math.min(560,bs.y+230); g.step(1/60); t+=1/60 } }
   // regular Gnomes: how many go down in 40 s of normal waves, tracking the nearest one
   g.launch(0); S.pilots.forEach(p=>p.up={armor:0,engine:0,guns:gt});
   i=crewIdx(type); g.F.swapT=0; if(i>0) g.swapTo(i); g.F.swapFx=null; g.F.swapT=0; g.F.t=4;
   const d0=g.F.downed; for(let k=0;k<60*40;k++){ g.F.pow=pw; g.F.inv=9; const es=g.en.filter(e=>!e.dead&&e.y>0&&e.y<520); if(es.length){ es.sort((a,b)=>b.y-a.y); g.F.x+= (es[0].x-g.F.x)*.08 } g.step(1/60) }
   out.push({type,guns:gt+1,pow:pw,bossSec:+t.toFixed(1),downed40s:g.F.downed-d0, spawned:g.F.spawned});
 }
 g.endMission('quit'); return out }'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(500); await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(200)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(300)
        r = await pg.evaluate(JS); json.dump(r, open('/home/claude/shots/balance.json','w')); print(errs)
        for x in r: print(x)
        await b.close()
asyncio.run(main())
