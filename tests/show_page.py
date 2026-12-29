# walks the show page on a PC and a phone and photographs every stop. show_page.py <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
O=sys.argv[1]; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        port=serve('/home/claude/cockpit-commander'); b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--autoplay-policy=no-user-gesture-required','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for nm,w,h,t in (('pc',1440,810,False),('ph',390,760,True)):
            c=await b.new_context(viewport={'width':w,'height':h},has_touch=t,is_mobile=t); g=await c.new_page(); er=[]; bad=[]; g.on('pageerror',lambda e:er.append(str(e)[:200])); g.on('response',lambda r:bad.append(r.url[-60:]) if r.status>=400 else 0)
            await g.goto(f'http://127.0.0.1:{port}/show/index.html'); await g.wait_for_timeout(1500); await g.screenshot(path=f'{O}/{nm}_00.png'); await g.click('#start'); n=await g.evaluate('L.map(q=>q.I.length)'); k=0
            for i,m in enumerate(n):
                for j in range(m):
                    if not(i==len(n)-1 and j>0): await g.wait_for_timeout(5500 if (await g.evaluate("!!document.querySelector('#stage iframe')")) else 2300); await g.screenshot(path=f'{O}/{nm}_{i+1:02d}_{j+1}.png')
                    q=await g.evaluate("(()=>{const o=[];if(document.documentElement.scrollWidth>innerWidth+1)o.push('page wider than screen');for(const b of document.querySelectorAll('#show button')){if(!b.hidden&&b.offsetParent&&b.scrollWidth>b.clientWidth+2)o.push('cut: '+b.textContent)}const v=document.querySelector('#stage>video');if(v&&(v.error||v.readyState<3))o.push('film not playing');return o})()")
                    if q: print(nm,i+1,j+1,q)
                    await g.click('#next')
            print(nm,'stops',sum(n),'errors',er[:3],'missing',sorted(set(bad))[:5]); 
            await g.evaluate('open_(1,1)'); await g.wait_for_timeout(500); await g.click('text=Fly it yourself'); await g.wait_for_timeout(9000); await g.screenshot(path=f'{O}/{nm}_live.png')
            await g.evaluate('open_(2,0)'); await g.click('#fs'); await g.wait_for_timeout(1800); await g.screenshot(path=f'{O}/{nm}_full.png'); await c.close()
        await b.close()
asyncio.run(main())
