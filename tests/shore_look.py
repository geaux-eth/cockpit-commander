# Mission 1's ground, sea to mushroom land: jumps along the mission and photographs it. shore_look.py <build> <out.png>
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import base64,io; from PIL import Image
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=360,h=640,dpr=2); ev=g.evaluate
        await ev("(()=>{const G=window.__game;window.requestAnimationFrame=()=>0;G.S.basics=true;G.launch(0);G.F.fog=0;G.clearRadio()})()"); out=[]
        for t in (70,79.5,83.5,95,130,164): 
            out.append(await ev("(t=>{const G=window.__game,F=G.F;while(F.t<t){F.crew.forEach(c=>c.hp=c.max);F.inv=1;G.step(1/60)}G.draw();return document.querySelector('canvas').toDataURL('image/jpeg',.9)})(%s)"%t))
        I=[Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))) for d in out]; w,h=I[0].size; s=Image.new('RGB',(w*len(I)//2,h//2)); [s.paste(i.resize((w//2,h//2)),(k*w//2,0)) for k,i in enumerate(I)]; s.save(sys.argv[2]); print(await ev("window.__game.F.shore"),g.errs[:3]); await b.close()
asyncio.run(main())
