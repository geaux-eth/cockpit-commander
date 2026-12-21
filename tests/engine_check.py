import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':780}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(300)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>window.__game.launch(0)"); await pg.wait_for_timeout(1500)
        print('flying', await pg.evaluate('window.__game.mus'))
        print(await pg.evaluate('()=>window.__game.F.crew.map(c=>c.p.type)')); await pg.evaluate("()=>{const g=window.__game; const i=g.F.crew.findIndex(c=>c.p.type!==g.F.crew[0].p.type); g.swapTo(i<0?1:i)}"); await pg.wait_for_timeout(1200)
        print('swapped', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("()=>{const g=window.__game; g.F.t=155.5}"); await pg.wait_for_timeout(9000)
        print('boss', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("()=>{const g=window.__game; g.endMission('clear')}"); await pg.wait_for_timeout(1500)
        print('after', await pg.evaluate('window.__game.mus'), errs); await b.close()
asyncio.run(main())
