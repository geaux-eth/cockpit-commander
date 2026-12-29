# photographs and checks points, supplies, bounties, loading up and Wardens (Dec 29). points.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate; n=[0]
        async def snap(k,w=700): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LAYOUT',k,q) for q in await ev(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        async def at(x,y):
            r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        J=lambda js:ev("(()=>{const G=window.__game,S=G.S;"+js+"})()"); P=lambda:J("return Math.round(S.points)")
        await J("S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));S.points=0;G.hangar()")
        async def fly(si,how,sc): await J(f"G.hangar();G.launch({si});const F=G.F;F.score={sc};F.spawned=80;F.downed=70;F.crew.forEach((c,i)=>c.kills=[40,18,12][i]||0);G.endMission('{how}')")
        await fly(0,'fail',31000); await snap('lost'); print('lost pays',await P(),'(0)')
        await fly(0,'clear',52300); await snap('won'); print('first win',await P(),'(52300)')
        await fly(0,'fail',60000); print('better score, lost',await P(),'(52300)')
        await fly(0,'clear',48000); await snap('again_lower'); print('again lower',await P(),'(52300)')
        await fly(0,'clear',56300); await snap('again_better'); print('again better',await P(),'(56300)')
        await J("G.hangar()"); await snap('hangar',1500); await g.click('[data-act=workshop]',force=True); await snap('upgrades',900); await g.click('[data-act=wsSlot][data-k=guns]',force=True); await snap('guns',1200); await g.click('[data-act=wsTier][data-t="1"]',force=True); await snap('guns_next',500); await g.click('[data-act=wsInstall]',force=True); await snap('guns_in',900); print('after a 30,000 upgrade',await P(),'(26300)')
        await J("S.points=31000;G.hangar()"); await g.wait_for_timeout(900); await g.click('[data-act=fileOpen]',force=True); await snap('file',900); await g.click('[data-act=kit]',force=True); await snap('file_kit1',900); print('after kit',await P(),'(1000)'); await J("S.points=50000"); await g.click('[data-act=fileClose]',force=True); await g.wait_for_timeout(600); await g.click('[data-act=fileOpen]',force=True); await snap('file_kit1_can',800); await g.click('[data-act=kit]',force=True); await snap('file_kit2',800); print('after 2nd kit',await P(),'(5000)', await J("return S.pilots.map(p=>[p.id,p.kit])"))
        # the board
        await J("G.openMap()"); await g.wait_for_timeout(800); await J("G.turn(0)"); await g.wait_for_timeout(900); await snap('ops'); await at(130,200); await snap('board',1400); await at(105,312); await snap('board_dogfight')
        for k,a in (('duel',0),('raid',0),('theft',0),('convoy','undefined')):
            q=await P(); await J(f"G.hangar();G.job('{k}',{a});G.F.score=900;G.endMission('fail')"); await snap(k+'_lost'); await J(f"G.hangar();G.job('{k}',{a});G.F.score=900;G.endMission('clear')"); await snap(k+'_won',1500); r=await P(); await J(f"G.hangar();G.job('{k}',{a});G.F.score=900;G.endMission('clear')"); await snap(k+'_again'); print(k,'pays',r-q,'then',await P()-r)
        # wardens
        await J("G.openMap();G.pickPlace(0)"); await snap('map_no_warden',1400)
        async def pat(sc): await J(f"G.hangar();G.launch(0,false,true);const F=G.F;F.score={sc};F.downed=61;F.t=247;G.endMission('quit')")
        q=await P(); await pat(21400); await snap('new_warden',900); await pat(9000); await snap('patrol_lower'); await J("S.patT[0]=Date.now()-3.2*864e5"); await pat(26750); await snap('patrol_best'); print('patrol pays',await P()-q,'(0)',await J("return [S.pat,S.best]"))
        await J("G.openMap();G.pickPlace(0)"); await snap('map_warden',1400); await g.click('[data-act=wardens]',force=True); await snap('wardens')
        # loading up
        await J("S.sup=130;G.openMap();G.pickPlace(1)"); await snap('map_next',1400); await g.click('[data-act=takeoff]',force=True); await snap('load'); await g.click('[data-act=loadPick][data-k=H]',force=True); await g.wait_for_timeout(200); await g.click('[data-act=loadPick][data-k=F]',force=True); await snap('load_two'); await g.click('[data-act=loadGo]',force=True); await g.wait_for_function("window.__game.state==='play'",timeout=30000); await snap('loaded_flight',1500)
        print('loaded',await J("return [S.sup,G.F.kitR,G.F.call,G.F.bombs]"),'(30,1,1,3)'); await at(27,122); await g.wait_for_timeout(300); print('called',await J("return [G.F.call,+G.F.form.toFixed(1)]")); await snap('called',500)
        print('repair',await J("const F=G.F,c=F.crew[F.cur];F.inv=0;F.fade=0;F.shield=0;c.hp=4;G.hitMe();return [c.hp,F.kitR]")); await snap('repaired',250)
        await g.keyboard.press('p'); await snap('pause'); print('errors',g.errs[:5]); await b.close()
asyncio.run(main())
