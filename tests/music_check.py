import asyncio, sys
from playwright.async_api import async_playwright
URL=sys.argv[1] if len(sys.argv)>1 else 'file:///home/claude/flyer/index.html'
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':780}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(URL); await pg.wait_for_timeout(800)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(3000)
        print('after title tap', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(1500)
        print('hangar', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("()=>{const g=window.__game; g.mus}"); 
        await pg.click('[data-act=sel][data-i="-1"]'); await pg.wait_for_timeout(800); print('hangar after intro', (await pg.wait_for_timeout(15000)) or await pg.evaluate('window.__game.mus')); await pg.click('[data-act=office]'); await pg.wait_for_timeout(2500)
        print('office', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("()=>{window.__game.launch(0)}"); await pg.wait_for_timeout(2500)
        print('mission', await pg.evaluate('window.__game.mus'))
        await pg.evaluate("()=>{const g=window.__game; g.endMission('clear')}"); await pg.wait_for_timeout(1500)
        print('won', await pg.evaluate('window.__game.mus'))
        print(errs); await b.close()
asyncio.run(main())
