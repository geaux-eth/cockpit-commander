# flies a patrol over Gloomwater for two minutes with a bot and photographs it: gloom_patrol.py <build>  -> /tmp/glp/*.png, and prints any error
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
os.makedirs('/tmp/glp',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        await g.evaluate("(()=>{const G=window.__game;G.S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};G.patrol(5)})()")
        print(await g.evaluate("[!!window.__game.F.patrol,!!window.__game.F.gl]"))
        for n in range(6):
            q=await g.evaluate("(()=>{const G=window.__game,F=G.F,seen={};for(let i=0;i<60*20&&G.F;i++){F.inv=1;F.x=180+130*Math.sin(F.t*1.1);F.y=540;G.step(1/60);for(const e of G.en)seen[e.type]=1}G.draw();return [F.t.toFixed(0),Object.keys(seen)]})()"); print(q); await g.screenshot(path=f'/tmp/glp/{n}.png')
        print('errors',er[:4]); await b.close()
asyncio.run(main())
