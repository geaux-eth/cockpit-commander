# photographs a few seconds of the TONITRUS fight close together: aether_end.py <who> <rotors gone, or mir = a bent beam, or tip = a platform falling> <shots> <step>  -> /tmp/aex, and says how it stands
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
src=open('/home/claude/cockpit-commander/tests/play.py').read(); JS=src.split("JS='''")[1].split("'''")[0].replace('@SI@','4')
JS2=JS.replace("if(F.ended||g.state!=='play')break }","for(const c of F.crew)c.hp=Math.max(c.hp,6); if(F.t>=maxT)break; if(window.__c0&&window.__c0(g,F))break; if(F.ended||g.state!=='play')break }").replace("g.launch(SI);","if(!window.__on){g.launch(SI);window.__on=1}")
WHO=sys.argv[1]; M=sys.argv[2]; N=int(sys.argv[3]); ST=float(sys.argv[4]); os.makedirs('/tmp/aex',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        await g.evaluate("window.__c0="+{"mir":"(g,F)=>g.en.some(e=>e.mir&&e.bt>1.1)","beam":"(g,F)=>g.boss&&g.boss.q&&g.boss.q.bm&&g.boss.q.bm.t>.9","flee":"(g,F)=>g.boss&&g.boss.sink>.3","tip":"(g,F)=>F.ae.F.some(o=>o.k==='plat'&&o.t>.1)"}.get(M,f"(g,F)=>g.boss&&g.boss.q&&g.boss.q.set&&g.boss.q.r.filter(c=>c.dead).length>={M}")+";0"); o=await g.evaluate(JS2,[WHO,777,2,400]); await g.evaluate("window.__c0=undefined;__game.F.ae.storm=1;__game.F.ae.L=[];__game.F.ae.dk=1"); t=await g.evaluate("window.__game.F.t")
        for i in range(N):
            await g.evaluate(JS2,[WHO,1000+i,2,t+ST*(i+1)]); await g.evaluate("window.__game.draw()"); await g.screenshot(path=f'/tmp/aex/{i:03d}.png')
            print(round(t+ST*(i+1),1),await g.evaluate("(()=>{const e=__game.boss;return e?[e.q.r.filter(c=>c.dead).length,+(e.hp/e.maxhp).toFixed(2),+(e.sink||0).toFixed(1),e.q.bm&&+e.q.bm.t.toFixed(1)]:[__game.state]})()"))
        print(er[:4]); await b.close()
asyncio.run(main())
