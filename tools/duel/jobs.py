import sys,asyncio,base64,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
COMMON='''const g=window.__game,X=window.__x; window.requestAnimationFrame=()=>0; let sd=11; Math.random=()=>{sd=(sd*16807)%2147483647;return sd/2147483647}; const S=g.S; S.deployed=['n1358','n1189','n1654']; S.cleared={0:true}; g.launch(0); const F=g.F; F.cur=F.crew.findIndex(c=>c.p.type===TYPE); F.swapFx=null;
 const I={}; for(const n of ['m_bridge','m_truck','m_gun','m_guntop','m_raft','m_raftfront','cock1358','bear1189']){const im=new Image(); im.src='lp/'+n+'.png'; await im.decode(); I[n]=im}
 X.noSpawn(); for(let i=0;i<260;i++){X.noSpawn();F.fireT=9;F.bombT=9;g.step(1/60)} g.clearRadio(); g.draw(); X.cutPfp(F.crew[F.cur].p.token); await new Promise(r=>setTimeout(r,2500)); F.form=0; const me=F.crew[F.cur];
 const cl=(v,a,b)=>Math.max(a,Math.min(b,v)), ss=(a,b,t)=>{t=cl((t-a)/(b-a),0,1);return t*t*(3-2*t)};
 const pic=(cx,im,x,y,w,rot=0,f='')=>{const h=w*im.naturalHeight/im.naturalWidth;cx.save();cx.translate(x,y);cx.rotate(rot);if(f)cx.filter=f;cx.drawImage(im,-w/2,-h/2,w,h);cx.restore()};
 const cv=document.querySelector('canvas'),cx0=cv.getContext('2d'); window.__shot=()=>{g.draw();const k=cv.width/360;cx0.setTransform(k,0,0,k,0,0);if(window.__top)__top(cx0);return cv.toDataURL('image/jpeg',.93).slice(23)};
 const cnt=(cx,n)=>{cx.lineJoin='round';cx.font='18px Panel,sans-serif';cx.textAlign='left';cx.textBaseline='middle';cx.strokeStyle='rgba(34,13,1,.85)';cx.lineWidth=4;cx.strokeText('×'+n,41,108);cx.fillStyle='#fff8e1';cx.fillText('×'+n,41,108)};
 let t=0; const later=[]; const at=(s,f)=>later.push([t+s,f]), run=()=>{for(const q of later.filter(q=>q[0]<=t)){later.splice(later.indexOf(q),1);q[1]()}};
'''
BEAR='''async()=>{const TYPE='bear';'''+COMMON+'''
 const U=22,SEC=6*U,BX=180; let off=0; F.x=70;F.y=440; F.inv=0;
 const trucks=[318,214,110,2].map((y,i)=>({y,hp:2,dead:0,i})), marks=[]; let heat=0,hitT=0,pull=0,flT=1.6,gap=null,burst=[],end=0; const bits=[];
 const gunsAt=()=>{const L=[];for(let k=-2;k<8;k++){const n=k-Math.floor(off/SEC),y=off%SEC+k*SEC-SEC;if(((n%2)+2)%2===0)L.push({x:BX+(((n/2|0)%2)?-1:1)*78,y,n})}return L};
 window.__ground=cx=>{ const y0=off%SEC-SEC*2; cx.save(); cx.fillStyle='rgba(10,50,62,.34)'; for(let y=y0;y<760;y+=SEC){ if(gap&&Math.abs(y+SEC/2-gap.y)<4)continue; cx.fillRect(BX-34+20,y+14,76,SEC+.5) } cx.restore();
   for(const q of gunsAt()){ if(gap&&q.y<gap.y+SEC*.4&&q.y>gap.y-SEC*.4)continue; pic(cx,I.m_gun,q.x+(q.x<BX?-2:2),q.y,60,0) }
   for(let y=y0;y<760;y+=SEC){ const c=y+SEC/2; if(gap&&Math.abs(c-gap.y)<4){ if(gap.t<1.1){const u=gap.t/1.1;for(const s of[-1,1]){cx.save();cx.globalAlpha=1-u*u;cx.translate(BX,c+s*SEC*.25+s*-10*u);cx.rotate(s*.28*u);cx.scale(1-.45*u,1-.45*u);const im=I.m_bridge,h=im.naturalHeight;cx.drawImage(im,0,s<0?0:h/2,im.naturalWidth,h/2,-2.7*U,-SEC*.25,5.4*U,SEC*.5);cx.restore()}}
       // torn planks left on both ends
       for(const s of[-1,1]){ cx.save(); cx.translate(BX,c+s*SEC/2); cx.scale(1,s); const J=[[-38,0],[-36,-13],[-27,-7],[-20,-19],[-11,-9],[-3,-23],[6,-11],[13,-17],[22,-6],[30,-15],[37,-9],[38,0]]; cx.beginPath();J.forEach((p,i)=>i?cx.lineTo(...p):cx.moveTo(...p));cx.closePath();cx.fillStyle='#94754f';cx.fill();cx.strokeStyle='#181311';cx.lineWidth=2.4;cx.lineJoin='round';cx.stroke(); for(const x of[-24,-8,9,26]){cx.beginPath();cx.moveTo(x,-7);cx.lineTo(x,0);cx.lineWidth=1.4;cx.stroke()} cx.restore() } continue }
     pic(cx,I.m_bridge,BX,c,5.4*U) }
   for(const m of marks){cx.save();cx.translate(m.x,m.y);cx.fillStyle='rgba(30,22,16,.55)';cx.beginPath();for(let i=0;i<14;i++){const a=i/14*6.283,r=m.r*(i%2?1:.68);cx[i?'lineTo':'moveTo'](Math.cos(a)*r,Math.sin(a)*r*.85)}cx.closePath();cx.fill();cx.restore()}
   for(const q of trucks){ cx.globalAlpha=.3;cx.fillStyle='#1b130d';cx.fillRect(q.x-11+5,q.y-32+7,24,66);cx.globalAlpha=1; pic(cx,I.m_truck,q.x,q.y,25,q.rot||0,q.dead?'brightness(.38) saturate(.6)':'') }
   for(const q of gunsAt()){ const dx=F.x-q.x,dy=F.y-q.y; if(gap&&Math.abs(q.y-gap.y)<SEC*.4)continue; const fl=burst.some(b=>b.g===q.n&&b.t<.1); pic(cx,I.m_guntop,q.x+(q.x<BX?-2:2),q.y,60,Math.atan2(dx,-dy)); if(fl){const a=Math.atan2(dx,-dy),im=X.SPR.fx.muzzle2;cx.save();cx.translate(q.x,q.y);cx.rotate(a);cx.drawImage(im,-13,-46,26,26);cx.restore()} } };
 for(const q of trucks)q.x=BX+(q.i%2?-13:13)*.9;
 window.__onBomb=b=>{ let h=0; for(const q of trucks)if(!q.dead&&Math.abs(b.x-q.x)<26&&Math.abs(b.y-q.y)<(end?62:44)){h=1;q.hp--;q.shake=.2;if(q.hp<=0){q.dead=.001;X.explode(q.x,q.y,true,92);X.shake(.3);marks.push({x:q.x,y:q.y,r:24})}} if(gap&&Math.abs(b.y-gap.y)<SEC/2)return 0; if(Math.abs(b.x-BX)<38){X.explode(b.x,b.y,!!h,h?54:34); if(!h)marks.push({x:b.x,y:b.y,r:11}); X.sfx.thud&&X.sfx.thud(); return 1} return 0 };
 window.__ace=cx=>{};
 window.__loop=cx=>{ for(const b of burst){ if(b.t<b.w){const u=b.t/b.w;cx.save();cx.globalAlpha=.9;cx.fillStyle='#d8261c';cx.strokeStyle='#2a0d08';cx.lineWidth=2;cx.beginPath();cx.arc(b.x,b.y,2.5+5*u,0,7);cx.fill();cx.stroke();cx.restore()} else {const u=(b.t-b.w)/.6,z=b.z*(.55+.6*Math.min(1,u*3));cx.save();cx.globalAlpha=u<.45?1:1-(u-.45)/.55;cx.drawImage(X.SPR.fx.eFlak,b.x-z/2,b.y-z/2,z,z);cx.globalAlpha*=.42;cx.drawImage(X.red(X.SPR.fx.eFlak),b.x-z/2,b.y-z/2,z,z);cx.restore()} } };
 window.__top=cx=>{ const n=trucks.filter(q=>!q.dead).length; pic(cx,I.m_truck,20,107,12); cnt(cx,n)};
 window.__one=()=>{ const dt=1/60,V=70; t+=dt; X.noClouds(); run(); off+=V*dt; const live=trucks.filter(q=>!q.dead),tg=live.sort((a,b)=>b.y-a.y)[0];
   for(const q of trucks){ if(q.dead){q.dead+=dt;q.y+=V*dt;q.rot=(q.i%2?-1:1)*Math.min(.22,q.dead*.8);if(q.y<700&&Math.random()<.3)X.dmgSmoke(q.x,q.y+6,1)} else q.y+=(q.stop?V:(t<1?24:tg&&tg.y>335?-8:tg&&tg.y>300?22:62))*dt; if(q.shake>0)q.shake-=dt }
   for(const m of marks)m.y+=V*dt; if(gap){gap.y+=V*dt;gap.t+=dt}
   // the bomber: lines up, stays as long as he dares, pulls off, comes back
   const over=Math.abs(F.x-BX)<48; if(pull>0)pull-=dt; heat=cl(heat+(over&&!end?dt*.29:-dt*.62),0,1);
   if(heat>=.98&&pull<=0&&!end){pull=1.35}
   const wx=t<.7?70:pull>0?68:tg?tg.x*.5+BX*.5:end?BX+(trucks.every(q=>q.dead)?-40:0):BX,wy=pull>0?455:end?482:tg?cl(tg.y+66,330,470):400; const vx=cl((wx-F.x)*2.6,-215,215),vy=cl((wy-F.y)*2.2,-150,150); F.x+=vx*dt;F.y+=vy*dt; F.to=null;
   F.bombT=over&&!end&&t>1.2?Math.min(F.bombT,.5):.3; F.inv=0;F.shield=0;F.crew.forEach(c=>{if(c!==me)c.hp=c.max}); F.fireT=9;
   // flak: the longer he stays, the closer it bursts
   flT-=dt; if(flT<=0&&t>1.4&&!end){ const G=gunsAt().filter(q=>q.y>30&&q.y<600); if(G.length){const q=G[Math.floor(Math.random()*G.length)],r=heat>.93?0:22+(1-heat)*92,a=Math.random()*6.283; burst.push({x:F.x+Math.cos(a)*r+vx*.35,y:F.y+Math.sin(a)*r*.8,t:0,w:.42,z:50,g:q.n,hit:heat>.93}); } flT=.42-.2*heat }
   for(const b of burst){const p=b.t;b.t+=dt;b.y+=8*dt; if(p<b.w&&b.t>=b.w){ if(Math.hypot(b.x-F.x,b.y-F.y)<34){me.hp=Math.max(6,me.hp-2);F.hurtT=.25;X.shake(.35)} } } burst=burst.filter(b=>b.t<b.w+.6);
   const L=trucks.filter(q=>!q.dead); if(!gap&&L.length===1&&L[0].y>205&&L[0].y<420&&over&&!end){ end=1; const y0=off%SEC-SEC*2; let best=null; for(let y=y0;y<700;y+=SEC){const c=y+SEC/2; if(c<L[0].y-SEC*.62&&(!best||c>best))best=c} L[0].stop=0; const gy=()=>{const y0=off%SEC-SEC*2;let b=null;for(let y=y0;y<700;y+=SEC){const c=y+SEC/2;if(c<L[0].y-SEC*.62&&(b===null||c>b))b=c}return b};
       const boom=()=>{const c=gy();[[-22,-30],[20,-8],[-12,22],[24,40],[0,0]].forEach(([dx,dy],i)=>at(i*.09,()=>X.explode(BX+dx,c+dy+V*i*.09,true,i===4?120:64)));at(.16,()=>{gap={y:gy(),t:0};L[0].stop=1;X.shake(.5);for(let i=0;i<9;i++)X.fx.push({ripple:1,frames:['splash1','splash2','splash3'],x:BX+(i%3-1)*30,y:gap.y+(i/3|0)*36-36,t:-i*.03,life:.7,size:44,vy:V,under:1})})}; at(.25,boom) }
   if(end&&gap){const q=trucks.find(q=>!q.dead);if(q){q.hp=Math.min(q.hp,1);if(q.y>F.y-135&&!window.__last){window.__last=1;F.bombT=0}else F.bombT=9}else F.bombT=9}else if(end)F.bombT=9
   const h0=me.hp,x=F.x,y=F.y; for(const e of g.en)e.dead=true; g.step(dt); F.x=x;F.y=y; g.clearRadio(); for(const it of g.items)it.gone=true };
 window.__info=()=>[t.toFixed(1),heat.toFixed(2),trucks.map(q=>Math.round(q.y)+(q.dead?'x':'')).join(' '),me.hp] }'''
