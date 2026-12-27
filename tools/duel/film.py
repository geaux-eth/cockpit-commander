import sys,asyncio,base64,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
JS='''async()=>{const g=window.__game,X=window.__x; window.requestAnimationFrame=()=>0; const S=g.S; S.deployed=['n1358','n1189','n1654']; S.cleared={0:true}; g.launch(0); const F=g.F; F.cur=F.crew.findIndex(c=>c.p.type==='cock'); F.swapFx=null; F.inv=0;
 const L=[]; for(let i=0;i<48;i++){const im=new Image(); im.src='lp/'+String(i).padStart(2,'0')+'.png'; await im.decode(); L.push(im)}
 X.noSpawn(); for(let i=0;i<260;i++){X.noSpawn();F.fireT=9;g.step(1/60)} g.clearRadio(); F.x=180;F.y=410;F.form=0;
 const A={x:176,y:760,lean:0,hp:1,dead:0}, ss=(a,b,t)=>{t=Math.max(0,Math.min(1,(t-a)/(b-a)));return t*t*(3-2*t)};
 let t=0,shotAt=[1.05,1.3,1.55,1.95,2.2,2.45],px=180,ax=176,v=0; const T0=2.85,TL=1.75; window.__t=()=>t;
 const U=56/324*400;   // width of the picture so its wings match the drawn plane
 window.__ace=cx=>{ if(A.y>720||A.dead>1.1)return; const im=X.SPR.m1.fighter,w=44*(1-A.dead*.5),h=w*im.naturalHeight/im.naturalWidth,sh=X.SPR.m1['fighter-shadow']; if(sh){cx.globalAlpha=.7;const q=1-A.dead*.8;cx.drawImage(sh,A.x+27*q-w*.15,A.y+56*q-h*.15,w*.3,h*.3);cx.globalAlpha=1}
   cx.save();cx.translate(A.x,A.y);cx.rotate(Math.PI+A.lean*.012+A.dead*2.4);const r=X.rollIm(im,'m1',Math.max(-34,Math.min(34,-A.lean)));cx.drawImage(r,-w/2,-h/2,w,h);const k=w/im.naturalWidth;if(A.dead<.2)X.drawProp(X.propF(t),-w/2+85*k,-h/2+136*k,14);cx.restore() };
 window.__loop=cx=>{ window.__h=0; if(t<T0||t>T0+TL)return; const u=(t-T0)/TL,th=360*(u+Math.sin(u*Math.PI*2)*-.045),a=th*Math.PI/180,H=(1-Math.cos(a))/2; window.__h=H; const sc=1+.95*H,z=U*sc,im=L[Math.round(th/7.5)%48],un=56/4.9*sc;
   const disc=()=>{const oy=-1.72*un*Math.cos(a),rx=1.12*un,ry=Math.max(1.2,rx*Math.abs(Math.sin(a)));cx.save();cx.translate(F.x,F.y+oy);cx.fillStyle='rgba(255,250,235,.3)';cx.beginPath();cx.ellipse(0,0,rx,ry,0,0,7);cx.fill();cx.strokeStyle='rgba(255,250,235,.55)';cx.lineWidth=1.2;cx.stroke();cx.restore()};
   if(Math.sin(a)<0)disc(); cx.drawImage(im,F.x-z/2,F.y-z/2,z,z); if(Math.sin(a)>=0)disc() };
 window.__one=()=>{ const dt=1/60; t+=dt; const lp=t>=T0&&t<=T0+TL; window.__hide=lp; F.inv=0; F.crew.forEach(c=>c.hp=c.max); F.shield=0; X.noItems; for(const it of g.items)it.gone=true; 
   // you
   let wx=180+(t<T0?62*Math.sin(Math.max(0,t-.7)*2.6):0); if(t>T0+TL)wx=A.x+(A.vx||0)*32; const ox=F.x; 
   if(lp){const u=(t-T0)/TL,a=2*Math.PI*u; F.x+=((180)-F.x)*.05; F.y=410+150*ss(.25,1,u)-Math.sin(a)*62; F.to=null} else {F.x+=Math.max(-5.2,Math.min(5.2,(wx-F.x)*.12)); F.y=t<T0?410:560-60*ss(T0+TL,T0+TL+1.6,t)}
   F.fireT=(t>T0+TL+.12&&A.dead<=0)||t<.5?Math.min(F.fireT,.08):9;
   // the ace: follows you, overshoots, then runs
   if(A.dead<=0){const oax=A.x; const want=t<T0+.2?F.x:t<T0+TL?180:180+52*Math.sin((t-T0-TL)*2.0); A.x+=Math.max(-4.6,Math.min(4.6,(want-A.x)*.085)); A.vx=A.x-oax; A.lean+=((A.x-oax)*11-A.lean)*.2; A.y=760-205*ss(.1,1.0,t)-(t>T0?300*ss(T0+.15,T0+TL+.15,t):0)}
   else {A.dead+=dt; A.y+=50*dt; if(Math.random()<.5)X.dmgSmoke(A.x,A.y,1)}
   while(shotAt.length&&t>shotAt[0]){shotAt.shift(); for(const d of[-7,7])g.eb.push({x:A.x+d,y:A.y-24,vx:0,vy:-330,r:4,c:'#ff4d6d',kind:null,ph:0})}
   for(const b of g.eb) if(Math.hypot(b.x-F.x,b.y-F.y)<34&&!lp) b.x+=b.x<F.x?-3:3;
   for(const b of X.bullets) if(!b.gone&&A.dead<=0&&t>T0+TL&&Math.abs(b.x-A.x)<17&&Math.abs(b.y-A.y)<16){b.gone=true;A.hp-=.07;X.fx.push({frames:['spark1','spark2','spark3'].filter(k=>X.SPR.fx[k]),x:b.x,y:b.y,t:0,life:.12,size:20});if(A.hp<=0){A.dead=.001;X.explode(A.x,A.y,true,84);X.shake(.3)}}
   if(A.hp<.6&&A.dead<=0&&Math.random()<.25)X.dmgSmoke(A.x,A.y+12,A.hp<.3);
   const fx0=F.x,fy0=F.y; g.step(dt); g.clearRadio(); if(lp){F.x=fx0;F.y=fy0} };
 const cv=document.querySelector('canvas'),cx=cv.getContext('2d');
 window.__shot=()=>{g.draw(); const q=t-(T0-.42); for(const s of[0,.2]){const u=(q-s)/.34; if(u>0&&u<1){const k=cv.width/360;cx.save();cx.setTransform(k,0,0,k,0,0);cx.globalAlpha=1-u;cx.fillStyle='rgba(255,246,220,.45)';cx.strokeStyle='#fff6dc';cx.lineWidth=3;cx.beginPath();cx.arc(272,520,14+22*u,0,7);cx.fill();cx.stroke();cx.restore()}} return cv.toDataURL('image/jpeg',.93).slice(23)} }'''
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/loop/b',w=360,h=640,dpr=2); await g.evaluate('('+JS+')()')
        look=len(sys.argv)>1; n=0; ff=None if look else subprocess.Popen('ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 19 -preset fast -pix_fmt yuv420p -movflags +faststart loop.mp4'.split(),stdin=subprocess.PIPE)
        for i in range(216):
            await g.evaluate('()=>{__one();__one()}')
            if look and i%6: continue
            d=base64.b64decode(await g.evaluate('()=>__shot()'))
            if look: open(f'l/{i:03d}.jpg','wb').write(d)
            else: ff.stdin.write(d)
        if ff: ff.stdin.close(); print(ff.wait())
        print(g.errs); await b.close()
asyncio.run(main())
