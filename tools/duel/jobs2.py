import sys,asyncio,base64,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
COMMON='''const g=window.__game,X=window.__x; window.requestAnimationFrame=()=>0; let sd=11; Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647}; const S=g.S; S.deployed=['n1358','n1189','n1654']; S.cleared={0:true}; g.launch(0); const F=g.F; F.cur=F.crew.findIndex(c=>c.p.type===TYPE); F.swapFx=null;
 const I={}; for(const n of ['m_bridge','m_truck','m_gun','m_guntop','m_ringback','m_ringfront','m_ringall','cock1358','bear1189','water','shore']){const im=new Image(); im.src='lp/'+n+'.png'; await im.decode(); I[n]=im}
 window.__sea=I.water; I.water.naturalWidth; X.noSpawn(); for(let i=0;i<260;i++){X.noSpawn();X.noClouds();F.fireT=9;F.bombT=9;g.step(1/60)} g.clearRadio(); g.draw(); X.cutPfp(F.crew[F.cur].p.token); await new Promise(r=>setTimeout(r,2500)); F.form=0; const me=F.crew[F.cur];
 const cl=(v,a,b)=>Math.max(a,Math.min(b,v)), ss=(a,b,t)=>{t=cl((t-a)/(b-a),0,1);return t*t*(3-2*t)};
 const pic=(cx,im,x,y,w,rot=0,f='')=>{const h=w*im.naturalHeight/im.naturalWidth;cx.save();cx.translate(x,y);cx.rotate(rot);if(f)cx.filter=f;cx.drawImage(im,-w/2,-h/2,w,h);cx.restore()};
 const cnt=(cx,n)=>{cx.lineJoin='round';cx.font='18px Panel,sans-serif';cx.textAlign='left';cx.textBaseline='middle';cx.strokeStyle='rgba(34,13,1,.85)';cx.lineWidth=4;cx.strokeText('×'+n,41,108);cx.fillStyle='#fff8e1';cx.fillText('×'+n,41,108)};
 const taps=[]; const tap=(x,y)=>taps.push({x,y,t:0}); const drawTaps=cx=>{for(const q of taps){const u=q.t/.38;if(u>=1)continue;cx.save();cx.globalAlpha=1-u;cx.fillStyle='rgba(255,246,220,.45)';cx.strokeStyle='#fff6dc';cx.lineWidth=3;cx.beginPath();cx.arc(q.x,q.y,13+22*u,0,7);cx.fill();cx.stroke();cx.restore()}};
 const cv=document.querySelector('canvas'),cx0=cv.getContext('2d'); window.__shot=()=>{g.draw();const k=cv.width/360;cx0.setTransform(k,0,0,k,0,0);if(window.__top)__top(cx0);drawTaps(cx0);return cv.toDataURL('image/jpeg',.93).slice(23)};
 let t=0; const later=[]; const at=(s,f)=>later.push([t+s,f]), run=dt=>{for(const q of taps)q.t+=dt;for(const q of later.filter(q=>q[0]<=t)){later.splice(later.indexOf(q),1);q[1]()}};
'''
BEAR='''async()=>{const TYPE='bear';window.__bw=23;'''+COMMON+'''
 const U=22,SEC=6*U,BX=180,V=70,END=388; let off=0,shoreY=-985; F.x=78;F.y=450; F.inv=0;
 const trucks=[322,222,128,30,-66].map((y,i)=>({y,dead:0,i,ph:i*1.3})), marks=[]; let heat=0,pull=0,flT=1.7,burst=[],cd=.9,shots=0,won=0; const MISS=new Set([2]);
 const edgeY=()=>shoreY+END;
 const gunsAt=()=>{const L=[];for(let k=-2;k<8;k++){const n=k-Math.floor(off/SEC),y=off%SEC+k*SEC-SEC;if(((n%2)+2)%2===0&&y>edgeY()+70)L.push({x:BX+(((n/2|0)%2)?-1:1)*78,y,n})}return L};
 window.__ground=cx=>{ const y0=off%SEC-SEC*2,ey=edgeY(); if(shoreY>-500)cx.drawImage(I.shore,0,shoreY,360,500);
   cx.save();cx.beginPath();cx.rect(0,Math.max(-20,ey-6),360,760);cx.clip(); cx.fillStyle='rgba(6,44,58,.34)'; cx.fillRect(BX-34+20,Math.max(-10,ey+14),76,720);
   for(const q of gunsAt())pic(cx,I.m_gun,q.x+(q.x<BX?-2:2),q.y,60,0);
   for(let y=y0;y<760;y+=SEC)pic(cx,I.m_bridge,BX,y+SEC/2,5.4*U); cx.restore();
   if(ey>-30){cx.fillStyle='#b9b2a0';cx.strokeStyle='#181311';cx.lineWidth=2.4;cx.lineJoin='round';for(const s of[-1,1]){cx.beginPath();cx.roundRect(BX+s*47-13,ey-16,26,30,5);cx.fill();cx.stroke();cx.beginPath();cx.roundRect(BX+s*47-7,ey-10,14,18,3);cx.fillStyle='#cbc4b1';cx.fill();cx.lineWidth=1.4;cx.stroke();cx.lineWidth=2.4;cx.fillStyle='#b9b2a0'}}
   for(const m of marks){cx.save();cx.translate(m.x,m.y);cx.fillStyle='rgba(30,22,16,.6)';cx.beginPath();for(let i=0;i<14;i++){const a=i/14*6.283,r=m.r*(i%2?1:.68);cx[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r*.85)}cx.closePath();cx.fill();cx.restore()}
   for(const q of trucks){ cx.globalAlpha=.3;cx.fillStyle='#1b130d';cx.fillRect(q.x-11+5,q.y-32+7,24,66);cx.globalAlpha=1; pic(cx,I.m_truck,q.x,q.y,25,q.rot||0,q.dead?'brightness(.38) saturate(.6)':'') }
   for(const q of gunsAt()){ const a=Math.atan2(F.x-q.x,-(F.y-q.y)); pic(cx,I.m_guntop,q.x+(q.x<BX?-2:2),q.y,60,a); if(burst.some(b=>b.g===q.n&&b.t<.1)){const im=X.SPR.fx.muzzle2;cx.save();cx.translate(q.x,q.y);cx.rotate(a);cx.drawImage(im,-13,-46,26,26);cx.restore()} } };
 window.__onBomb=b=>{ let h=null; for(const q of trucks)if(!q.dead&&Math.abs(b.x-q.x)<21&&Math.abs(b.y-q.y)<36)h=q; if(h){h.dead=.001;X.explode(h.x,h.y,true,96);X.shake(.32);marks.push({x:h.x,y:h.y,r:24});X.sfx.thud&&X.sfx.thud();if(!trucks.some(q=>!q.dead))won=t} else if(Math.abs(b.x-BX)<40){X.explode(b.x,b.y,false,40);marks.push({x:b.x,y:b.y,r:12})} else return 0; return 1 };
 window.__ace=cx=>{};
 window.__loop=cx=>{ for(const b of burst){ if(b.t<b.w){const u=b.t/b.w;cx.save();cx.globalAlpha=.9;cx.fillStyle='#d8261c';cx.strokeStyle='#2a0d08';cx.lineWidth=2;cx.beginPath();cx.arc(b.x,b.y,2.5+5*u,0,7);cx.fill();cx.stroke();cx.restore()} else {const u=(b.t-b.w)/.6,z=b.z*(.55+.6*Math.min(1,u*3));cx.save();cx.globalAlpha=u<.45?1:1-(u-.45)/.55;cx.drawImage(X.SPR.fx.eFlak,b.x-z/2,b.y-z/2,z,z);cx.globalAlpha*=.42;cx.drawImage(X.red(X.SPR.fx.eFlak),b.x-z/2,b.y-z/2,z,z);cx.restore()} } };
 window.__top=cx=>{ pic(cx,I.m_truck,20,107,12); cnt(cx,trucks.filter(q=>!q.dead).length);
   // how far the convoy has got: the lead truck runs along the bridge to the green shore
   const lead=Math.min(...trucks.filter(q=>!q.dead).map(q=>q.y),1e9),d=lead>1e8?null:lead-edgeY(),D0=700; window.__p=d===null?window.__p:cl(1-d/D0,.03,1); const x0=112,x1=276,y=27,p=window.__p||.03; cx.save(); cx.lineJoin='round'; cx.fillStyle='#241912';cx.strokeStyle='#181311';cx.lineWidth=2.4;cx.beginPath();cx.roundRect(x0,y-6,x1-x0,12,5);cx.fill();cx.stroke(); cx.fillStyle='#a5866a';cx.beginPath();cx.roundRect(x0+2.5,y-3.5,x1-x0-5,7,3);cx.fill(); cx.fillStyle='#b5483a';cx.beginPath();cx.roundRect(x0+2.5,y-3.5,Math.max(6,(x1-x0-5)*p),7,3);cx.fill();
   cx.beginPath();cx.ellipse(x1+4,y,15,12,0,0,7);cx.fillStyle='#f6d488';cx.fill();cx.lineWidth=2.4;cx.stroke();cx.beginPath();cx.ellipse(x1+5,y-1,10,8,0,0,7);cx.fillStyle='#6f9a45';cx.fill();cx.restore(); pic(cx,I.m_truck,x0+2+(x1-x0-16)*p,y,11,Math.PI/2) };
 window.__one=()=>{ const dt=1/60; t+=dt; X.noClouds(); run(dt); off+=V*dt; shoreY+=V*dt; const tg=trucks.filter(q=>!q.dead).sort((a,b)=>b.y-a.y)[0]; cd-=dt;
   for(const q of trucks){ if(q.dead){q.dead+=dt;q.y+=V*dt;q.rot=(q.i%2?-1:1)*Math.min(.22,q.dead*.8);if(q.y<700&&Math.random()<.3)X.dmgSmoke(q.x,q.y+6,1)} else {q.x=BX+15*Math.sin(t*.9+q.ph);q.rot=.10*Math.cos(t*.9+q.ph);q.y+=(t<1?10:tg.y>345?-10:tg.y>318?6:44)*dt} }
   for(const m of marks)m.y+=V*dt;
   const over=Math.abs(F.x-BX)<48; if(pull>0)pull-=dt; heat=cl(heat+(over&&!won?dt*.19:-dt*.7),0,1); if(heat>=.98&&pull<=0&&!won)pull=1.25;
   const wx=t<.6?78:pull>0?72:tg?tg.x:t-won>1?130:BX,wy=pull>0?462:tg?cl(tg.y+100+(MISS.has(shots)?56:0),350,485):430; const vx=cl((wx-F.x)*3.2,-215,215),vy=cl((wy-F.y)*2.4,-150,150); F.x+=vx*dt;F.y+=vy*dt; F.to=null;
   // his finger: a tap lets one go
   if(tg&&over&&pull<=0&&cd<=0&&Math.abs(F.x-tg.x)<7){ const land=F.y-99, miss=MISS.has(shots); if(miss?land-tg.y>42&&land-tg.y<75:Math.abs(land-tg.y)<24){ shots++; cd=miss?.75:.95; tap(300,548); X.dropBomb(me.p,F.x,F.y); X.bullets[X.bullets.length-1].vy=-165 } }
   F.bombT=9; F.fireT=9; F.inv=0;F.shield=0;F.crew.forEach(c=>{if(c!==me)c.hp=c.max});
   flT-=dt; if(flT<=0&&t>1.4&&!won){ const G=gunsAt().filter(q=>q.y>30&&q.y<600); if(G.length){const q=G[Math.floor(Math.random()*G.length)],r=heat>.93?0:24+(1-heat)*92,a=Math.random()*6.283; burst.push({x:F.x+Math.cos(a)*r+vx*.35,y:F.y+Math.sin(a)*r*.8,t:0,w:.42,z:50,g:q.n}); } flT=.44-.2*heat }
   for(const b of burst){const p=b.t;b.t+=dt;b.y+=8*dt; if(p<b.w&&b.t>=b.w&&Math.hypot(b.x-F.x,b.y-F.y)<34){me.hp=Math.max(6,me.hp-1);F.hurtT=.25;X.shake(.35)} } burst=burst.filter(b=>b.t<b.w+.6);
   const x=F.x,y=F.y; for(const e of g.en)e.dead=true; g.step(dt); F.x=x;F.y=y; g.clearRadio(); for(const it of g.items)it.gone=true };
 window.__info=()=>[t.toFixed(1),heat.toFixed(2),trucks.map(q=>Math.round(q.y)+(q.dead?'x':'')).join(' '),'shore',Math.round(edgeY()),'shots',shots,me.hp] }'''
