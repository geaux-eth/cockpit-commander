import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(500)
        await pg.evaluate("window.__game.dropKind('rac')")
        for i in range(3): await pg.click('[data-act=bNext]'); await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(1300); await pg.screenshot(path='/home/claude/shots/b2_missing.png')
        await pg.click('[data-act=bNext]'); await pg.wait_for_timeout(1300); await pg.screenshot(path='/home/claude/shots/b2_choose.png')
        print(errs); await b.close()
asyncio.run(main())
