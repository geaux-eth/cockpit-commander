# real game screens with the corner left empty, and with each warning drawn by the game's own lettering
from film import *
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=await b.new_page(viewport={'width':360,'height':640},device_scale_factor=3); await g.add_init_script('window.__seed=7'); await g.goto('file:///home/claude/r3/demo.html'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(900); await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(900); await g.evaluate("document.querySelector('[data-act=filmSkip]')?.click()"); await g.wait_for_timeout(1500); await g.evaluate(INIT); await g.evaluate("window.__REC=1")
        save=lambda d,n:open(f'/home/claude/r3/hud/{n}.jpg','wb').write(base64.b64decode(d))
        await g.evaluate("window.__NOCOIN=1;for(let i=0;i<60*43.4;i++)__one();window.__game.clearRadio();for(let i=0;i<30;i++)__one()"); save(await g.evaluate("__shot()"),'bg')
        await g.evaluate("window.__NOCOIN=0;window.__NOBAN=1;window.__NEWBOSS=0;for(let i=0;i<60*113.6;i++)__one();window.__game.en.length=0"); 
        await g.evaluate("(()=>{for(let i=0;i<60*12;i++){__one();const B=window.__game.en.find(e=>e.type==='boss');if(B&&B.t>1.9)break}window.__game.clearRadio();for(let i=0;i<24;i++){__one()}})()"); save(await g.evaluate("__shot()"),'boss')
        r=await g.evaluate("""()=>{const G=window.__game,cv=document.querySelector('canvas'),base=document.createElement('canvas');base.width=cv.width;base.height=cv.height;G.draw();base.getContext('2d').drawImage(cv,0,0);const cx=document.createElement('canvas').getContext('2d'),c=cx.canvas;c.width=1080;c.height=1920;const out=[];const start=()=>{cx.setTransform(1,0,0,1,0,0);cx.drawImage(base,0,0,1080,1920);cx.setTransform(3,0,0,3,0,0);cx.textAlign='center';cx.textBaseline='middle';cx.lineJoin='round'};
          const st=(t,y,z,f)=>{cx.font=z+'px Panel,sans-serif';cx.letterSpacing='1.5px';cx.strokeStyle='rgba(34,13,1,.92)';cx.lineWidth=z*.24;cx.strokeText(t,180,y);cx.fillStyle=f;cx.fillText(t,180,y);cx.letterSpacing='0px'};
          const Y=405;
          start();st('DREADNOUGHT',Y,37,'#fff3d6');out.push(c.toDataURL('image/jpeg',.93).slice(23));
          start();st('ENEMY FLAGSHIP',Y,30,'#fff3d6');st('DEAD AHEAD',Y+27,19,'#f0b42a');out.push(c.toDataURL('image/jpeg',.93).slice(23));
          start();cx.save();cx.translate(180,Y+4);cx.rotate(-.025);cx.fillStyle='rgba(34,13,1,.9)';cx.fillRect(-141,-31,282,62);cx.fillStyle='#ecdcb4';cx.fillRect(-138,-28,276,56);cx.fillStyle='#b5332a';cx.fillRect(-138,-28,276,15);cx.fillStyle='#fbeecb';cx.font='10px Panel,sans-serif';cx.letterSpacing='3px';cx.fillText('URGENT',0,-20);cx.letterSpacing='0px';cx.fillStyle='#2b1a10';cx.font='19px Typed,monospace';cx.fillText('Dreadnought sighted.',0,8);cx.restore();out.push(c.toDataURL('image/jpeg',.93).slice(23));
          start();st('BATTLE STATIONS',Y,29,'#fff3d6');out.push(c.toDataURL('image/jpeg',.93).slice(23));return out}""")
        for i,d in enumerate(r): save(d,f'warn{i+1}')
        print(g.errs if hasattr(g,'errs') else ''); await b.close()
asyncio.run(main())