RAC='''async()=>{const TYPE='rac';'''+COMMON+'''
 const HT=54,WAIST=.6,HOV=140; const A={x:216,y:140,im:I.cock1358},B={x:136,y:-500,im:I.bear1189},R=[A,B]; F.x=150;F.y=400;
 let v=70,mode='fly',cur=null,frays=0,frT=9,foes=0,phase=0,hold=0,tapT=0; const drops=[],rings=[]; const N=9; let P=[],len=0,caught=null; window.__hits=0;
 const drip=(x,y,n,p,up)=>{for(let i=0;i<n;i++){const a=-Math.PI/2+(Math.random()-.5)*(up?2.1:2.8);const s=p*(.45+Math.random()*.75);drops.push({x:x+(Math.random()-.5)*16,y,vx:Math.cos(a)*s,vy:Math.sin(a)*s,fl:y+4+Math.random()*12,z:1.3+Math.random()*2.1,t:0})}};
 const ripple=(x,y,z)=>rings.push({x,y,z,t:0}); const splash=(x,y,z)=>X.fx.push({ripple:1,frames:['splash1','splash2','splash3'],x,y,t:0,life:.5,size:z,vy:0,under:0});
 const bodyW=q=>HT*q.im.naturalWidth/q.im.naturalHeight, ringW=43;
 // one man: ring at (x,ry); water is at q.y. What's under the water shows through it, pale and wavering
 const man=(cx,q,x,ry,rot)=>{ const im=q.im,w=bodyW(q),top=ry-HT*WAIST,sw=im.naturalWidth,sh=im.naturalHeight,wl=q.y+2; const air=cl((wl-top)/HT,0,1); cx.save(); cx.translate(x,ry); cx.rotate(rot||0); cx.translate(-x,-ry);
   if(air<1){ cx.save(); cx.globalAlpha=.42; const y0=top+HT*air,n=8; for(let i=0;i<n;i++){const a=air+(1-air)*i/n,b=1/n*(1-air);cx.drawImage(im,0,sh*a,sw,sh*b+1,x-w/2+Math.sin(t*4+i*1.1)*1.5,top+HT*a,w,HT*b+.4)} cx.restore(); }
   const rh=ringW*I.m_ringback.naturalHeight/I.m_ringback.naturalWidth; cx.drawImage(I.m_ringback,x-ringW/2,ry-rh/2,ringW,rh); if(air>0)cx.drawImage(im,0,0,sw,sh*air,x-w/2,top,w,HT*air); cx.drawImage(I.m_ringfront,x-ringW/2,ry-rh/2,ringW,rh); cx.restore() };
 const foam=(cx,x,y,w,a)=>{cx.save();cx.globalAlpha=a;cx.strokeStyle='#f4fbf3';cx.lineCap='round';cx.lineWidth=2.6;for(const [p,q] of[[.15,1.25],[1.5,2.4],[2.6,3.05]]){cx.beginPath();cx.ellipse(x,y,w,w*.42,0,p+Math.sin(t*2)*.08,q+Math.sin(t*2.3)*.08);cx.stroke()}cx.restore()};
 window.__ground=cx=>{ for(const r of rings){const u=r.t/1.3;cx.save();cx.globalAlpha=(1-u)*.8;cx.strokeStyle='#d9f3ea';cx.lineWidth=2.4*(1-u)+.6;cx.beginPath();cx.ellipse(r.x,r.y,r.z*(.35+u),r.z*(.35+u)*.45,0,0,7);cx.stroke();cx.restore()}
   if(cur&&(mode!=='fly')){cx.save();cx.strokeStyle='rgba(225,246,238,.55)';cx.lineWidth=1.8;for(let i=0;i<4;i++){const u=((t*.9+i/4)%1);cx.globalAlpha=(1-u)*.65;cx.beginPath();cx.ellipse(F.x*.5+cur.x*.5,cur.y+6,34+66*u,16+34*u,0,0,7);cx.stroke()}cx.restore()}
   for(const q of R){ if(q.y<-60||q.y>720||q.in||q===caught)continue; const b=Math.sin(t*2.4+q.x)*1.8+(q.dip||0); man(cx,q,q.x,q.y+b,Math.sin(t*1.7+q.x)*.05); foam(cx,q.x,q.y+5,27,.85) } };
 const strand=(cx,pts,w,c)=>{cx.strokeStyle=c;cx.lineWidth=w;cx.beginPath();pts.forEach((p,i)=>i?cx.lineTo(p[0],p[1]):cx.moveTo(p[0],p[1]));cx.stroke()};
 const rope=cx=>{ if(P.length<2)return; const S=[]; for(let i=0;i<P.length-1;i++)for(let k=0;k<6;k++){const u=k/6;S.push([P[i].x+(P[i+1].x-P[i].x)*u,P[i].y+(P[i+1].y-P[i].y)*u])} S.push([P[P.length-1].x,P[P.length-1].y]); cx.save(); cx.lineCap='round';cx.lineJoin='round'; const L=S.length,m0=Math.floor(L*.32),m1=Math.ceil(L*.6);
   const worn=frays?[0,3.4,1.6][Math.min(2,frays)]:5; const seg=(p,w)=>{if(p.length<2)return;strand(cx,p,w+2.6,'#181311');strand(cx,p,w,'#d9bd84')};
   if(frays){seg(S.slice(0,m0+1),5);seg(S.slice(m1-1),5);seg(S.slice(m0,m1),worn); // loose strands curl away from the worn stretch
     const nx=1; for(let k=0;k<frays*2;k++){const s=k%2?1:-1,p=S[k%4<2?m0:m1-1],d=k%4<2?1:-1,l=9+3*(k>>1);cx.strokeStyle='#181311';cx.lineWidth=3.6;const c=()=>{cx.beginPath();cx.moveTo(p[0]+s*1.5,p[1]);cx.quadraticCurveTo(p[0]+s*(l*.6),p[1]+d*2,p[0]+s*l,p[1]+d*(l*.75)+Math.sin(t*9+k)*1.2);cx.stroke()};c();cx.strokeStyle='#e9d3a0';cx.lineWidth=1.7;c()} }
   else {seg(S,5);} for(let i=1;i<L-1;i+=2){if(frays&&i>m0&&i<m1)continue;cx.strokeStyle='rgba(120,84,44,.75)';cx.lineWidth=1.1;cx.beginPath();cx.moveTo(S[i][0]-2,S[i][1]+1.2);cx.lineTo(S[i][0]+2,S[i][1]-1.2);cx.stroke()} cx.restore() };
 window.__ace=cx=>{ if(P.length){ const e=P[P.length-1]; rope(cx);
     if(caught){ const q=caught,ry=e.y+13+HT*WAIST,x=e.x,rot=cl((e.x-P[P.length-3].x)*-.02,-.35,.35); cx.save();cx.lineCap='round';for(const s of[-1,1])for(const [w,c] of[[4,'#181311'],[1.8,'#d9bd84']]){cx.strokeStyle=c;cx.lineWidth=w;cx.beginPath();cx.moveTo(x,e.y);cx.lineTo(x+s*ringW*.36,ry-3);cx.stroke()}cx.restore(); man(cx,q,x,ry,rot); if(q.wet>0&&ry+HT*(1-WAIST)>q.y-2)foam(cx,x,q.y+7,26,.9) }
     else {cx.save();cx.translate(e.x,e.y);cx.fillStyle='#8f9ca0';cx.strokeStyle='#181311';cx.lineWidth=2;cx.beginPath();cx.arc(0,2,4.4,0,7);cx.fill();cx.stroke();cx.lineWidth=4.6;cx.beginPath();cx.arc(1,10,5,-1.2,2.6);cx.stroke();cx.strokeStyle='#c4cdd0';cx.lineWidth=2;cx.stroke();cx.restore()} }
   if(snap){cx.save();cx.lineCap='round';for(const [w,c] of[[7,'#181311'],[4.4,'#d9bd84']]){cx.strokeStyle=c;cx.lineWidth=w;cx.beginPath();cx.moveTo(F.x,F.y+8);const l=46*(1-snap/.7);cx.quadraticCurveTo(F.x+Math.sin(t*26)*14,F.y+8+l*.5,F.x+Math.sin(t*20+1)*16,F.y+8+l);cx.stroke()}cx.restore()}
   for(const d of drops){const a=Math.atan2(d.vy,d.vx);cx.save();cx.translate(d.x,d.y);cx.rotate(a+Math.PI/2);cx.beginPath();cx.moveTo(0,-d.z*1.9);cx.quadraticCurveTo(d.z*1.25,.2,0,d.z*1.2);cx.quadraticCurveTo(-d.z*1.25,.2,0,-d.z*1.9);cx.strokeStyle='#181311';cx.lineWidth=2;cx.stroke();cx.fillStyle='#f6fbf4';cx.fill();cx.restore()} };
 let snap=0,out=false,fall=null; const H=[];
 window.__top=cx=>{ pic(cx,I.m_ringall,21,107,25); cnt(cx,3-R.filter(q=>q.in).length) };
 const lower=()=>{tap(300,548);mode='down';len=8;frays=0;P=Array.from({length:N},(_,i)=>({x:F.x,y:F.y+8+i,px:F.x,py:F.y+8+i}))};
 const verlet=dt=>{ P[0].x=F.x;P[0].y=F.y+8;P[0].px=F.x;P[0].py=F.y+8; for(let i=1;i<P.length;i++){const p=P[i],x=p.x,y=p.y,k=.985;p.x+=(p.x-p.px)*k;p.y+=(p.y-p.py)*k+900*dt*dt;p.px=x;p.py=y} const d=len/(P.length-1); for(let it=0;it<24;it++)for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1],dx=b.x-a.x,dy=b.y-a.y,l=Math.hypot(dx,dy)||1,o=(l-d)/l*(i?.5:1);if(i){a.x+=dx*o;a.y+=dy*o}b.x-=dx*o;b.y-=dy*o} };
 window.__one=()=>{ const dt=1/60; t+=dt; X.noClouds(); run(dt); if(snap>0){snap+=dt;if(snap>.7)snap=0}
   for(const d of drops){d.t+=dt;d.vy+=330*dt;d.x+=d.vx*dt;d.y+=d.vy*dt;if(d.vy>0&&d.y>d.fl){d.dead=1;if(Math.random()<.3)ripple(d.x,d.y,9)}} for(let i=drops.length;i--;)if(drops[i].dead)drops.splice(i,1); for(const r of rings)r.t+=dt; for(let i=rings.length;i--;)if(rings[i].t>1.3)rings.splice(i,1);
   const nxt=R.find(q=>!q.in); let want=150; if(nxt)want=cl((452-nxt.y)*3,0,150); else want=90; v+=(want-v)*Math.min(1,dt*5); if(nxt&&nxt.y>=450)v=0; X.scr(v); for(const q of R)q.y+=v*dt; for(const r of rings)r.y+=v*dt; if(A.in&&!A.g){A.g=1;B.y=-60}
   const live=g.en.filter(e=>!e.dead&&e.y>-10); let wx=F.x,wy=F.y;
   if(phase===2){wx=nxt.x+20+88*Math.sin((t-hold)*2.5);wy=325;if(!live.length&&t>hold+1)phase=3}
   else if(nxt&&nxt.y>-50){wx=nxt.x+(mode==='up'?(caught===B&&phase<2?7:18)*Math.sin((t-tapT)*2.1):0);wy=nxt.y>=450?nxt.y-HOV:318} else {wx=170;wy=360}
   const sp=mode==='up'?95:260; F.x+=cl((wx-F.x)*3.4,-sp,sp)*dt; F.y+=cl((wy-F.y)*3,-210,210)*dt; F.to=null;
   if(mode==='fly'&&!fall&&nxt&&v<8&&nxt.y>444&&phase!==2&&Math.abs(F.x-nxt.x)<5&&Math.abs(F.y-(nxt.y-HOV))<8){ if(!cur||cur!==nxt||!hold2){cur=nxt;hold2=t} if(t-hold2>.35){tapT=t;lower();hold2=0} }
   if(mode==='down'){ const goal=cur.y-HT*WAIST-13-(F.y+8); len=Math.min(goal,len+118*dt); verlet(dt); if(len>=goal-.5&&Math.abs(P[N-1].x-cur.x)<10){mode='up';caught=cur;cur.wet=1;grab=t;splash(cur.x,cur.y+4,40);drip(cur.x,cur.y,9,95,1);ripple(cur.x,cur.y+6,46);
         if(cur===B&&phase===0){phase=1;for(const [d,x] of[[0,100],[.2,262],[.5,185]])at(d,()=>{X.addE('fighter',x,-34,{hy:140+Math.random()*50,ox:(x-180)*.7});const e=g.en[g.en.length-1];if(e)e.hp=e.maxhp=3.2});for(const d of[1.9,2.75,3.6])at(d,()=>{const e=g.en.filter(e=>!e.dead&&e.y>20).sort((a,b)=>b.y-a.y)[0];if(!e||mode!=='up')return;for(const k of[0,.09,.18])at(k,()=>{const a=Math.atan2(F.y-e.y,F.x-e.x);g.eb.push({x:e.x,y:e.y+16,vx:Math.cos(a)*300,vy:Math.sin(a)*300,r:4,c:'#ff4d6d',kind:null,ph:0})})})} } }
   else if(mode==='up'){ const q=caught; if(t-grab>.3)len-=(q===B&&phase<2?17:q===B?46:36)*dt; verlet(dt); const e=P[N-1],feet=e.y+13+HT; 
       if(feet>q.y+2){ if(Math.random()<.42)drip(e.x+(Math.random()-.5)*22,q.y+3,1,78,1); if(Math.random()<.07)ripple(e.x,q.y+6,34) }
       else if(q.wet===1){q.wet=0;q.dr=1.5;splash(e.x,q.y+4,56);drip(e.x,q.y+2,14,125,1);ripple(e.x,q.y+6,58);ripple(e.x,q.y+6,34)}
       if(q.dr>0){q.dr-=dt;if(Math.random()<.32*q.dr)drops.push({x:e.x+(Math.random()-.5)*14,y:feet-2,vx:0,vy:10,fl:q.y+5+Math.random()*6,z:1.5+Math.random(),t:0})}
       if(len<22){q.in=1;caught=null;P=[];mode='fly';frays=0;cur=null}
       else if(frays>=3){ snap=.001;const e2=P[N-1];fall={q,x:e2.x,y:e2.y+13+HT*WAIST,vy:20,vx:(e2.x-e2.px)*30};caught=null;P=[];mode='fly';frays=0;cur=null;phase=2;hold=t;hold2=0 } }
   if(fall){fall.vy+=520*dt;fall.y+=fall.vy*dt;fall.x+=fall.vx*dt;const q=fall.q; if(fall.y>=q.y){q.x=fall.x;splash(q.x,q.y+4,104);X.shake(.2);drip(q.x,q.y+2,30,190,1);ripple(q.x,q.y+6,95);at(.12,()=>ripple(q.x,q.y+6,70));at(.28,()=>ripple(q.x,q.y+6,52));q.dip=13;fall=null}}
   for(const q of R)if(q.dip>0)q.dip=Math.max(0,q.dip-15*dt);
   if(mode!=='fly')F.fireT=9; else F.fireT=Math.min(F.fireT,.1);
   F.inv=0; if(t-hitT<.7||snap>0||(phase===2&&t-hold<1.2)){for(const b of g.eb)if(Math.hypot(b.x-F.x,b.y-F.y)<40)b.gone=true} F.shield=0;F.crew.forEach(c=>{if(c!==me)c.hp=c.max}); if(phase===3)for(const e of g.en)if(!e.dead)e.dead=true;
   const h0=me.hp,x=F.x,y=F.y; g.step(dt); F.x=x;F.y=y; g.clearRadio(); for(const it of g.items)it.gone=true;
   if(me.hp<h0&&mode==='up'){frays++;hitT=t;X.shake(.25);const i=Math.floor(N*.45),s=Math.random()<.5?-1:1;for(let k=2;k<N;k++)P[k].px-=s*2.4*(k/N);window.__hits++} me.hp=Math.max(6,me.hp) };
 let hold2=0,grab=0,hitT=-9; const wm=window.__ground; window.__ground=cx=>{ const f=fall; if(f){caught=caught||f.q} wm(cx); if(f){if(caught===f.q)caught=null; man(cx,f.q,f.x,f.y,Math.sin(t*6)*.2)} };
 for(const [d,x] of[[.1,110]])at(d,()=>{X.addE('dive',x,-30,{})});
 window.__info=()=>[t.toFixed(1),mode,'ph',phase,'len',Math.round(len),'fray',frays,'A',Math.round(A.y),!!A.in,'B',Math.round(B.y),!!B.in,'en',g.en.filter(e=>!e.dead).length,'hp',me.hp] }'''
async def main():
    which=sys.argv[1]; look=len(sys.argv)>3; N=int(float(sys.argv[2])*30)
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/loop/b2',w=360,h=640,dpr=2); await g.evaluate('('+(BEAR if which=='bear' else RAC)+')()')
        ff=None if look else subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -movflags +faststart {which}2.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(N):
            await g.evaluate('()=>{__one();__one()}')
            if look and i%int(sys.argv[3]): continue
            d=base64.b64decode(await g.evaluate('()=>__shot()'))
            if look: open(f'l/{which}{i:03d}.jpg','wb').write(d); print(i,await g.evaluate('()=>__info().join(" ")'))
            else: ff.stdin.write(d)
        if ff: ff.stdin.close(); print(ff.wait())
        print(g.errs); await b.close()
asyncio.run(main())
