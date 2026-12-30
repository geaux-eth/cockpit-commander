# the land of every level, seen from the plane in the real game. lands.py -> /home/claude/r8/lands/<k>.jpg
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from cam import *; import base64
O='/home/claude/r8/lands/'; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        async with Cam(p,three=True,secs=5,dpr=3) as c:
            g=c.g; ev=g.evaluate; await ev("(()=>{const G=window.__game,S=G.S;S.stage=6;S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};window.requestAnimationFrame=()=>0})()")
            for k in range(6):
                for n,s in enumerate((5,15)):
                    await ev(f"(()=>{{const G=window.__game;G.job('duel',{k});G.F.job.how=0}})()"); await g.wait_for_timeout(1500)
                    u=await ev(f"(()=>{{const G=window.__game,F=G.F;for(let i=0;i<{s*60};i++){{F.crew.forEach(c=>c.hp=c.max);F.x=180+60*Math.sin(F.t);F.y=470;F.inv=0;F.job.A.hp=F.job.A.max||F.job.A.hp;G.step(1/60)}}G.draw();return document.querySelector('canvas').toDataURL('image/jpeg',.93).slice(23)}})()"); open(f'{O}{k}_{n}.jpg','wb').write(base64.b64decode(u))
            print(g.errs[:2])
asyncio.run(main())
