import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        for sx,nm in ((85,'cock'),(184,'bear'),(278,'rac')):
            pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
            await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(700); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(300)
            for i in range(40):
                s=await pg.evaluate('window.__game.brief')
                if s['step']=='choose': break
                await pg.click('#dlg'); await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(1800)
            st=await pg.query_selector('#stage'); bb=await st.bounding_box(); k=bb['width']/360
            await pg.mouse.click(bb['x']+sx*k, bb['y']+250*k); await pg.wait_for_timeout(900); await pg.screenshot(path=f'/home/claude/shots/seat_{nm}_sit.png')
            await pg.wait_for_timeout(1700); await pg.screenshot(path=f'/home/claude/shots/seat_{nm}_up.png')
            print(nm, await pg.evaluate('window.__game.brief'), errs); await pg.close()
        await b.close()
asyncio.run(main())
