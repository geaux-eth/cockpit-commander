import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=1920,h=1000,dpr=1)
        r=await g.evaluate("""()=>new Promise(done=>{const G=window.__game;G.launch(0);G.F.warm=null;const c0=document.querySelector('canvas');let n=0,t=performance.now(),gaps=[],big=[];
          const step=()=>{const q=performance.now();if(q-t>80&&n>20)big.push([n,Math.round(q-t)]);gaps.push(q-t);t=q;const F=G.F;if(F){F.crew.forEach(c=>c.hp=c.max);F.to={x:180+120*Math.sin(n/50),y:430}}if(n===200&&F)G.bomb();if(++n<900)requestAnimationFrame(step);else{gaps=gaps.slice(20).sort((a,b)=>a-b);const at=k=>+gaps[Math.floor(gaps.length*k)].toFixed(1);done({canvas:[c0.width,c0.height],median:at(.5),p95:at(.95),p99:at(.99),worst:at(.9999),big:big.slice(0,12)})}};requestAnimationFrame(step)})""")
        print(sys.argv[2],r,g.errs[:2]); await b.close()
asyncio.run(main())
