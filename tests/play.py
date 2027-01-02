# the kind given is the Squad Leader, so it flies first. Bots do worse starting in the fighter whoever leads (Dec 29: 5 of 10, against 9 of 10 starting in the bomber)
# plays Mission 1 with a middling player: sees shots late, wobbles, never perfect. prints how long each enemy takes to kill, hits, XP
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
JS='''([type,seed,skill,maxT])=>{const g=window.__game,S=g.S; let s=seed; const R=()=>(s=(s*16807)%2147483647)/2147483647;
 for(const p of S.pilots){p.up={armor:0,engine:0,guns:0}} const SI=@SI@;S.cleared=SI?{0:true}:{};S.stage=SI;S.deployed=['n1358','n1189','n1654'];S.lead={cock:'n1358',bear:'n1189',rac:'n1654'}[type]; if(SI){const L=S.pilots.find(p=>p.id===S.lead);L.up.guns=1;L.kit=1; if(SI>1)L.up.armor=1} S.leader=S.lead; g.launch(SI);const F=g.F; const TG=()=>g.en.filter(e=>!e.hid).flatMap(e=>e.q&&e.q.gt?g.gtP():e.q&&e.q.tn?g.tnP().map(o=>({x:o.x,y:o.y,r:30,type:'rotor'})):e.q&&e.q.wr?g.wrP():e.q&&e.q.dk?(e.q.set?(L=>L.length?L.map(o=>({x:e.q.x+o.x*7.2,y:e.q.y+(o.z+1)*6.58-7,r:30,type:o.k})):[{x:e.q.x+(R()-.5)*30,y:e.q.y+120,r:60,type:'boss'}])(e.q.p.filter(o=>!o.dead)):[]):e.q?(e.q.set?(e.q.tw.some(t=>!t.dead)?e.q.tw.filter(t=>!t.dead).map(t=>({x:e.q.x+t.dx,y:e.q.y+t.dy-18,r:30,type:'twr'})):[{x:e.q.x+(R()-.5)*50,y:e.q.y-30,r:60,type:'boss'}]):[]):[e]);
 const born=new Map(),ttk={},cnt={};let hits=0,lh=null,lc=F.cur,wob=0,tgx=180,think=0,downs=[],boss0=null,maxPow=1,close=0,raids=0,heal=0;
 const near0=()=>{for(const b of g.eb){const dy=F.y-b.y; if(dy>-6&&dy<96&&Math.abs(b.x+b.vx*dy/Math.max(40,b.vy||40)-F.x)<44)return R()>.6} return true};
 const lead0=F.crew[F.cur].p;
 for(let i=0;i<60*maxT;i++){ const c=F.crew[F.cur],HW={cock:30,bear:46,rac:24}[c.p.type];
   think-=1; if(think<=0){ think=skill>1?10:18; let tg=null,bd=1e9;for(const e of TG()){if(e.dead||e.y<0||e.y>F.y-40)continue;const d=Math.abs(e.x-F.x)+(560-e.y)*.25-(e.r>20?110:e.type==='fighter'?40:0);if(d<bd){bd=d;tg=e}}
     tgx=tg?tg.x+(R()-.5)*22:180+(R()-.5)*120; let near=null,nd=1e9; for(const b of g.eb){const dy=F.y-b.y; if(dy<-6||dy>130)continue; const t=dy/Math.max(40,b.vy||40),px=b.x+b.vx*t; if(Math.abs(px-F.x)<HW&&dy<nd){nd=dy;near=px}} {const Q=g.boss&&g.boss.q; if(Q&&Q.dk) for(const m of Q.mb){const l=m.T-m.t; if(l<1.05&&l>0&&Math.abs(m.y-F.y)<52&&Math.abs(m.x-F.x)<HW+30&&R()<(skill>1?.92:.72)){near=m.x;break}}}
     if(near!==null&&R()<(skill>1?.92:.72)) tgx=F.x+(near<F.x?HW+34:-HW-34); for(const it of (g.items||[])) if(it.k!=='hat'&&!it.gone&&it.y>120&&R()<.7) tgx=it.x }
   { const Q=g.boss&&g.boss.q, C=F.cs||F.gl; if(C){ const sharp=R()<(skill>1?.95:.8); let go=null;
       for(const e of g.en) if(e.type==='boil'&&!e.dead&&(e.nd>.7||e.jt>0)&&Math.abs(e.y+70*Math.max(0,(1-e.nd)*2)-F.y)<74) go=e.s>0?344-HW*.5:16+HW*.5;
       if(Q&&Q.wr&&Q.set&&!g.boss.sink){ for(const s of Q.sh) if(Math.abs(s.x+s.vx*(F.y-s.y)/Math.max(60,s.vy)-F.x)<HW+34&&s.y<F.y+10) go=F.x+(s.x<F.x?80:-80); if(Q.c[3].dead&&(Q.jt<.8||Q.J.length)){ const mid=Q.J.length?(Q.jn-1)%2:Q.jn%2; go=mid?(F.x<180?28:332):180 } }
       if(go!==null&&sharp){tgx=go;think=Math.max(think,6)}
       const bm=g.cnBombs&&g.cnBombs()&&Q&&Q.set; let wy=560; if(bm){ const L=Q.gt?(Q.mo?[{x:Q.x,y:Q.y+190}]:[{x:Q.x,y:Q.y+130}]):g.wrP(); if(L.length){ const o=L.reduce((a,b)=>Math.abs(a.x-F.x)<=Math.abs(b.x-F.x)?a:b); wy=Math.min(560,o.y+210+(Q.wv=Q.wv||0)); if(go===null&&near0()) tgx=o.x+Math.sin(i/9)*8; if(Math.abs(F.x-o.x)<50&&Math.abs(F.y-210-o.y)<50&&i%(skill>1?26:34)===0) g.cnTap() } } const vy=(c.p.type==='bear'?215:270)/60; F.y+=Math.max(-vy,Math.min(vy,wy-F.y)); } }
   { const it=(g.items||[]).filter(q=>q.y>150&&q.y<F.y+30).sort((a,b)=>b.y-a.y)[0]; if(it&&Math.abs(it.x-F.x)<230&&g.eb.filter(b=>Math.abs(b.x-F.x)<50&&b.y>F.y-150&&b.y<F.y).length<2) tgx=it.x; const W0=F.wp&&F.wp.k; if(W0&&W0!==F._w)(F.wps=F.wps||[]).push(W0+'@'+F.t.toFixed(0)); F._w=W0 }   // goes for what's on offer when it's safe (Dec 30)
   if(F.ae){ const R0=[]; for(const e of g.en) if(e.type==='ctwr'&&!e.dead&&e.m&&e.bt>.7) R0.push(...g.aeP(e)); R0.push(...g.tnR()); const Q=g.boss&&g.boss.q;
     if(R0.length&&R()<(skill>1?.95:.75)){ const at=(r,y)=>{const dy=r[3]-r[1]; if(Math.abs(dy)<60) return Math.abs(y-r[1])<40?F.x:null; const u=(y-r[1])/dy; return u<0||u>1?null:r[0]+(r[2]-r[0])*u}; const X=R0.map(r=>at(r,F.y)).filter(x=>x!==null), M=HW+16;
       if(X.some(x=>Math.abs(x-F.x)<M+14)||Q&&Q.bm){ let best=F.x,bs=-1e9; for(let x=26;x<=334;x+=11){ let s=-Math.abs(x-F.x)*.35-Math.abs(x-tgx)*.12; for(const q of X) if(Math.abs(q-x)<M) s-=(M-Math.abs(q-x))*9; if(Q&&Q.bm){ const b=Q.bm; s-=b.s?(b.s[0]>0?x:360-x)*.9:Q.g[0].dead!==Q.g[7].dead?((Q.g[0].dead?x<Q.x:x>Q.x)?160:0):Math.abs(x-Q.x)*1.1 } if(s>bs){bs=s;best=x} } tgx=best; think=Math.max(think,4) } } }
   if(g.boss&&g.boss.q&&g.boss.q.tn) F.zz=[g.boss.q.zaps||0,+(F.t-(boss0||F.t)).toFixed(0)];
   const v=(c.p.type==='cock'?320:c.p.type==='bear'?215:270)/60*1.25; F.x=Math.max(16,Math.min(344,F.x+Math.max(-v,Math.min(v,tgx-F.x)))); 
   if(F.bombs>0&&!F.raid&&F.t>8&&i%30===0){ let th=0; for(const b of g.eb) if(b.y>120) th++; const live=g.en.filter(e=>!e.dead&&e.y>0), big=live.some(e=>e.type==='bomber'||e.type==='boss'||e.type==='gun'); if((c.hp<=5&&(th>5||big))||(live.length>8&&th>8)||(big&&F.bombs>3)){ g.bomb&&g.bomb(); raids++ } }
   if(c.hp<=2&&F.crew.some((q,k)=>k!==F.cur&&!q.down&&q.hp>2)&&F.swapT<=0) g.swap&&g.swap();
   for(const e of g.en){ if(e.y>0&&!born.has(e)) born.set(e,{t:F.t,h:0}); const q=born.get(e); if(q&&e.hp<e.maxhp&&!q.h) q.h=F.t }
   const before=new Set(g.en.filter(e=>!e.dead)); 
   if(lc===F.cur&&lh!==null&&c.hp<lh)hits+=lh-c.hp; lc=F.cur; lh=c.hp; g.step(1/60);
   for(const e of before) if(e.dead){const q=born.get(e); if(q&&q.h){(ttk[e.type]=ttk[e.type]||[]).push(F.t-q.h)} }
   maxPow=Math.max(maxPow,F.pow); for(const it of g.items||[]) if(it.k!=='hat'&&!it._n){it._n=1;(F.pu=F.pu||[]).push([it.k,+F.t.toFixed(0)])} if(g.boss&&boss0===null)boss0=F.t; for(const q of F.crew) if(q.down&&!q.dl){q.dl=1;downs.push(+F.t.toFixed(0))}
   if(F.ended||g.state!=='play')break }
 for(const k in ttk){const a=ttk[k].sort((x,y)=>x-y);ttk[k]=[a.length,+a[a.length>>1].toFixed(2)]}
 return {type,t:+F.t.toFixed(0),state:g.state,boss0:boss0&&+boss0.toFixed(0),bossHp:g.boss?+(g.boss.hp/g.boss.maxhp).toFixed(2):null,spawned:F.spawned,downed:F.downed,hits,downs,pow:maxPow,raids,zaps:F.zz,wps:F.wps,left:F.bombs,ttk,xp:F.crew.map(c=>[c.p.type,c.kills,0,0]),score:Math.round(F.score),pu:F.pu||[]}}'''
import os; JS=JS.replace('@SI@',os.environ.get('SI','0'))   # SI=1 plays Timberwatch
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1]); 
        for ty in sys.argv[2].split(','):
            for sd in range(int(sys.argv[3])):
                o=await g.evaluate(JS,[ty,1234+sd*77,int(sys.argv[4]) if len(sys.argv)>4 else 1,300]); print(o['type'],'WIN ' if o['bossHp'] is not None and o['bossHp']<=0 else 'lost','t',o['t'],'boss',o['boss0'],o['bossHp'],'down',o['downed'],'/',o['spawned'],'hits',o['hits'],'lostAt',o['downs'],'raids',o['raids'],o['left'],o['ttk'],[x[1] for x in o['xp']],[x[3] for x in o['xp']],o['score'],'POWERUPS',len(o['pu']),' '.join(x[0] for x in o['pu']),'TOOK',o.get('wps'),o.get('zaps') or '',flush=True) 
                await g.evaluate("(()=>{const G=window.__game;G.hangar()})()"); await g.wait_for_timeout(200)
        await b.close()
asyncio.run(main())
