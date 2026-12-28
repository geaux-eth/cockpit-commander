# photographs what the 10:18 pm round changed: the file's Upgrade button, place names, the board, the medal cabinet, the pages after a duel. ops_pages.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate; n=[0]
        async def snap(k,w=600): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LINES',k,q) for q in await g.evaluate(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        async def at(x,y):
            r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        await ev("(()=>{const G=window.__game,S=G.S;S.hats={0:12};S.cleared={0:true,1:true,2:true};S.stage=3;S.points=61250;S.best=29250;S.bests={0:29250,1:18400,2:13600};S.medals={0:true,2:true};S.aces={0:1,2:1};S.raids={0:1,2:1,1:1};S.thefts={0:1,2:1};S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));G.pilot('n1654').pts=2;G.pilot('n1654').kit=0;G.pilot('n1189').kit=1;G.pilot('n1358').pts=1;delete G.pilot('n1358').kit;G.openMap()})()")
        await snap('map',1200); await ev("window.__game.turn(1)"); await snap('wall',1000); await at(255,390); await snap('cabinet',1500); await at(50,280); await snap('box_agarica',1300); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(1100); await at(225,280); await snap('box_daggers',1300); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(1100); await at(225,380); await snap('box_prodesta',1300); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(1100); await at(180,150); await snap('gold',2200); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(900)
        await ev("(()=>{const G=window.__game;G.pilot('n1654').mia=null;G.pilot('n1189').mia={k:'rescue'};G.turn(0)})()"); await g.wait_for_timeout(700); await at(130,200); await snap('board',1300)
        await ev("(()=>{const G=window.__game;delete G.pilot('n1189').mia;G.turn(0)})()"); await g.wait_for_timeout(500); await at(130,200); await g.wait_for_timeout(1200); await at(105,312); await snap('board_duel',700)
        async def end(js,k): await ev(f"(()=>{{const G=window.__game;{js}}})()"); await snap(k,3600)
        await end("G.hangar();G.job('duel',2);const F=G.F;F.score=4200;F.crew[0].xp=580;F.crew[0].p.xp+=580;G.endMission('clear')",'won')
        await end("G.hangar();G.job('duel',5);const F=G.F;F.score=900;G.endMission('fail')",'lost')
        await end("G.hangar();G.launch(2);const F=G.F;F.score=19250;F.spawned=100;F.downed=85;G.endMission('clear')",'clear')
        await ev("window.__game.hangar()"); await g.wait_for_timeout(700)
        for k in ('n1358','n1189','n1654'):
            await ev(f"(()=>{{const G=window.__game;G.hangar();G.goSel(G.S.pilots.findIndex(p=>p.id==='{k}'))}})()"); await g.wait_for_timeout(1500); await g.click('[data-act=fileOpen]',force=True); await snap('file_'+k,900)
        await ev("(()=>{const G=window.__game;G.hangar();G.launch(1)})()"); await snap('banner',900)
        print('errors',g.errs[:4]); await b.close()
asyncio.run(main())
