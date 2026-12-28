# photographs a boss's arrival: the hazard tape and what follows. warning_look.py <build> <png> [mission 0-7]
import sys,io,base64; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; from PIL import Image
A=int(sys.argv[3]) if len(sys.argv)>3 else 0
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1358',w=360,h=640,dpr=2); ev=g.evaluate
        r=await ev("""(a=>{const G=window.__game;window.requestAnimationFrame=()=>0;G.S.basics=true;G.S.stage=a;G.launch(a);G.F.fog=0;const F=G.F,out=[];let n=0;const up=()=>a?!!(G.boss):!!F.air;while(!up()&&n++<60*200){F.crew.forEach(c=>c.hp=c.max);F.inv=1;G.step(1/60);G.clearRadio()}let t=0;for(const s of [.25,.8,1.4,3.2,6]){while(t<s){F.inv=1;G.step(1/60);t+=1/60}G.draw();out.push(document.querySelector('canvas').toDataURL('image/jpeg',.9))}return out})(%d)"""%A)
        I=[Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))) for d in r]; w,h=I[0].size; s=Image.new('RGB',(w*len(I)//2,h//2)); [s.paste(i.resize((w//2,h//2)),(k*w//2,0)) for k,i in enumerate(I)]; s.save(sys.argv[2]); print(g.errs[:3]); await b.close()
asyncio.run(main())
