# the practice flight's strike and what Orpington says after it, for each kind of Squad Leader. practice_strike.py <build> <out>
import sys,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for k in ('n1358','n1189','n1654'):
            b,g=await opened(p,D,lead=k,w=390,h=693,dpr=2); ev=g.evaluate
            print(k,await ev("""k=>{const G=window.__game,S=G.S;S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));S.leader=k;S.basics=0;S.stage=0;S.cleared={};window.requestAnimationFrame=()=>0;G.hangar();G.launch(0);const F=G.F;window.__st=(want,max,act)=>{let n=0;const dx=[3];while(n<60*max){const w=F.warm;if(!w)return 'ended';if(w.steps[w.i]===want&&(!act||act(w)))return want+' '+w.t.toFixed(1);F.x+=dx[0];if(F.x>300||F.x<60)dx[0]=-dx[0];G.step(1/60);n++}return 'timeout '+F.warm.steps[F.warm.i]};return F.warm.steps.join(' ')}""",k))
            print(await ev("window.__st('bomb',60,w=>w.t>.8)")); hp0=await ev("(()=>{const F=window.__game.F,c=F.crew[F.cur];window.__game.draw();return c.hp+'/'+c.max})()"); await g.wait_for_timeout(150); await g.screenshot(path=f'{O}/{k}_1.png'); await ev("window.__game.bomb()")
            for i,t in enumerate((1.0,2.6,4.4)): print(await ev(f"window.__st('lead',30,w=>w.t>{t})"),await ev("(()=>{const G=window.__game,F=G.F,c=F.crew[F.cur];G.draw();return 'hp '+c.hp+' rush '+(F.rush||0).toFixed(1)+' second '+!!(F.raid&&F.raid.second)})()"),'hp before',hp0); await g.wait_for_timeout(150); await g.screenshot(path=f'{O}/{k}_{i+2}.png')
            print('then',await ev("window.__st('item',20)"),g.errs[:3]); await b.close()
asyncio.run(main())
