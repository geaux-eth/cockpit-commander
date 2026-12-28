# the Ops Room walls, the turn between them, the close-ups, a patrol and its page. rooms.py <build> <out> [w h dpr]
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O=sys.argv[1:3]; W,H,DP=(int(x) for x in (sys.argv[3:6] or (390,700,2))); os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,w=W,h=H,dpr=DP); n=[0]
        async def snap(k,w=500): n[0]+=1; await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{n[0]:02d}_{k}.png'); [print('LINES',k,q) for q in await g.evaluate(open('/home/claude/cockpit-commander/tests/strays.js').read().split('\n',1)[1])]
        async def at(x,y):
            r=await g.evaluate("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
        ev=g.evaluate
        await ev("(()=>{const G=window.__game;G.S.hats={0:12};G.S.cleared={0:true};G.S.stage=1;G.S.points=29250;G.S.best=29250;G.S.bests={0:29250};G.openMap()})()"); await snap('map2',900); await at(200,248); await snap('map_patrol',900)
        await ev("window.__game.turn(0)"); await g.wait_for_timeout(1000); await snap('room'); await at(130,200); await snap('board',1100); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(900); await at(245,190); await snap('hats',1100); await g.click('[data-act=zoomOut]',force=True); await g.wait_for_timeout(900)
        await g.click('[data-act=owNext]',force=True)
        for i in range(4): await snap(f'turn{i}',60)
        await g.wait_for_timeout(900); await g.click('[data-act=owNext]',force=True); await snap('fame',1300); await at(130,210); await snap('fame_close',1100)
        for v in (.25,.5,.75): 
            await ev("window.__game.turn(0)"); await ev(f"window.__game.owv={v}"); u=await ev("(()=>{window.__game.draw();return document.querySelector('canvas').toDataURL()})()"); import base64; n[0]+=1; open(f'{O}/{n[0]:02d}_turnat{v}.png','wb').write(base64.b64decode(u.split(',')[1]))
        await ev("window.__game.patrol(0)"); 
        await ev("()=>{const G=window.__game;for(let i=0;i<60*140&&G.state==='play';i++){G.F.crew.forEach(c=>c.hp=c.max);G.step(1/60)}}"); await snap('patrol',300); print(await ev("[window.__game.F.t,window.__game.F.spawned,window.__game.en.length]"))
        await g.keyboard.press('Escape'); await snap('patrol_pause'); await g.click('[data-act=quit]',force=True); await snap('patrol_over',2000)
        print('errors',g.errs[:4]); await b.close()
asyncio.run(main())
