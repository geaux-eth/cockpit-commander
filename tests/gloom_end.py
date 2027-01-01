# photographs a few seconds of the DOOMTOOTH fight close together: gloom_end.py <who> <boss, up, sink, pass, lamp, slip> <shots> <step>  -> /tmp/glx, and says how it stands
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); import os; from play_lib import *
src=open('/home/claude/cockpit-commander/tests/play.py').read(); JS=src.split("JS='''")[1].split("'''")[0].replace('@SI@','5')
JS2=JS.replace("if(F.ended||g.state!=='play')break }","for(const c of F.crew)c.hp=Math.max(c.hp,6); if(F.t>=maxT)break; if(window.__c0&&window.__c0(g,F))break; if(F.ended||g.state!=='play')break }").replace("g.launch(SI);","if(!window.__on){g.launch(SI);window.__on=1}")
WHO=sys.argv[1]; M=sys.argv[2]; N=int(sys.argv[3]); ST=float(sys.argv[4]); os.makedirs('/tmp/glx',exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        await g.evaluate("window.__c0="+{"air":"(g,F)=>F.air","rise":"(g,F)=>g.boss&&g.boss.q","up":"(g,F)=>g.boss&&g.boss.q.st==='up'&&g.boss.q.au>.4","under":"(g,F)=>g.boss&&g.boss.q.st==='dive'","sink":"(g,F)=>g.boss&&g.boss.sink>.2","pass":"(g,F)=>F.gl.pass&&F.gl.pass.k===2","one":"(g,F)=>F.gl.pass","lamp":"(g,F)=>g.en.some(e=>e.type==='whouse'&&e.lk>0)","caul":"(g,F)=>g.en.some(e=>e.type==='caul'&&e.fire<.3&&e.y>60)","slip":"(g,F)=>g.en.some(e=>e.sl>0)"}[M]+";0"); o=await g.evaluate(JS2,[WHO,777,2,400]); await g.evaluate("window.__c0=undefined"); t=await g.evaluate("window.__game.F.t")
        for i in range(N):
            await g.evaluate(JS2,[WHO,1000+i,2,t+ST*(i+1)]); await g.evaluate("window.__game.draw()"); await g.screenshot(path=f'/tmp/glx/{i:03d}.png')
            print(round(t+ST*(i+1),1),await g.evaluate("(()=>{const e=__game.boss;return e?[e.q.st,+(e.hp/e.maxhp).toFixed(2),e.q.sq&&e.q.sq[e.q.ai],+(e.q.au||0).toFixed(1),+(e.sink||0).toFixed(1)]:[__game.state]})()"))
        print(er[:4]); await b.close()
asyncio.run(main())
