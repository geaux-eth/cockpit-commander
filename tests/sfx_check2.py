# sound pass 2: chatter, radio, whizzes, enemy fire, casings, crashes, coughs on the last hit, a pilot going down, the stings, Hangar clicks
import asyncio, sys
from playwright.async_api import async_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765/flyer/index.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':780}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(1500)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(300)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(2500)
        print('loaded', await pg.evaluate('JSON.stringify([window.__game.sfx.loaded,window.__game.sfx.of])'))
        await pg.evaluate("()=>window.__game.launch(0)"); await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{const g=window.__game; window.__keep=setInterval(()=>{if(g.F&&g.F.crew)g.F.crew.forEach(c=>{if(!c.down)c.hp=Math.max(c.hp,2)})},50)}")
        await pg.wait_for_timeout(14000)
        await pg.evaluate("()=>{clearInterval(window.__keep); const g=window.__game; window.__keep=setInterval(()=>{if(g.F&&g.F.crew){const c=g.F.crew[g.F.cur]; c.hp=1; g.F.inv=5}},50)}")
        await pg.wait_for_timeout(9000)
        await pg.evaluate("()=>{clearInterval(window.__keep); const g=window.__game; g.F.inv=0; g.F.crew[g.F.cur].hp=0.0001}")
        await pg.wait_for_timeout(3000)
        print('mus during', await pg.evaluate("JSON.stringify(window.__game.mus)"))
        await pg.evaluate("()=>window.__game.endMission('clear')"); await pg.wait_for_timeout(800)
        print('after clear', await pg.evaluate("JSON.stringify(window.__game.mus.sting)"))
        print('count', await pg.evaluate('JSON.stringify(window.__game.sfx.count)'))
        print('errors', errs); await b.close()
asyncio.run(main())
