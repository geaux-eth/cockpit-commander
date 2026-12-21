# hat counter in flight and the green MISSION CLEAR stamp, on a phone
import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':390,'height':780}, device_scale_factor=2, has_touch=True, is_mobile=True); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('http://localhost:8765/flyer/index.html'); await pg.wait_for_timeout(1500)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(400)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.fill('#sqn','A'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(2000)
        await pg.evaluate("()=>window.__game.launch(0)"); await pg.wait_for_timeout(9000)
        await pg.evaluate("()=>{window.__game.F.hats=7}"); await pg.wait_for_timeout(300)
        await pg.screenshot(path='shots/hud_hats.png')
        await pg.evaluate("()=>window.__game.endMission('clear')"); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='shots/debrief_clear.png')
        print('errors', errs); await b.close()
asyncio.run(main())
