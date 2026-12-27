# does the Dreadnought's alarm really play when she arrives? prints the length of each sound started at that moment
import asyncio,sys; from play_lib import *
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1])
        r=await g.evaluate("""async()=>{const G=window.__game,pl=[];const P=AudioBufferSourceNode.prototype,o=P.start;P.start=function(...a){pl.push([this.buffer?+this.buffer.duration.toFixed(2):0,this.context.state]);return o.apply(this,a)};window.requestAnimationFrame=()=>0;G.S.basics=true;G.launch(0);let n=0;for(;n<60*200&&!(G.F&&G.F.air);n++){G.F.inv=1;G.F.x=180+90*Math.sin(G.F.t*.8);G.step(1/60);if(n%600==0)await new Promise(r=>setTimeout(r,30))}return {secs:n/60,arrived:!!G.F.air,alarm:pl.filter(x=>x[0]>7.4&&x[0]<7.8),sounds:pl.length}}""")
        print(r,'errors',g.errs); await b.close()
asyncio.run(main())
