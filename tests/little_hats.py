# photographs the little hats falling and on the counter, one mission per clan: little_hats.py <build> <out folder>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=390,h=693,dpr=3); ev=g.evaluate
        for i in range(6):
            await ev(f"window.__game.launch({i})"); await g.wait_for_timeout(1500)
            await ev("""()=>{const G=window.__game,F=G.F; if(F.warm&&G.warmEnd)G.warmEnd(); F.hats=12; F.inv=99; F.x=180;F.y=430; G.en.length=0; G.eb.length=0; [[70,250],[128,330],[236,262],[292,345],[180,215],[90,420],[270,440]].forEach(([x,y],k)=>G.items.push({k:'hat',x,y,vx:0,vy:0,t:k*.4}))}""")
            await g.wait_for_timeout(60); await g.screenshot(path=f'{sys.argv[2]}/lh{i}.png')
        print('errors',g.errs[:3]); await b.close()
asyncio.run(main())
