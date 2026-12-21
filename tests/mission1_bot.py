import asyncio, json
from playwright.async_api import async_playwright
JS='''(inv)=>{const g=window.__game;g.launch(0);const F=g.F;let hits=0,lastHp=null,firstBoss=null,lostAt=null;
 const hpOf=()=>{const c=F.crew[F.cur];return c?c.hp:0};
 for(let i=0;i<60*175;i++){
   if(inv)F.inv=1;
   // bot: slide under the nearest Gnome, keep a little away from enemy shots
   let tg=null,bd=1e9;for(const e of g.en){if(e.dead||e.y<0||e.y>520)continue;const d=Math.abs(e.x-F.x)+(560-e.y)*.3;if(d<bd){bd=d;tg=e}}
   let tx=tg?tg.x:180;for(const b of g.eb){if(b.y>F.y-90&&b.y<F.y+10&&Math.abs(b.x-F.x)<22)tx=F.x+(b.x<F.x?60:-60)}
   F.x+=Math.max(-4,Math.min(4,tx-F.x));
   const h=hpOf(); if(lastHp!==null&&h<lastHp)hits++; lastHp=h;
   g.step(1/60);
   if(g.boss&&firstBoss===null)firstBoss=F.t;
   if(g.state!=='play'){lostAt=F.t;break}
 }
 return {t:+F.t.toFixed(1),boss:firstBoss&&+firstBoss.toFixed(1),spawned:F.spawned,downed:F.downed,pct:Math.round(100*F.downed/Math.max(1,F.spawned)),hits,lost:lostAt,state:g.state,bossHp:g.boss?Math.round(100*g.boss.hp/g.boss.maxhp):null}}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        for inv in [1,0]:
            pg = await b.new_page(); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
            await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(400); await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(200)
            await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(300)
            print('inv' if inv else 'real', await pg.evaluate(JS, inv), errs); await pg.close()
        await b.close()
asyncio.run(main())
