# walks the whole game the way a player does, by real taps, and photographs each stop. tour.py <build> <out> [w h dpr]
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; W,H,DP=(int(x) for x in (sys.argv[3:6] or (390,700,2))); os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        port=serve(D); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':W,'height':H},device_scale_factor=DP,has_touch=True); g=await c.new_page(); errs=[]; g.on('pageerror',lambda e:errs.append(str(e)[:300]))
        n=[0]
        async def snap(k,w=700): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LINES',k,q) for q in await g.evaluate(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        async def tap(s,w=300):
            try: await g.click(s,timeout=4000,force=True); await g.wait_for_timeout(w)
            except Exception as e: print('MISSING',s,str(e)[:90])
        async def at(x,y):   # game units
            r=await g.evaluate("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2]); await g.wait_for_timeout(300)
        async def talk():
            for _ in range(40):
                if await g.evaluate("(()=>{const m=document.getElementById('dmenu');return m&&m.classList.contains('on')})()"): return
                if await g.evaluate("window.__game.brief&&window.__game.brief.step")!=st0[0]: return
                await g.evaluate("document.getElementById('dlg').click()"); await g.wait_for_timeout(120)
        st0=['']
        await g.goto(f'http://127.0.0.1:{port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(900); await tap('[data-act=titleGo]',900); await tap('[data-act=filmSkip]',1500)
        for k in ('intro','type','type','type'):
            st0[0]=k; ti=await g.evaluate("window.__game.brief.ti")
            if k=='type': await snap('type'+str(ti),2300)
            for _ in range(40):
                q=await g.evaluate("[window.__game.brief.step,window.__game.brief.ti]")
                if q!=[k,ti]: break
                await g.evaluate("document.getElementById('dlg').click()"); await g.wait_for_timeout(110)
        await snap('fall',750); await snap('kind_seated',1500); st0[0]='kind'; await talk(); await snap('kind_choose')
        await tap('[data-act=bKind][data-t=bear]',900); await snap('who_bear'); await tap('[data-act=bNxt]'); await snap('who_bear2'); await tap('[data-act=bPrev]'); await tap('[data-act=bPick]'); st0[0]='confirm'; await talk(); await snap('confirm',1700)
        await tap('[data-act=pickLeader]'); await snap('names'); await g.fill('#sqn','Eastway Aces'); await tap('[data-act=confirmNames]',1300); await snap('hangar_bear')
        await tap('[data-act=prev]',1300); await snap('hangar_cock'); await at(50,470); await snap('file_cock'); await tap('[data-act=fileClose]'); await tap('[data-act=nextp]'); await tap('[data-act=nextp]',1500); await snap('hangar_rac')
        await at(230,400); await snap('upgrade_rac'); await tap('[data-act=wsSlot][data-k=engine]',1300); await snap('upgrade_part'); await tap('[data-act=wsTier][data-t="1"]'); await snap('upgrade_part2'); await tap('[data-act=wsSlot]'); await tap('[data-act=fileClose]',800)
        await tap('[data-act=ops]',250); await snap('walk',200); await snap('map',2300); await at(130,250); await snap('map_locked'); await at(188,232); 
        await tap('[data-act=takeoff]',500); await snap('depart1',300); await snap('depart2',900); await snap('depart3',500); await g.wait_for_function('!window.__game.DEP',timeout=120000); await snap('flight0',900)
        await g.evaluate("(()=>{const G=window.__game;G.S.basics=true;})()"); await tap('body',0); 
        await g.keyboard.press('Escape'); await snap('pause'); await tap('[data-act=quit]',900); await snap('after_quit')
        await tap('[data-act=ops]',2600); await tap('[data-act=leaveOffice]',1800); await snap('back_in_hangar')
        await g.evaluate("(()=>{const G=window.__game;G.S.deployed=['n1358','n1189','n1654'];G.launch(0);G.F.score=29250;G.F.spawned=160;G.F.downed=145;G.F.crew[1].xp=0;let i=0;for(const c of G.F.crew){const x=[380,1240,300][i++];c.p.xp+=x;c.xp=x;if(c.p.xp>850){c.p.xp-=850;c.p.lvl++;c.p.pts++}}G.S.hats[0]=12;G.endMission('clear')})()"); await snap('clear',2200)
        await tap('[data-act=next]',900); await snap('next_map'); await tap('[data-act=leaveOffice]',1800); await snap('hangar_points'); await tap('[data-act=workshop]',500); await snap('upgrade_points'); await tap('[data-act=fileClose]'); await g.evaluate("(()=>{const p=window.__game.S.pilots.find(p=>p.id==='n1189');p.pts=2})()"); await tap('[data-act=fileOpen]'); await snap('file_points'); await tap('[data-act=kit]'); await snap('file_kit'); await tap('[data-act=fileClose]'); await snap('hangar_kit')
        await tap('[data-act=ops]',2600); await at(20,20)
        await g.evaluate("0"); await tap('[data-act=leaveOffice]',1500); await b.close(); print('errors',errs[:5])
asyncio.run(main())
