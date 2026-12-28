# do the Dec 28 sounds play, each at its moment, and does every place have its own music? sounds_dec28.py <build>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],w=390,h=700,dpr=1); ev=g.evaluate; C=lambda:ev("JSON.stringify(Object.fromEntries(['whistle','toff','flyby','tada','tele'].map(k=>[k,window.__game.sfx.count[k]||0])))")
        await g.mouse.click(5,5); await g.wait_for_timeout(2500); print('ac',await ev("window.__game.sfx.loaded+' of '+window.__game.sfx.of"))
        await ev("(()=>{const S=window.__game.S;S.stage=6;S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};window.__game.hangar()})()"); await g.wait_for_timeout(2500)
        await g.click('[data-act=toJob]',force=True); await g.wait_for_timeout(3500); print('board',await C())
        await ev("window.__game.goJob('raid',3)"); await g.wait_for_timeout(1500); print('takeoff',await C()); await g.wait_for_function('window.__game.F&&window.__game.F.job',timeout=60000); await g.wait_for_timeout(1500); await g.mouse.click(200,300); await g.wait_for_timeout(700); print('bomb',await C())
        await ev("window.__game.F.job.how=0;window.__game.F.job.T.forEach(q=>q.dead=1);window.__game.F.crew[0].p.lvl++;window.__game.F.crew[0].p.pts++"); await g.wait_for_timeout(2500); print('prize flies',await C()); await g.wait_for_timeout(5500); print('page',await ev("document.querySelector('.sheet4 .t')?.textContent"),await C())
        for i in range(8): await ev(f"window.__game.launch({i})"); await g.wait_for_timeout(2600); m=await ev("JSON.stringify(window.__game.mus)"); print(i+1,m[:200])
        print('errors',g.errs); await b.close()
asyncio.run(main())
