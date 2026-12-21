import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(800); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(500)
        for i in range(4): await pg.click('[data-act=bNext]'); await pg.wait_for_timeout(150)
        await pg.click('[data-act=school]'); await pg.wait_for_timeout(1500)
        r=await pg.evaluate('''()=>{const g=window.__game,F=g.F;F.inv=1;for(let i=0;i<60*260;i++){g.step(1/60);if(g.state==='ui')break}return {state:g.state,crew:F&&F.crew.length}}''')
        await pg.wait_for_timeout(600); await pg.screenshot(path='/home/claude/shots/b2_demo_end.png')
        btn=await pg.query_selector('[data-act=toBrief]'); print(r, 'toBrief button:', bool(btn), errs)
        if btn: await btn.click(); await pg.wait_for_timeout(500); print(await pg.evaluate('window.__game.brief'))
        await b.close()
asyncio.run(main())
