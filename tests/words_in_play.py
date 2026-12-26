# flies missions with a bot and writes down every word that shows during play; then photographs the debrief and the Hangar
import asyncio,threading,functools,http.server,re
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/deploytest')); threading.Thread(target=sv.serve_forever,daemon=True).start()
FLY="""(si)=>{const G=window.__game,out=[],P=CanvasRenderingContext2D.prototype,ft=P.fillText,seen=new Set();let t=0;P.fillText=function(x,...a){x=String(x);if(/[A-Za-z]{2}/.test(x)&&!seen.has(x)){seen.add(x);out.push(Math.round(t)+'s '+x)}return ft.call(this,x,...a)};G.launch(si);for(let i=0;i<60*190&&G.F&&!G.F.done;i++){t=i/60;const F=G.F;F.inv=(i%2000>1990)?0:1;F.x=180+130*Math.sin(t*1.3);F.y=470;if(i%900===450)G.drop('PSBHF'[(i/900|0)%5],F.x,F.y-10);if(i===1500)G.swapTo(1);if(i===2600)G.hitMe&&(F.inv=0,G.hitMe());G.step(1/60);if(i%6===0)G.draw()}P.fillText=ft;return out}"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':390,'height':694},device_scale_factor=2,has_touch=True); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=60000); await g.wait_for_timeout(800); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(300); await g.click('[data-act=filmSkip]',force=True); await g.wait_for_timeout(400)
        await g.evaluate("window.__game.briefSel('n1358')"); await g.click('[data-act=pickLeader][data-id=n1358]'); await g.fill('#sqn','Eastway Aces'); await g.click('[data-act=confirmNames]'); await g.wait_for_timeout(1500)
        await g.evaluate("window.__raf=window.requestAnimationFrame;window.requestAnimationFrame=()=>0;0")
        print('FIRST GO AT MISSION 1:',*(await g.evaluate(FLY,0)),sep='\n  ')
        await g.evaluate("window.__game.F&&!window.__game.F.done&&window.__game.endMission('clear')"); await g.wait_for_timeout(300); await g.screenshot(path='/home/claude/shots/deb1.png'); await g.wait_for_timeout(2200); await g.screenshot(path='/home/claude/shots/deb2.png')
        await g.evaluate("window.__game.S.cleared[0]=true"); print('MISSION 1 AGAIN:',*(await g.evaluate(FLY,0)),sep='\n  ')
        await g.evaluate("window.__game.F&&!window.__game.F.done&&window.__game.endMission('clear')"); await g.wait_for_timeout(2500); await g.screenshot(path='/home/claude/shots/deb3.png')
        await g.evaluate("window.requestAnimationFrame=window.__raf.bind(window);0"); await g.click('[data-act=hangar]'); await g.wait_for_timeout(1500); await g.screenshot(path='/home/claude/shots/deb4.png'); print('errors',er[:4]); await b.close()
asyncio.run(main())
from PIL import Image
I=[Image.open(f'/home/claude/shots/deb{k}.png').convert('RGB') for k in(1,2,3,4)]; S=Image.new('RGB',(780*4,I[0].height)); [S.paste(a,(i*780,0)) for i,a in enumerate(I)]; S.save('/home/claude/shots/deb.png')
