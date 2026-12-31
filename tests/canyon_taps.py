# WARPATH with the bomber, by real taps: a tap drops one bomb, two quick taps never call the strike, the shell counter does, and other pilots still double tap. Then a patrol over the canyon
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1],lead='n1189',w=390,h=693,dpr=2); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300]))
        async def boss(lead):
            await g.evaluate("(l=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1};S.stage=3;S.lead=l;S.leader=l;G.launch(3);let i=0;while(i++<60*260&&!(G.boss&&G.boss.q&&G.boss.q.set&&G.boss.t>9)){for(const c of G.F.crew)c.hp=c.max;if(!G.boss){G.en.forEach(e=>{if(!e.dead&&e.y>20)e.dead=true})}G.step(1/60)}})",lead)
        st="(()=>{const F=__game.F;return {bombs:__game.bl?__game.bl.filter(b=>b.bomb).length:null,cd:F.cs.cd,shells:F.bombs,raid:!!F.raid,bombing:__game.cnBombs(),how:F.cs.how}})()"
        async def tap(x,y): await g.mouse.move(x,y); await g.mouse.down(); await g.mouse.up()
        await boss('n1189'); print('start',await g.evaluate(st)); s0=await g.evaluate("__game.F.bombs")
        await tap(200,500); a=await g.evaluate(st); await tap(200,500); await g.wait_for_timeout(100); c=await g.evaluate(st); print('tap',a); print('second quick tap',c,'strike called:',c['shells']<s0)
        await g.screenshot(path='/tmp/taps1.png'); await tap(36,54); d=await g.evaluate(st); print('shell counter: strike called:',d['shells']<s0 or d['raid'])
        await g.keyboard.press('Space'); print('space',await g.evaluate(st))
        await g.evaluate("__game.hangar()"); await boss('n1358'); s0=await g.evaluate("__game.F.bombs"); await tap(200,500); await tap(200,500); d=await g.evaluate(st); print('fighter double tap: strike called:',d['raid'],'bombing:',d['bombing'])
        await g.evaluate("(()=>{const G=window.__game;G.hangar();G.S.cleared={0:1,1:1,2:1,3:1};})()"); print('patrol',await g.evaluate("(()=>{const G=window.__game;try{(G.patrol||(i=>G.launch(i,true)))(3)}catch(e){return String(e)}let k={};for(let i=0;i<60*100;i++){for(const c of G.F.crew)c.hp=c.max;G.F.y=520;G.step(1/60);for(const e of G.en)k[e.type]=1;if(i%600==0)G.draw()}return [!!G.F.patrol,Object.keys(k)]})()")); await g.evaluate("window.__game.draw()"); await g.screenshot(path='/tmp/taps2.png')
        print(er); await b.close()
asyncio.run(main())
