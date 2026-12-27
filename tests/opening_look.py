import asyncio,sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
from playwright.async_api import async_playwright
from PIL import Image
async def main():
    async with async_playwright() as p:
        port=serve('/home/claude/deploytest'); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required']); c=await b.new_context(viewport={'width':390,'height':676},device_scale_factor=2,has_touch=True); g=await c.new_page(); E=[]; g.on('pageerror',lambda e:E.append(str(e)))
        await g.add_init_script("window.__pl=[];const o=AudioBufferSourceNode.prototype.start;AudioBufferSourceNode.prototype.start=function(...a){__pl.push([Math.round(performance.now()),+(this.buffer?this.buffer.duration:0).toFixed(2)]);return o.apply(this,a)};window.__os=0;const q=OscillatorNode.prototype.start;OscillatorNode.prototype.start=function(...a){__os++;return q.apply(this,a)}")
        await g.goto(f'http://127.0.0.1:{port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(1500); F=[]
        async def s(n): await g.screenshot(path=f'/tmp/l_{n}.png'); F.append(f'/tmp/l_{n}.png')
        await s('title_new'); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(1500); await g.click('[data-act=filmSkip]',force=True); await g.evaluate("__pl.length=0;__os=0;window.__t0=performance.now()")
        await g.wait_for_timeout(2600); await s('p1'); print('page1 sounds',await g.evaluate("__pl.filter(x=>x[1]<.5).map(x=>Math.round(x[0]-__t0)+':'+x[1])"),'synth',await g.evaluate('__os'))
        await g.click('#dlg'); await g.wait_for_timeout(2500); await s('p2'); await g.click('#dlg'); await g.wait_for_timeout(3000); await s('p3')
        await g.evaluate("__pl.length=0;__t0=performance.now()"); await g.click('#dlg'); await g.wait_for_timeout(420); await s('t0a'); await g.wait_for_timeout(200); await s('t0b'); await g.wait_for_timeout(3000); await s('t0c'); print('fighter',await g.evaluate("__pl.filter(x=>x[1]<.8).map(x=>Math.round(x[0]-__t0)+':'+x[1])"))
        for n in range(30):
            if await g.query_selector('[data-act=bKind]') : break
            await g.click('#dlg'); await g.wait_for_timeout(500)
            if n==5: await g.wait_for_timeout(1500); await s('bear')
        for n in range(12): await g.click('#dlg .dt',force=True); await g.wait_for_timeout(250)
        await g.wait_for_timeout(800); await s('kind'); print('synth',await g.evaluate('__os'),'errors',E)
        await g.evaluate("localStorage.setItem('cc-test-v2','');localStorage.setItem('sl-film','1')"); await g.reload(); await g.wait_for_function('window.__game&&window.__game.artReady'); await g.wait_for_timeout(1500); await s('title_again'); print(await g.evaluate("(()=>{const s=document.querySelector('#ui').getBoundingClientRect(),k=s.height/640,a=document.querySelector('[data-act=titleGo]').getBoundingClientRect(),z=document.querySelector('[data-act=film]').getBoundingClientRect(),t=document.querySelector('.titleTap').getBoundingClientRect();return ['gap above',(a.top-t.top)/k,'gap below',(s.bottom-z.bottom)/k]})()"))
        I=[Image.open(f).convert('RGB') for f in F]; I=[i.resize((390,676)) for i in I]; n=6; S=Image.new('RGB',(n*396,680*((len(I)+n-1)//n))); [S.paste(i,((k%n)*396,(k//n)*680)) for k,i in enumerate(I)]; S.save('/tmp/s.png'); await b.close()
asyncio.run(main())
