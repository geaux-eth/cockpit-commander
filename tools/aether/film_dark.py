# films the TONITRUS fight in the dark storm (the published test folder), from the name to the sun coming back. film_dark.py <out.mp4> [who]
import os,sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
ST="""const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){const F=G.F,x0=F.x;__one();for(const i of G.items||[])if(i.k[0]==='W'&&!G.boss)i.gone=true;const MR=G.en.find(e=>e.type==='mirr'&&!e.dead);if(MR){if(MR.by&&MR.by.bt>1.4)window.__sawB=1;if(!window.__sawB)F.x=Math.max(30,Math.min(330,x0+Math.max(-3,Math.min(3,(MR.x<180?300:60)-x0))))}const R=[];for(const e of G.en)if(e.type==='ctwr'&&!e.dead&&e.m&&e.bt>.85)R.push(...G.aeP(e));R.push(...G.tnR());const Q=G.boss&&G.boss.q;
 if(R.length){const X=R.map(r=>{const d=r[3]-r[1];if(Math.abs(d)<60)return null;const u=(F.y-r[1])/d;return u<0||u>1?null:r[0]+(r[2]-r[0])*u}).filter(x=>x!==null);let b=F.x,bs=-1e9;for(let x=30;x<=330;x+=6){let s=-Math.abs(x-x0)*.4;for(const q of X)if(Math.abs(q-x)<56)s-=(56-Math.abs(q-x))*9;if(Q&&Q.bm)s-=Q.bm.s?(Q.bm.s[0]>0?x:360-x)*.9:Q.g[0].dead!==Q.g[7].dead?((Q.g[0].dead?x<180:x>180)?160:0):Math.abs(x-180)*1.2;if(s>bs){bs=s;b=x}}F.x=x0+Math.max(-4.4,Math.min(4.4,b-x0))}
 else if(Q&&Q.tn&&Q.set&&!G.boss.sink){const P=G.tnP(),o=P.length&&P.reduce((a,b)=>Math.abs(a.x-F.x)<=Math.abs(b.x-F.x)?a:b);if(o){let gx=o.x+Math.sin(F.t*1.4)*20;const near=G.eb.find(b=>b.y>F.y-110&&b.y<F.y+10&&Math.abs(b.x-F.x)<34);if(near)gx=F.x+(near.x<F.x?70:-70);F.x=Math.max(24,Math.min(336,x0+Math.max(-3.4,Math.min(3.4,gx-x0))))}}}__tick(1/60)}1;1"""
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1,3:1};S.stage=4;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(4)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
WHO=sys.argv[2] if len(sys.argv)>2 else 'n1358'
async def main():
    async with async_playwright() as p:
        async with Cam(p,lead=WHO,secs=90) as c:
            ev=c.g.evaluate; await ev(SET.replace('guns:1','guns:2')%WHO); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*240&&!(G.F.air&&G.F.air.name)){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}const q=G.F.ae;q.storm=1;q.L=[];q.dk=1;q.lt=.5;return i})()"); print('boss at',n/60); await c.roll('/tmp/aeD.mp4'); end=None; cut=0
            while c.n<30*80:
                await c.frames(1,"const G0=window.__game;if(G0.F)for(const c of G0.F.crew)if(c.hp<4)c.hp+=.02;"+ST); q=await ev("(()=>{const G=window.__game,e=G.boss;if(e&&e.q&&e.q.r&&!e.cutd){e.cutd=1;for(const o of e.q.r)o.hp*=.62}return [!!e&&e.dead,G.F&&G.F.ae?+G.F.ae.dk.toFixed(2):0,e?+(e.sink||0).toFixed(1):0,G.state]})()")
                if c.n%150==0: print(c.n/30,q,flush=True)
                if (q[0] or q[1]==0) and end is None: end=c.n
                if end and c.n>end+75: break
            print('end',c.n/30,q); await c.end(sys.argv[1])
asyncio.run(main())
