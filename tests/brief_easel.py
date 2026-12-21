import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(300)
        for i in range(40):
            s=await pg.evaluate('window.__game.brief')
            if s['step']=='choose': break
            await pg.click('#dlg'); await pg.wait_for_timeout(120)
        await pg.wait_for_timeout(2200); await pg.screenshot(path='/home/claude/shots/e_choose.png')
        st=await pg.query_selector('#stage'); bb=await st.bounding_box(); k=bb['width']/360
        await pg.mouse.click(bb['x']+184*k, bb['y']+260*k)
        prev=0
        for t,n in ((200,'e_t1'),(500,'e_t2'),(900,'e_t3'),(1600,'e_t4')):
            await pg.wait_for_timeout(t if n=='e_t1' else t-prev); prev=t
            await pg.screenshot(path=f'/home/claude/shots/{n}.png')
        print(errs); await b.close()

asyncio.run(main())
