# someone with no pilot: the visitor page, his way into Ground Crew and back; then the hat rack and the map's flags. visitor.py <build> <out>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead=None,w=390,h=693,dpr=2); ev=g.evaluate
        async def snap(k,w=900): await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        async def tap(s): await g.click(s,force=True)
        for L,n in (('[]','none'),("[{id:304,species:'Gnome'},{id:450,species:'Gnome'}]",'two')):
            await ev(f"window.dispatchEvent(new MessageEvent('message',{{origin:'https://www.nibblethis.wtf',data:{{type:'nibbles-nibbles',nibbles:{L}}}}}))"); await snap(n+'_home',2500); await tap('[data-act=guest]'); await g.wait_for_timeout(500); await tap('[data-act=guestGo][data-k=crew]'); await snap(n+'_page'); await tap('[data-act=crewGo]'); await snap(n+'_play',3000)
            await ev("(()=>{const G=window.__game,F=G.F;F.downed=57;F.spawned=65;F.score=15420;F.gc.t=84;G.endMission('clear')})()"); await snap(n+'_held'); await tap('[data-act=crewNext]'); await snap(n+'_next'); await tap('[data-act=crewGo]'); await g.wait_for_timeout(1200); await ev("window.__game.endMission('quit')"); await snap(n+'_quit'); await tap('[data-act=visitor]')
        print('errors',g.errs[:4],await ev("JSON.stringify([window.__game.S.held,window.__game.S.leader,window.__game.S.pilots.length])")); await b.close()
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate
        await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:true,1:true,2:true};S.stage=3;S.held={0:1,1:1};S.cleared={0:true,1:true,2:true,3:true,4:true,5:true};S.stage=6;G.openMap()})()"); await snap('map',1800)
        await ev("window.__game.turn(0)"); await snap('wall',1300)
        async def at(x,y): r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        await at(248,195); await snap('rack',1500); print('errors',g.errs[:4]); await b.close()
asyncio.run(main())
