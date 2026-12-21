# sound effects: every sound loads, and a real mission fires guns, hits, kills, parachutes, the alarm and the boss's death
import asyncio, sys, json
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765/flyer/index.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':780}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(300)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(2500)
        print('loaded', await pg.evaluate('JSON.stringify({l:window.__game.sfx.loaded,of:window.__game.sfx.of})'))
        await pg.evaluate("()=>window.__game.launch(0)"); await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{const g=window.__game; g.F.inv=0; setInterval(()=>{if(g.F&&g.F.crew){g.F.crew.forEach(c=>c.hp=Math.max(c.hp,2))}},50)}")
        await pg.wait_for_timeout(12000)
        for t in ['cock','bear','rac']:
            await pg.evaluate(f"()=>{{const g=window.__game;const i=g.F.crew.findIndex(c=>c.p.type==='{t}'); if(i>=0) g.swapTo(i)}}"); await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>{const g=window.__game; g.F.crew.forEach(c=>{c.p.up=Object.assign({},c.p.up,{guns:2})})}")
        for t in ['cock','bear','rac']:
            await pg.evaluate(f"()=>{{const g=window.__game;const i=g.F.crew.findIndex(c=>c.p.type==='{t}'); if(i>=0) g.swapTo(i)}}"); await pg.wait_for_timeout(2000)
        await pg.evaluate("()=>{const g=window.__game; g.F.t=155.5}"); await pg.wait_for_timeout(6000)
        print('boss?', await pg.evaluate("()=>{const g=window.__game; const e=g.boss; if(!e) return 'none'; e.t=9; g.hurt(e,1e6,'cock'); return 'killed '+e.dead}")); await pg.wait_for_timeout(1500)
        print('count', await pg.evaluate('JSON.stringify(window.__game.sfx.count)'))
        print('errors', errs); await b.close()
asyncio.run(main())
