# someone with no pilot: Agarica is free (Dec 29). Walks the free page, a mission, every bounty and a patrol, then gets a first pilot. guest.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead=None,w=390,h=693,dpr=2); ev=g.evaluate; n=[0]
        async def snap(k,w=900): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        J=lambda js:ev("(()=>{const G=window.__game,S=G.S;"+js+"})()")
        async def go(k): await g.click(f'[data-act=guestGo][data-k={k}]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=40000); print(k,'flies',await J("return G.F.crew.map(c=>[c.p.name,c.hp])"))
        sync=lambda L:ev(f"window.dispatchEvent(new MessageEvent('message',{{origin:'https://www.nibblethis.wtf',data:{{type:'nibbles-nibbles',nibbles:{L}}}}}))")
        await sync('[]'); await snap('home',2500); await g.click('[data-act=guest]',force=True); await snap('free'); await go('mission'); await snap('practice',2500); await J("const F=G.F;F.warm=null;F.t=20;F.score=44100;F.spawned=80;F.downed=70;G.endMission('fail')"); await snap('lost')
        await g.click('[data-act=hangar]',force=True); await snap('free2'); print('points',await J("return S.points"),'(0)'); await go('mission'); await J("const F=G.F;F.warm=null;F.score=48200;F.spawned=80;F.downed=70;F.crew[1].down=true;G.endMission('clear')"); await snap('won'); await g.click('[data-act=hangar]',force=True); await snap('free_won')
        for k in ('duel','raid','theft','convoy'):
            await go(k); await snap(k+'_flight',2500); await J("G.F.score=900;G.endMission('clear')"); await snap(k+'_won'); await g.click('[data-act=hangar]',force=True); await g.wait_for_timeout(500)
        await go('patrol'); await J("const F=G.F;F.score=19300;F.downed=52;F.t=200;G.endMission('quit')"); await snap('patrol'); await g.click('[data-act=patrol]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=40000); await J("G.endMission('quit')"); await g.wait_for_timeout(400); await g.click('[data-act=hangar]',force=True); await g.wait_for_timeout(400)
        await g.click('[data-act=guestGo][data-k=crew]',force=True); await snap('crew'); await g.click('[data-act=crewBack]',force=True); await snap('free_done'); print('points',await J("return [S.points,S.stage,S.pat]"),'(108200)')
        await g.click('[data-act=visitor]',force=True); await g.wait_for_timeout(500); await sync("[{id:1189,species:'Bear'}]"); await g.wait_for_timeout(3000); print('first pilot',await J("return [S.pilots.map(p=>p.id),S.points,S.leader]"))
        await J("G.briefSel('n1189')"); await snap('confirm',2500); await g.click('[data-act=pickLeader]',force=True); await g.wait_for_timeout(500); await g.fill('#sqn','Eastway Aces'); await g.click('[data-act=confirmNames]',force=True); await snap('hangar',2500)
        print('now',await J("return [S.pilots.map(p=>[p.id,p.kit]),S.deployed,S.stage,S.points,S.held]")); await J("G.openMap();G.turn(0)"); await g.wait_for_timeout(900); r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+130*r[2],r[1]+200*r[2]); await snap('board',1400)
        await J("G.openMap();G.pickPlace(7)"); await snap('vortex',1400); print('errors',g.errs[:5]); await b.close()
asyncio.run(main())
