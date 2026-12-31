# photographs a few seconds of the WARPATH fight close together: canyon_end.py <who> <from> <to> <step>  -> /tmp/csx, and says what the train is doing
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
src=open('/home/claude/cockpit-commander/tests/play.py').read(); JS=src.split("JS='''")[1].split("'''")[0].replace('@SI@','3')
JS2=JS.replace("if(F.ended||g.state!=='play')break }","for(const c of F.crew)c.hp=Math.max(c.hp,6); if(F.t>=maxT)break; if(g.boss&&g.boss.q.wr&&window.__c0!==undefined&&g.boss.q.c.filter(c=>c.dead).length>window.__c0)break; if(F.ended||g.state!=='play')break }").replace("g.launch(SI);","if(!window.__on){g.launch(SI);window.__on=1}")
WHO=sys.argv[1]; CARS=int(sys.argv[2]); N=int(sys.argv[3]); ST=float(sys.argv[4]); os.makedirs('/tmp/csx',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        await g.evaluate(f"window.__c0={CARS-1}"); o=await g.evaluate(JS2,[WHO,777,2,400]); await g.evaluate("window.__c0=undefined"); t=await g.evaluate("window.__game.F.t")
        for i in range(N):
            await g.evaluate(JS2,[WHO,1000+i,2,t+ST*(i+1)]); await g.evaluate("window.__game.draw()"); await g.screenshot(path=f'/tmp/csx/{i:03d}.png')
            print(round(t+ST*(i+1),1),await g.evaluate("(()=>{const e=__game.boss;return e?[e.q.c.filter(c=>c.dead).length,+(e.hp/e.maxhp).toFixed(2),e.sink||0,+e.q.jt.toFixed(1)]:[__game.state]})()"))
        print(er[:4]); await b.close()
asyncio.run(main())
