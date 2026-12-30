# photographs each big power-up in a real patrol: power_look.py <build> <out> [w h]
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); import os; from play_lib import *
O=sys.argv[2]; os.makedirs(O,exist_ok=True); W,H=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (390,693)
RUN="""([k,ty,secs])=>{const G=window.__game,S=G.S;S.stage=2;S.cleared={0:true,1:true};S.lead={cock:'n1358',bear:'n1189',rac:'n1654'}[ty];S.leader=S.lead;S.deployed=['n1358','n1189','n1654'];if(!window.__on){G.hangar();G.launch(1,false,true);window.__on=1;for(let i=0;i<60*17;i++){G.F.crew.forEach(c=>c.hp=c.max);G.step(1/60)}}const F=G.F;F.crew.forEach(c=>c.hp=c.max);if(k)G.wp(k);for(let i=0;i<60*secs;i++){const L=window.__empty?[]:G.en.filter(e=>!e.dead&&!e.hid&&e.y>0&&e.y<F.y-60),t=L.sort((a,b)=>b.y-a.y)[0];if(t)F.x+=Math.max(-4,Math.min(4,t.x-F.x));F.crew.forEach(c=>c.hp=c.max);G.step(1/60)}G.draw();return [k,F.wp&&F.wp.k,G.en.length]}"""
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=W,h=H,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300])); await g.evaluate("window.requestAnimationFrame=()=>0")
        for i,(k,ty) in enumerate([('ray','cock'),('zap','cock'),('ball','bear'),('spin','cock'),('horn','rac'),('fire','cock')]):
            for j,s in enumerate((1.3,1.1)):
                print(await g.evaluate(RUN,['' if j else k,ty,s])); await g.screenshot(path=f'{O}/{i}{j}_{k}.png')
        print('errors',er[:5]); await b.close()
asyncio.run(main())
