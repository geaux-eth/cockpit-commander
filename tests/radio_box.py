# Orpington's message in flight: the radio, the health bar and his name strip, up close, each aircraft, over sea and land. radio_box.py <build> <out> [w h dpr]
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
from PIL import Image
D,O=sys.argv[1:3]; W,H,R=(list(map(int,sys.argv[3:6]))+[390,693,3])[:3] if len(sys.argv)>5 else (390,693,3); os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for k in ('n1358','n1189','n1654'):
            b,g=await opened(p,D,lead=k,w=W,h=H,dpr=R); ev=g.evaluate
            await ev("""k=>{const G=window.__game,S=G.S;S.stage=0;S.basics=1;window.requestAnimationFrame=()=>0;G.hangar();G.launch(0);for(let i=0;i<60*14;i++){G.F.crew.forEach(c=>c.hp=c.max*.7);G.step(1/60)}}""",k)
            for i,(t,n) in enumerate((("They're coming in fast. Keep moving and stay off their noses.",12),("Eyes up.",60),("Those big ones soak up a lot of fire. Drop your artillery shells on them. Then clean up whatever is left.",90))):
                await ev("""([t,n])=>{const G=window.__game;G.clearRadio();G.say(t);for(let i=0;i<n;i++){G.F.crew.forEach(c=>c.hp=c.max*.7);G.step(1/60)}G.draw()}""",[t,n]); await g.wait_for_timeout(120); await g.screenshot(path=f'{O}/{k}_{i}.png')
                im=Image.open(f'{O}/{k}_{i}.png'); im.crop((0,int(im.height*.76),im.width,im.height)).save(f'{O}/{k}_{i}c.png')
            print(k,g.errs[:2]); await b.close()
asyncio.run(main())
