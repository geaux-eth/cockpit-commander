# the way round the jobs: someone goes down in a mission you win, his bay is empty, his rescue is on the board, you fly it, he's back. jobs_flow.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=760,dpr=2); n=[0]
        async def snap(k,w=700): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LINES',k,q) for q in await g.evaluate(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        async def tap(s,w=300):
            try: await g.click(s,timeout=4000,force=True); await g.wait_for_timeout(w)
            except Exception as e: print('MISSING',s,str(e)[:90])
        async def at(x,y):
            r=await g.evaluate("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2]); await g.wait_for_timeout(300)
        ev=g.evaluate; await ev("(()=>{const G=window.__game;G.S.pilots=G.S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));G.hangar()})()")
        await ev("(()=>{const G=window.__game;G.launch(0);const F=G.F;F.score=29250;F.spawned=160;F.downed=145;for(const c of F.crew){c.xp=600;c.p.xp+=600;if(c.p.type==='bear')c.down=true}G.endMission('clear')})()"); await snap('mission_clear',1400); print(await ev("JSON.stringify(window.__game.S.pilots.map(p=>[p.id,p.mia]))"))
        await tap('[data-act=hangar]',1200); await tap('[data-act=nextp]',1500); await snap('bay_missing'); await tap('.hc.a',3400); await snap('board_rescue',1800)
        await tap('[data-act=bountyGo]',1200); await snap('depart',200); await g.wait_for_function('window.__game.F&&window.__game.F.job',timeout=30000); await snap('rescue_start',900); print('job',await ev("window.__game.F.job.k+' '+window.__game.F.crew.length+' '+window.__game.F.job.men.map(m=>m.token)"))
        await g.keyboard.press('Escape'); await snap('paused'); await tap('[data-act=quit]',1200); print('after leaving',await ev("JSON.stringify(window.__game.S.pilots.filter(p=>p.mia).map(p=>[p.id,p.mia]))"))
        # fly it for real: put the helicopter over him and tap
        await ev("window.__game.goJob('rescue')"); await g.wait_for_function('window.__game.F&&window.__game.F.job',timeout=30000); await g.wait_for_timeout(300)
        for _ in range(220):
            s=await ev("(()=>{const G=window.__game,F=G.F;if(!F||!F.job)return 'over';const J=F.job,m=J.men[J.i];F.crew[0].hp=13;G.en.forEach(e=>{if(e.type==='fighter')e.dead=true});if(m&&m.st==='sea'&&!J.rope){F.to=null;F.x=m.x-5;F.y=m.y-70;if(J.v<4)return 'tap'}return J.rope?J.rope.st:'-'})()")
            if s=='over': break
            if s=='tap': await at(200,560)
            await g.wait_for_timeout(120)
        await snap('home',1200); print('after rescue',await ev("JSON.stringify(window.__game.S.pilots.filter(p=>p.mia))"))
        await tap('[data-act=hangar]',1200); await tap('[data-act=nextp]',1500); await snap('bay_back'); await tap('[data-act=toJob]',2800); await snap('board_convoy',1300); await ev("window.__game.goJob('convoy')"); await g.wait_for_function('window.__game.F&&window.__game.F.job',timeout=30000); await snap('convoy_start',900); await g.mouse.click(300,600); await snap('convoy_bomb',250); print('bombs falling after one tap'); await g.keyboard.press('Escape'); await tap('[data-act=quit]',1000)
        # the Raccoon himself goes down: he misses one mission
        await ev("(()=>{const G=window.__game;G.launch(0);for(const c of G.F.crew)if(c.p.type==='rac')c.down=true;G.endMission('clear')})()"); await snap('raccoon_down',1300); await tap('[data-act=hangar]',1200); await tap('[data-act=nextp]',900); await tap('[data-act=nextp]',1500); await snap('bay_walk'); print(await ev("JSON.stringify(window.__game.S.pilots.filter(p=>p.mia).map(p=>[p.id,p.mia]))"))
        await ev("(()=>{const G=window.__game;G.launch(0);window.__n=G.F.crew.length;G.endMission('fail')})()"); print('crew without him',await ev("window.__n"),'missing after one more mission',await ev("window.__game.S.pilots.filter(p=>p.mia).length"))
        # the leader always gets home
        await ev("(()=>{const G=window.__game;G.hangar();G.launch(0);for(const c of G.F.crew)if(c.p.id==='n1358')c.down=true;G.endMission('clear')})()"); print('leader missing?',await ev("!!window.__game.pilot('n1358').mia")); print('errors',g.errs); await b.close()
asyncio.run(main())
