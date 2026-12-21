# pilot voices in the Hangar: swiping to a pilot plays his first line, deploying plays his second
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox','--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(viewport={'width':390,'height':780}); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/flyer/index.html'); await pg.wait_for_timeout(1500)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(300)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(2500)
        for i in range(5): await pg.click('[data-act=nextp]'); await pg.wait_for_timeout(500)
        dep = await pg.query_selector('[data-act=deploy]')
        if dep: await dep.evaluate('b => b.click()'); await pg.wait_for_timeout(500)
        print('count', await pg.evaluate("JSON.stringify(Object.fromEntries(Object.entries(window.__game.sfx.count).filter(([k])=>k.startsWith('vo')||k==='click')))"))
        print('errors', errs); await b.close()
asyncio.run(main())
