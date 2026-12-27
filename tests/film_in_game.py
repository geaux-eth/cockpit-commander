import asyncio,sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        port=serve('/home/claude/cockpit-commander/test'); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport={'width':390,'height':676},device_scale_factor=2); g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
        await g.goto(f'http://127.0.0.1:{port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=120000); await g.wait_for_timeout(1200); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(2500)
        print(await g.evaluate("(()=>{const v=document.querySelector('video');return [v.duration,v.currentTime,v.paused,v.muted,v.error&&v.error.message]})()"))
        await g.evaluate("document.querySelector('video').playbackRate=1"); await g.wait_for_timeout(1300); await g.screenshot(path='/tmp/b.png'); await g.evaluate("document.querySelector('video').playbackRate=8"); await g.wait_for_timeout(14000); await g.screenshot(path='/tmp/c.png'); print('after:',await g.evaluate("document.querySelector('#dlg')?.innerText"),E); await b.close()
asyncio.run(main())
