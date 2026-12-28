# the raid / theft / patrol pages and every won aircraft in the air, with the layout check on each page. won_craft.py <build> <out>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        L='/tmp/wsite'; os.makedirs(L,exist_ok=True); os.path.lexists(L+'/test') and os.remove(L+'/test'); os.symlink(D,L+'/test'); port=serve(L); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); errs=[]
        async def page(q):
            c=await b.new_context(viewport={'width':390,'height':693},device_scale_factor=2,has_touch=True); g=await c.new_page(); g.on('pageerror',lambda e:(errs.append(str(e)[:300]),print('ERR',str(e)[:300]))); await g.goto(f'http://127.0.0.1:{port}/test/index.html{q}'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(1500); return g
        async def snap(g,k): await g.screenshot(path=f'{O}/{k}.png'); [print('LAYOUT',k,q) for q in await g.evaluate(JS)]
        for k in ('raid','theft'): g=await page('?job='+k); await snap(g,k+'_pick'); 
        for k,ok in (('raid',1),('raid',0),('theft',1),('theft',0)):
            for a in ((0,2) if ok else (3,)):
                await g.evaluate(f"(()=>{{const G=window.__game;G.job('{k}',{a});const F=G.F;if(!F)return;F.score=4200;F.crew[0].xp=520;F.crew[0].p.xp+=520;F.job.T.forEach((q,i)=>{{if(i<9)q.dead=1}});if(!{ok})F.job.lost=1;G.endMission('{'clear' if ok else 'fail'}')}})()"); await g.wait_for_timeout(1600); await snap(g,f'{k}_{"won" if ok else "lost"}{a}')
        g=await page('?job=patrol'); await snap(g,'pick'); 
        for i in range(6):
            for t in ('cock','bear','rac'): await g.evaluate(f"window.__game.S.fly.{t}={i}")
            if i==0: await g.click('[data-act=pickTurn][data-d="-1"]',force=True); await g.wait_for_timeout(300); await snap(g,'pick_own'); await g.click('[data-act=pickTurn][data-d="1"]',force=True)
            await g.evaluate("window.__game.F||0"); 
            if i in (0,3): await g.click('[data-act=pickGo]',force=True); await g.wait_for_timeout(1700); await g.screenshot(path=f'{O}/takeoff{i}.png'); await g.wait_for_function('!window.__game.DEP',timeout=120000)
            else: await g.evaluate("window.__game.launch(0,false,true)")
            for t,id in (('cock','n1358'),('bear','n1189'),('rac','n1654')):
                await g.evaluate(f"(()=>{{const G=window.__game,F=G.F;F.cur=F.crew.findIndex(c=>c.p.id==='{id}');F.swapFx=null;F.inv=0;F.fog=0;F.crew.forEach(c=>c.hp=c.max);F.x=120;F.y=430}})()"); await g.wait_for_timeout(1500); await g.screenshot(path=f'{O}/fly{i}_{t}.png')
            await g.evaluate("window.__game.pickCraft&&window.__game.pickCraft(0,true)"); await g.wait_for_timeout(300)
        print('errors',errs); await b.close()
asyncio.run(main())
