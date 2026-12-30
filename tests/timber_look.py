# photographs Timberwatch at the seconds given: timber_look.py x 20 60 170  -> /tmp/tw/*.png (make the folder first)
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
src=open('/home/claude/cockpit-commander/tests/play.py').read(); JS=src.split("JS='''")[1].split("'''")[0].replace('@SI@','1')
T=[float(a) for a in sys.argv[2:]]
JS2=JS.replace("if(F.ended||g.state!=='play')break }","for(const c of F.crew)c.hp=Math.max(c.hp,6); if(F.t>=maxT)break; if(F.ended||g.state!=='play')break }").replace("g.launch(SI);","if(!window.__on){g.launch(SI);window.__on=1}")
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); await g.evaluate("window.requestAnimationFrame=()=>0")
        for t in T:
            o=await g.evaluate(JS2,['cock',int(1000+t),2,t]); await g.evaluate("window.__game.draw()"); await g.screenshot(path=f'/tmp/tw/{int(t*10):04d}.png'); print(t,o['state'],o['downed'],o['spawned'],o['bossHp'])
        print(er[:4]); await b.close()
asyncio.run(main())
