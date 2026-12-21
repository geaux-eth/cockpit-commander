import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(1200)
        await pg.screenshot(path='/home/claude/shots/b2_intro.png')
        for i in range(3):
            await pg.click('[data-act=bNext]'); await pg.wait_for_timeout(1500 if i==0 else 1500)
            await pg.screenshot(path=f'/home/claude/shots/b2_type{i}.png')
        await pg.click('[data-act=bNext]'); await pg.wait_for_timeout(1500); await pg.screenshot(path='/home/claude/shots/b2_choose.png')
        st=await pg.query_selector('#stage'); bb=await st.bounding_box(); k=bb['width']/360
        await pg.mouse.click(bb['x']+184*k, bb['y']+280*k); await pg.wait_for_timeout(1800)
        await pg.screenshot(path='/home/claude/shots/b2_confirm.png')
        print(await pg.evaluate('window.__game.brief'), errs)
        await b.close()
asyncio.run(main())
