# plays the first-flight practice the way a finger would (drag, double-tap, tap the pilot) and checks it ends in a clean Mission 1. warm_check.py <build folder>
import asyncio,threading,functools,http.server,sys
from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=sv.serve_forever,daemon=True).start()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); c=await b.new_context(viewport={'width':360,'height':640},has_touch=True); g=await c.new_page(); er=[]; g.on('pageerror',lambda e:er.append(str(e)))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/index.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=60000); await g.wait_for_timeout(800)
        await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(300); await g.click('[data-act=filmSkip]',force=True); await g.wait_for_timeout(500)
        print(await g.evaluate("""()=>{const G=window.__game,S=G.S;S.squadron='A';S.leader='n1358';S.deployed=['n1358','n1189','n1654'];S.lead='n1358';window.requestAnimationFrame=()=>0;G.launch(0);
          const cv=document.querySelector('canvas'),r=cv.getBoundingClientRect(),ev=(t,x,y)=>{const e=new PointerEvent(t,{clientX:r.left+x/360*r.width,clientY:r.top+y/640*r.height,pointerId:1,bubbles:true});cv.setPointerCapture=()=>{};cv.dispatchEvent(e)};
          const log=[];let prev='',n=0,dx=1,minHp=9;
          while(G.F.warm&&n<60*90){const F=G.F,w=F.warm,k=w.steps[w.i];if(k!==prev){log.push(k+'@'+(n/60).toFixed(1));prev=k}
            if(k==='bomb'&&n%90===0){ev('pointerdown',200,400);ev('pointerup',200,400);ev('pointerdown',200,400);ev('pointerup',200,400)}
            if(k==='swap'&&n%60===0){if(F.tray>.9){const q=F.crew[(F.cur+1)%3].slot;ev('pointerdown',q.x,q.y);ev('pointerup',q.x,q.y)}else if(!F.trayWant){ev('pointerdown',41,599);ev('pointerup',41,599)}}
            if(k==='item'&&w.it){F.to={x:w.it.x,y:w.it.y}} else {F.x+=dx*3;if(F.x>330||F.x<30)dx=-dx}
            minHp=Math.min(minHp,F.crew[F.cur].hp);G.step(1/60);n++;if(n%10===0)G.draw()}
          const F=G.F;return JSON.stringify({log,ended:!F.warm,secs:+(n/60).toFixed(1),minHp,basics:S.basics,hp:F.crew.map(c=>c.hp+'/'+c.max),bombs:F.bombs,score:F.score,hats:F.hats,xp:S.pilots.filter(p=>S.deployed.includes(p.id)).map(p=>p.xp)})}"""))
        print('second time has practice:',await g.evaluate("()=>{const G=window.__game;G.launch(0);return !!G.F.warm}")); print('errors',er); await b.close()
asyncio.run(main())
