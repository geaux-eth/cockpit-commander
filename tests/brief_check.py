import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800); await pg.click('[data-act=titleGo]',force=True)
        await pg.wait_for_timeout(450); await pg.screenshot(path='/home/claude/shots/d_typing.png')
        await pg.wait_for_timeout(1600); await pg.screenshot(path='/home/claude/shots/d_page.png')
        async def step(): return await pg.evaluate('window.__game.brief')
        # tap through to the fighter
        for i in range(12):
            await pg.click('#dlg'); await pg.wait_for_timeout(250)
            s=await step()
            if s['step']=='type': break
        await pg.wait_for_timeout(2600); await pg.screenshot(path='/home/claude/shots/d_type0.png')
        for i in range(30):
            s=await step()
            if s['step']=='choose': break
            await pg.click('#dlg'); await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(3500); await pg.screenshot(path='/home/claude/shots/d_choose.png')
        st=await pg.query_selector('#stage'); bb=await st.bounding_box(); k=bb['width']/360
        await pg.mouse.click(bb['x']+184*k, bb['y']+280*k); await pg.wait_for_timeout(500)
        for i in range(8):
            await pg.click('#dlg', position={'x':40,'y':60}); await pg.wait_for_timeout(300)
        await pg.wait_for_timeout(2500); await pg.screenshot(path='/home/claude/shots/d_confirm.png')
        print(await step(), errs); await b.close()
asyncio.run(main())
