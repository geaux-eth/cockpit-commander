# livetap.py <build> : a finger on a phone. Loads, taps, drags, loses or wins, taps again; checks the sound is running
import asyncio,sys; from playwright.async_api import async_playwright; import livetest as LT
async def m():
    async with async_playwright() as p:
        b,g=await LT.page(p,sys.argv[1],390,844); await g.evaluate('T.hi=200'); await g.mouse.click(195,620); await g.wait_for_timeout(1500)
        print('after tap',await g.evaluate('[T.mode,document.querySelector("#go").hidden,SND.state]'))
        await g.evaluate('()=>{while(T.g.t<4)T.upd(1/60)}'); await g.mouse.move(195,500); await g.mouse.down(); await g.mouse.move(60,420,steps=5); await g.wait_for_timeout(300)
        print('drag',await g.evaluate('[T.g.p.tx,T.g.p.ty]')); await g.evaluate('()=>{const t=T.g.t;while(T.g.t<t+.5)T.upd(1/60)}'); print('flew to',await g.evaluate('[T.g.p.x,T.g.p.y,T.g.p.w]')); await g.mouse.up()
        await g.evaluate('()=>{T.g.p.hp=0;T.g.p.down=.01;const t=T.g.t;while(T.g.t<t+6&&T.mode=="play")T.upd(1/60)}'); await g.wait_for_timeout(300); await g.screenshot(path='/tmp/live_end.png'); print('end',await g.evaluate('[T.mode,document.querySelector("#end").hidden]')); await g.click('#again'); await g.wait_for_timeout(400); print('again',await g.evaluate('[T.mode,T.g.p.hp,document.querySelector("#end").hidden]')); await b.close()
asyncio.run(m())
