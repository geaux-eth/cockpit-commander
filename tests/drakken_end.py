# photographs DRAKKEN losing everything and going down: drakken_end.py -> /tmp/dgx/e*.png
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
src=open('/home/claude/cockpit-commander/tests/play.py').read(); JS=src.split("JS='''")[1].split("'''")[0].replace('@SI@','2')
JS2=JS.replace("if(F.ended||g.state!=='play')break }","for(const c of F.crew)c.hp=Math.max(c.hp,6); if(F.t>=maxT||(window.__until&&window.__until()))break; if(F.ended||g.state!=='play')break }").replace("g.launch(SI);","if(!window.__on){g.launch(SI);window.__on=1;const Q=g.__sq&&0}")
async def main():
    os.makedirs('/tmp/dgx',exist_ok=True)
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        run=lambda t,u='null':g.evaluate("window.__until=%s"%u) 
        async def go(u,mx=400): await g.evaluate("()=>{window.__until=%s}"%u); return await g.evaluate(JS2,['rac',77,2,mx])
        n=0
        async def snap():
            nonlocal n; await g.evaluate("window.__game.draw()"); await g.screenshot(path=f'/tmp/dgx/e{n:02d}.png'); n+=1
        await go("()=>{const e=__game.boss;return e&&e.q&&e.q.set&&!__game.F.air}"); await g.evaluate("()=>{for(const o of __game.boss.q.p)o.hp=Math.min(o.hp,14)}")
        await go("()=>__game.boss.q.st===1"); await go("()=>(window.__k=(window.__k||0)+1)>50"); await snap()
        await go("()=>__game.boss.q.mast>.55"); await snap(); await go("()=>(window.__k2=(window.__k2||0)+1)>230"); await snap()
        await g.evaluate("()=>{__game.boss.q.hp=5}"); await go("()=>__game.boss.sink>.8"); await snap()
        for u in (1.6,2.1,2.7,3.2): await go("()=>__game.boss.sink>%s"%u); await snap()
        await go("()=>(window.__k3=(window.__k3||0)+1)>60"); await snap()
        print(er[:4]); await b.close()
asyncio.run(main())