RAC='''async()=>{const TYPE='rac';'''+COMMON+'''
 const A={x:222,y:150,im:I.cock1358,k:0,st:0}, B={x:128,y:-420,im:I.bear1189,k:0,st:0}, R=[A,B]; F.x=150;F.y=430; let v=70,rope=0,mode='fly',cur=null,hold=0,foes=0,done=0,phase=0,wash=0; const HT=36, TOP=72;
 const man=(cx,q,x,y,k,cut)=>{const im=q.im,h=HT*(1+.18*k),w=h*im.naturalWidth/im.naturalHeight;cx.save(); if(cut)cx.drawImage(im,0,0,im.naturalWidth,im.naturalHeight*cut,x-w/2,y,w,h*cut); else cx.drawImage(im,x-w/2,y,w,h); cx.restore()};
 window.__ground=cx=>{ for(const q of R){ if(q.y<-60||q.y>700)continue; const b=Math.sin(t*2.2+q.x)*1.6;
     if(q===cur&&mode!=='fly'){cx.save();cx.strokeStyle='rgba(240,250,245,.6)';cx.lineWidth=2;for(let i=0;i<4;i++){const u=((t*.9+i/4)%1);cx.globalAlpha=(1-u)*.75;cx.beginPath();cx.ellipse(q.x,q.y+6,30+62*u,16+36*u,0,0,7);cx.stroke()}cx.restore()}
     cx.globalAlpha=.25;cx.fillStyle='#0a3a48';cx.beginPath();cx.ellipse(q.x+5,q.y+10+b,27,12,0,0,7);cx.fill();cx.globalAlpha=1; pic(cx,I.m_raft,q.x,q.y+b,60); if(q.k<=0&&!q.on)man(cx,q,q.x,q.y-25+b,0,.62); pic(cx,I.m_raftfront,q.x,q.y+b,60) } };
 window.__ace=cx=>{ if(rope>.01&&cur){ const x0=F.x,y0=F.y+6,y1=cur.y-14,ye=y0+(y1-y0)*rope,x1=x0+(cur.x-x0)*rope; const line=(a,b,c,d)=>{cx.lineCap='round';cx.strokeStyle='#181311';cx.lineWidth=4;cx.beginPath();cx.moveTo(a,b);cx.lineTo(c,d);cx.stroke();cx.strokeStyle='#d8c08a';cx.lineWidth=1.8;cx.stroke()};
     if(cur.on||cur.k>0){const yy=cur.y-25+(y0-6-(cur.y-25))*cur.k,xx=cur.x+(x0-cur.x)*cur.k+Math.sin(t*3)*3*Math.sin(cur.k*3.14); line(x0,y0,xx,yy+10); const im=cur.im,h=HT*(1+.18*cur.k); cx.save(); cx.beginPath(); cx.rect(xx-40,yy-6,80,Math.max(0,cur.k<.18?cur.y+4-yy:200)); cx.clip(); man(cx,cur,xx,yy,cur.k); cx.restore(); cx.save(); cx.strokeStyle='#181311';cx.lineWidth=5;cx.beginPath();cx.ellipse(xx,yy+h*.47,h*.27,h*.1,0,0,3.14);cx.stroke();cx.strokeStyle='#e08a2c';cx.lineWidth=2.6;cx.stroke();cx.restore(); if(cur.k<.18)pic(cx,I.m_raftfront,cur.x,cur.y+Math.sin(t*2.2+cur.x)*1.6,60) }
     else {line(x0,y0,x1,ye);cx.strokeStyle='#181311';cx.lineWidth=5;cx.beginPath();cx.ellipse(x1,ye+6,7,6,0,0,7);cx.stroke();cx.strokeStyle='#e08a2c';cx.lineWidth=2.6;cx.stroke()} } };
 window.__top=cx=>{ pic(cx,I.m_raft,21,107,25); cnt(cx,3-R.filter(q=>q.in).length) };
 window.__one=()=>{ const dt=1/60; t+=dt; X.noClouds(); run();
   const nxt=!A.in?A:!B.in?B:null; let want=70; if(nxt&&nxt.y>330)want=cl((416-nxt.y)*3,0,150); else if(nxt)want=150; if(!nxt)want=70; v+=(want-v)*Math.min(1,dt*5); if(nxt&&nxt.y>=414)v=0; X.scr(v); for(const q of R)q.y+=v*dt;
   if(A.in&&!A.gone0){A.gone0=1;B.y=-40}
   const ready=nxt&&v<14&&nxt.y>395; let wx=F.x,wy=F.y,shoot=true;
   const live=g.en.filter(e=>!e.dead&&e.y>-10);
   if(phase===2){ // broken off: guns on, deal with them first
     const e=live.sort((a,b)=>Math.abs(a.x-F.x)-Math.abs(b.x-F.x))[0]; wx=e?B.x+30+85*Math.sin((t-hold)*2.6):F.x; wy=335; if(!live.length&&t>hold+.8)phase=3 }
   else if(nxt&&nxt.y>-40){wx=nxt.x;wy=nxt.y>=414?nxt.y-TOP:342} else {wx=150;wy=400}
   F.x+=cl((wx-F.x)*3.2,-270,270)*dt; F.y+=cl((wy-F.y)*3,-220,220)*dt; F.to=null;
   const onSpot=ready&&Math.abs(F.x-nxt.x)<7&&Math.abs(F.y-(nxt.y-TOP))<9&&phase!==2;
   if(onSpot){mode='hover';cur=nxt} 
   if(mode==='hover'){ shoot=false; if(phase===2){ // let him back down, rope up
        cur.k=Math.max(0,cur.k-dt*2.6); if(cur.k<=0){cur.on=0;rope=Math.max(0,rope-dt*4);if(rope<=0){mode='fly'}} }
      else { if(!cur.on){rope=Math.min(1,rope+dt*2.2);if(rope>=1){cur.on=1}} else {cur.k=Math.min(1,cur.k+dt*(cur===B&&phase<2?.42:.7)); if(cur.k>=1){cur.in=1;cur.on=0;rope=0;mode='fly';done=t;X.sfx.hat&&X.sfx.hat()}} } }
   if(cur===B&&phase===0&&mode==='hover'&&rope>.3){phase=1; for(const [d,x] of[[0,95],[.25,265],[.6,180]])at(d,()=>{X.addE('fighter',x,-34,{hy:150+Math.random()*50,ox:(x-180)*.6});const e=g.en[g.en.length-1];if(e){e.hp=e.maxhp=3.2}})}
   if(phase===1&&B.k>.55&&live.some(e=>e.y>70)){phase=2;hold=t}
   if(shoot===false||mode==='hover')F.fireT=9; else F.fireT=Math.min(F.fireT,.1);
   F.inv=0;F.shield=0;F.crew.forEach(c=>{if(c!==me)c.hp=c.max});me.hp=Math.max(5,me.hp); if(phase===3&&!B.in)for(const e of g.en)if(!e.dead)e.dead=true;
   const x=F.x,y=F.y; g.step(dt); F.x=x;F.y=y; g.clearRadio(); for(const it of g.items)it.gone=true };
 for(const [d,x] of[[.1,120],[.5,215]])at(d,()=>{X.addE('dive',x,-30,{})});
 window.__info=()=>[t.toFixed(1),mode,phase,'A',Math.round(A.y),A.k.toFixed(2),!!A.in,'B',Math.round(B.y),B.k.toFixed(2),!!B.in,g.en.filter(e=>!e.dead).length,me.hp] }'''
async def main():
    which=sys.argv[1]; look=len(sys.argv)>3; N=int(float(sys.argv[2])*30)
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/loop/b2',w=360,h=640,dpr=2); await g.evaluate('('+(BEAR if which=='bear' else RAC)+')()')
        out=f'{which}.mp4'; ff=None if look else subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE)
        for i in range(N):
            await g.evaluate('()=>{__one();__one()}')
            if look and i%int(sys.argv[3]): continue
            d=base64.b64decode(await g.evaluate('()=>__shot()'))
            if look: open(f'l/{which}{i:03d}.jpg','wb').write(d); print(i,await g.evaluate('()=>__info().join(" ")'))
            else: ff.stdin.write(d)
        if ff: ff.stdin.close(); print(ff.wait())
        print(g.errs); await b.close()
asyncio.run(main())
