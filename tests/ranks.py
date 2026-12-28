# the map's pencil marks, the Squad Leader's ranks page, a promotion after a win, and what each rank gives. ranks.py <build> <out>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate
        async def snap(k,w=900): await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        async def at(x,y): r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        won=lambda n: ev(f"(()=>{{const S=window.__game.S;S.cleared={{}};for(let i=0;i<{n};i++)S.cleared[i]=true;S.stage={n};S.held={{0:1}}}})()")
        await won(3); await ev("window.__game.openMap()"); await snap('map1',2000); await at(290,105); await snap('map2',1200)
        for n in (0,3,6,7):
            await won(n); await ev("window.__game.hangar()"); await g.wait_for_timeout(700); await g.click('[data-act=fileOpen]',force=True); await snap(f'file{n}'); await g.click('[data-act=ranks]',force=True); await snap(f'ranks{n}'); await g.click('[data-act=fileOpen]',force=True); await g.wait_for_timeout(400)
            await ev("window.__game.launch?window.__game.launch(0):0"); await g.wait_for_timeout(700); print(n,await ev("(()=>{const F=window.__game.F;return F?JSON.stringify({bombs:F.bombs,shield:F.shield,form:F.form,hp:F.crew.map(c=>c.max)}):'no F'})()"))
            if n==7: await snap('major',900)
            if n in(6,): await snap('captain',600)
            await ev("window.__game.F&&window.__game.endMission('quit')")
        await won(1); await ev("window.__game.launch(1)"); await g.wait_for_timeout(600); await ev("window.__game.endMission('clear')"); await snap('clear',1500); await g.click('[data-act=next],[data-act=hangar]',force=True); await snap('promoted',1200)
        print('errors',g.errs[:4]); await b.close()
asyncio.run(main())
