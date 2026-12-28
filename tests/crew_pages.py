# photographs Ground Crew's pages: the board's card, before the attack, after it (held, held again, overrun), the flag on the map; with the layout check. crew_pages.py <build> <out>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate
        async def snap(k,w=900): await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        async def at(x,y):
            r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:true};S.stage=1;S.points=21250;S.best=19250;S.bests={0:19250};S.sup=130;S.held={};S.def={};G.openMap()})()"); await g.wait_for_timeout(1200); await ev("window.__game.turn(0)"); await g.wait_for_timeout(1000); await at(130,200); await snap('board',1300)
        await g.click('[data-act=jobGo]',force=True); await snap('before'); await g.click('[data-act=crewBuy][data-k=gun2]',force=True); await snap('bought'); await g.click('[data-act=crewWho][data-d="1"]',force=True); await snap('who')
        async def end(js,how,k): await ev(f"(()=>{{const G=window.__game;G.crewStart(0);const F=G.F;F.downed=57;F.spawned=65;F.score=15420;F.gc.t=84;{js};G.endMission('{how}')}})()"); await snap(k)
        await end('','fail','overrun'); await end('','clear','held'); await end('','clear','again'); await ev("window.__game.openMap()"); await snap('map',1500)
        print('errors',g.errs[:4],await ev("JSON.stringify([window.__game.S.sup,window.__game.S.held,window.__game.S.def,window.__game.S.gunner])")); await b.close()
asyncio.run(main())
