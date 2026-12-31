import sys,os; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
N=sys.argv[1]; OUT=f'/tmp/S{N}'; os.makedirs(OUT,exist_ok=True)
GO="""(l=>{window.requestAnimationFrame=()=>0;let s=77;Math.random=()=>(s=(s*16807)%2147483647)/2147483647;const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1};S.stage=3;S.lead=l;S.leader=l;S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});G.launch(3)})('%s')"""
A="""(()=>{spawnQ=[];radio=[];const q=F.cs;q.D=%s;F.x=222;F.y=505;const st=n=>{for(let i=0;i<n;i++){spawnQ=[];radio=[];for(const c of F.crew)c.hp=c.max;F.inv=9;__game.step(1/60)}};
 st(2);addTrain(-30);const tr=F.cs.R[0];tr.d=1;tr.x=-60;tr.bit.forEach(e=>e.x=-60);st(1);
 // everything put where it should be at the moment of the picture, 2 seconds from now
 st(150);const r=[[290,232],[318,358]];r.forEach(([x,y],i)=>{const e=addRoll(x,y,{});e.x=x;e.y=y;e.fire=9;e.ai=[23,22,21][i]});
 tr.y=128;tr.x=205;tr.bit.forEach(e=>{e.x=tr.x-tr.d*e.off;e.y=tr.y-9;e.hp=e.maxhp=999;e.fire=9});
 const b=addBoil(-1,330);b.y=330;b.nd=1;b.jt=.7;b.hp=999;const b2=addBoil(1,470);b2.y=574;b2.nd=.6;b2.hp=999;
 ebullets=[];enemies.filter(e=>!e.cs).forEach(e=>e.dead=true);for(const [x,y] of [[70,215],[110,190],[150,215]]){const e=addE('fly',x,y,{vy:0});e.fire=9}
 const f=addE('fighter',215,235,{});f.fire=9;f.t=2;f.hy=235;
 for(const [x,y,t] of [[120,430,.35],[86,470,1.5],[266,374,3.0]]){parts.push({x,y,vx:0,vy:0,life:3.2,t,r:0,c:'chute',col:F.st.c[0],bald:false,ph:.3})}
 F.cs.L.push({k:'roller',x:316,y:470,t:1});for(let i=0;i<4;i++)F.cs.L[0]&&0;
 F.F=1;__game.step(1/60);__game.step(1/60);F.inv=0;bullets=[];banner=null;texts=[];enemies.forEach(e=>e.hitT=0);fx=fx.filter(q=>q.k==='smokeL'||q.k==='smokeD');__game.draw()})()"""
B="""(()=>{let i=0;while(i++<60*200&&!(boss&&boss.q&&boss.q.set&&boss.t>7&&!cardUp()&&F.cs.how>0&&F.cs.how<.1)){for(const c of F.crew)c.hp=c.max;F.inv=9;if(!boss)enemies.forEach(e=>{if(!e.dead&&e.y>10){e.dead=true;F.downed++}});if(spawnQ.length&&spawnQ[0].k!=='boss')spawnQ.shift();F.x=180;F.y=470;__game.step(1/60)}
 F.x=186;F.y=488;for(let k=0;k<100;k++){for(const c of F.crew)c.hp=c.max;F.inv=9;F.x=186+10*Math.sin(k/20);if(k===66)cnTap();__game.step(1/60)}F.inv=0;for(const [x,y,t] of [[74,420,.4],[292,300,3.0]]){parts.push({x,y,vx:0,vy:0,life:3.2,t,r:0,c:'chute',col:F.st.c[0],bald:false,ph:.3})}__game.draw();return [boss&&boss.q.y,F.t]})()"""
async def main():
    async with async_playwright() as p:
        for k,lead,js in (('a','n1358',A.replace('%s','2950')),('b','n1189',B)):
            b,g=await opened(p,f'/home/claude/scl/{N}',lead=lead,w=390,h=693,dpr=3); er=[]; g.on('pageerror',lambda e:er.append(str(e)[:300]))
            await g.evaluate(GO.replace('%s',lead)); 
            for _ in range(3): await g.wait_for_timeout(300)
            print(N,k,await g.evaluate(f"__ev({js!r})"),er[:2]); await g.wait_for_timeout(500); await g.evaluate("__game.draw()"); await g.screenshot(path=f'{OUT}/{k}.png'); await b.close()
asyncio.run(main())
