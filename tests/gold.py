# photographs the Golden Gunner's perks: python3 tests/gold.py <build> <out>
import sys,os; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
B,O=sys.argv[1],sys.argv[2]; os.makedirs(O,exist_ok=True); L='/tmp/gsite'; os.makedirs(L,exist_ok=True)
if os.path.lexists(L+'/test'): os.remove(L+'/test')
os.symlink(B,L+'/test')
async def main():
    port=serve(L)
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':390,'height':700},device_scale_factor=2,has_touch=True,is_mobile=True); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',e)); n=0
        js=open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1]
        async def sn(k,w=900):
            nonlocal n; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n:02d}_{k}.png'); n+=1; [print('LINES',k,q) for q in await g.evaluate(js)]
        async def tap(q,w=500): await g.click(q,force=True); await g.wait_for_timeout(w)
        await g.goto(f'http://127.0.0.1:{port}/test/index.html?job=gold'); await g.wait_for_selector('[data-act=goldDemo]',timeout=30000); await sn('prize',1500); await tap('[data-act=goldDemo]'); await sn('pin',1500); await tap('[data-act=goldDemo]',1500); await sn('cabinet'); await tap('[data-act=leaveOffice]',2500); await sn('hangar',2500)
        ids=await g.evaluate("[...['cock','bear','rac']].map(t=>__game.S.pilots.find(p=>p.type===t).id)")
        for i in ids:
            await g.evaluate("i=>__game.openWs?__game.openWs(i):0",i); await sn('ws_'+i,1200)
            if not await g.query_selector('[data-k=guns]'): print('no ws'); break
            await tap('[data-act=wsSlot][data-k=guns]',2600); await tap('[data-act=wsTier][data-t="3"]',900); await sn('guns_'+i)
            if i==ids[0]: await tap('[data-act=wsInstall]',1500); await sn('installed'); await tap('[data-act=wsSlot][data-k=""]',1600); await sn('ws_after'); await tap('[data-act=gilt]',900); await sn('factory'); await tap('[data-act=gilt]',500)
        await b.close()
asyncio.run(main())
