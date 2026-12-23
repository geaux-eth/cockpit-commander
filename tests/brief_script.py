# Walk the Briefing Room and print every page Orpington says; screenshot the main steps, the flying video and its big view. Usage: brief_script.py file.html
import asyncio, sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        pg=await b.new_page(viewport={'width':390,'height':844},device_scale_factor=2); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+sys.argv[1]); await pg.wait_for_timeout(900); await pg.click('[data-act=titleGo]',force=True); await pg.wait_for_timeout(300)
        seen=[]; last=None; big=False
        for i in range(60):
            await pg.click('#dlg',position={'x':60,'y':70}); await pg.wait_for_timeout(150)
            st=await pg.evaluate('window.__game.brief'); tx=await pg.inner_text('#dt'); full=st['step']+(str(st['ti']) if st['step']=='type' else '')
            if (full,tx)!=last and (not seen or seen[-1]!=(full,tx)): seen.append((full,tx))
            last=(full,tx)
            if st['step']=='type' and not big and len(seen)>1 and seen[-2][0]==full:
                big=st['ti']==1
                await pg.wait_for_timeout(1500); await pg.screenshot(path=f'/home/claude/shots/r_type{st["ti"]}.png')
                if big:
                    await pg.click('#pv2'); await pg.wait_for_timeout(1200); await pg.screenshot(path='/home/claude/shots/r_big.png'); print('video playing:',await pg.evaluate("(()=>{const v=document.querySelector('.flyb video');return [v.currentTime>.3,v.paused,v.videoWidth]})()")); await pg.click('.flyb'); await pg.wait_for_timeout(200); print('closed:',await pg.evaluate("!document.querySelector('.flyb')"))
            if st['step']=='choose' and await pg.evaluate("document.getElementById('dmenu').classList.contains('on')"): break
        await pg.wait_for_timeout(1800); await pg.screenshot(path='/home/claude/shots/r_choose.png')
        full=[t for k,(s,t) in enumerate(seen) if k==len(seen)-1 or not (seen[k+1][0]==s and seen[k+1][1].startswith(t))]
        for t in full: print(' |',t)
        bb=await (await pg.query_selector('#stage')).bounding_box(); await pg.mouse.click(bb['x']+bb['width']*.51,bb['y']+bb['height']*.72); await pg.wait_for_timeout(1800); await pg.click('#dlg',position={'x':60,'y':70}); await pg.wait_for_timeout(1500); await pg.screenshot(path='/home/claude/shots/r_confirm.png'); print(' |',await pg.inner_text('#dt')); print(errs); await b.close()
asyncio.run(main())
