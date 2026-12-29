# the cork board: one thing hung up for each thing you can do, and the page behind each (Dec 29). board.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate; n=[0]
        async def snap(k,w=900): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        J=lambda js:ev("(()=>{const G=window.__game,S=G.S;"+js+"})()")
        async def at(x,y): r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        close=lambda x,y:at(180+(x-600)*.447,459-800*.447+y*.447)   # a spot in the close-up's own pixels
        async def board(): await J("G.hangar()"); await g.wait_for_timeout(700); await J("G.openMap();G.turn(0)"); await g.wait_for_timeout(1300); await at(130,200); await g.wait_for_timeout(1400)
        await J("S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));S.points=52300;G.hangar()"); await board(); await snap('board_new',300)
        await J("S.cleared={0:true};S.stage=1;G.hangar()"); await J("G.openMap();G.turn(0)"); await snap('room',1200); await at(130,200); await snap('board',1500)
        await close(396,390); await snap('bounties'); await g.click('[data-act=craftBack]',force=True); await g.wait_for_timeout(700); await close(702,320); await snap('crew'); await g.click('[data-act=crewBack]',force=True); await snap('back_on_board',1200)
        await close(850,550); await snap('patrol'); await g.click('[data-act=patrolAt][data-i="0"]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=30000); print('patrol flies',await J("return !!G.F.patrol")); await J("G.endMission('quit')"); await g.wait_for_timeout(500)
        await J("G.pilot('n1189').mia={k:'rescue'}"); await board(); await snap('board_rescue',300); await close(634,540); await snap('rescue'); await g.click('[data-act=bountyGo]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=30000); print('rescue flies',await J("return G.F.job.k")); await J("G.endMission('clear')"); await g.wait_for_timeout(600)
        await board(); await g.click('[data-act=toMap]',force=True); await snap('to_the_map',2600); await J("G.hangar()"); await g.wait_for_timeout(1500); await g.click('[data-act=toJob]',force=True); await snap('from_hangar',5200)
        await g.click('[data-act=bountyGo][data-k=duel]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=40000); await J("G.endMission('clear')"); await snap('home_paid'); print('dogfight pays the Cock',await J("return S.points-52300"),'(22500)')
        await J("S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};S.stage=6;S.pat={0:21000,2:18400};S.patT={0:Date.now()-5*864e5,2:Date.now()-2*864e5};G.hangar()"); await board(); await close(850,550); await snap('patrol_all')
        # the strike of each kind of Squad Leader
        for k in ('n1358','n1189','n1654'):
            await J(f"S.leader='{k}';S.stage=0;S.cleared={{}};G.hangar();G.launch(0);const F=G.F;F.warm=null;F.crew[F.cur].hp=6"); await g.wait_for_timeout(5500)
            r=await J("const F=G.F,c=F.crew[F.cur];c.hp=6;F.inv=99;for(const e of G.en)e.dead=true;for(let i=0;i<3;i++)G.addE('bomber',90+i*90,150);G.bomb();let salvos=0,on=false;const o=[];for(let i=0;i<60*5;i++){if(i===150)G.addE('bomber',180,150);G.step(1/60);const f=!!(F.raid&&F.raid.fired);if(f&&!on)salvos++;on=f}return [c.p.type,'salvos',salvos,'hp',c.hp,'rush',+(F.rush||0).toFixed(1)]"); print(r)
        print('errors',g.errs[:5]); await b.close()
asyncio.run(main())
