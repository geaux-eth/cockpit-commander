# plays the RAID and the THEFT with a bot, by the game's own controls. base_jobs.py <build> raid|theft <places 0-5,..> <runs> <skill 0|1|2> [film.mp4 | look_dir]   env SECS, EVERY, SEED
import sys,subprocess,base64,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
BOT='''([k,a,seed,skill,miss])=>{const g=window.__game,S=g.S; window.requestAnimationFrame=()=>0; let s=seed; const R=()=>(s=(s*16807)%2147483647)/2147483647; Math.random=R; S.basics=true; S.stage=6; S.cleared={0:1,1:1,2:1,3:1,4:1,5:1}; for(const p of S.pilots){p.lvl=1;p.xp=0;p.pts=0;delete p.mia}
 g.job(k,a); const F=g.F,J=F.job; g.clearRadio(); const sk=new Map(),skip=(q,y)=>{if(y<40){sk.set(q,R()<miss);return false}return sk.get(q)};   // miss: how often he doesn't get to a target this time round, the way a person doesn't
 let cd=0,tx=F.x,ty=F.y,think=0,lit=0;
 const Y=ly=>{let y=(J.off%1120)+ly;while(y>770)y-=1120;return y};
 window.__J=()=>({t:+J.t.toFixed(1),hp:F.crew[0].hp,st:J.st,left:J.T.filter(q=>!q.dead).length,lost:J.lost,fr:J.fr,prog:+J.prog.toFixed(2),lit:Math.round(lit),done:J.done,x:Math.round(F.x),y:Math.round(F.y)});
 window.__one=()=>{ if(g.F!==F) return false; const dt=1/60; cd-=dt; think-=dt; if(J.lit>0)lit+=dt; const sp=(k==='theft'?270:215)*2*(k==='theft'&&J.rope?(J.rope.st==='up'?.62:.5):1)*.8;
  if(think<=0){ think=skill>1?.12:.24; let ax=0,ay=0; for(const b of J.bursts) if(b.t<.46&&R()<[.2,.6,.9][skill]){const dx=F.x-b.x,dy=F.y-b.y,d=Math.hypot(dx,dy)||1;if(d<56){ax+=dx/d*60;ay+=dy/d*40}} for(const b of g.eb){const dy=F.y-b.y;if(dy<-20||dy>120)continue;const px=b.x+b.vx*dy/Math.max(60,b.vy);if(Math.abs(px-F.x)<24&&R()<[.2,.6,.9][skill])ax+=px<F.x?46:-46}
   for(const q of J.T) if(q.k==='light'&&!q.dead&&q.sy&&R()<[.3,.8,1][skill]){const dx=F.x-q.sx,dy=F.y-q.sy,d=Math.hypot(dx,dy)||1;if(d<74){ax+=dx/d*70;ay+=dy/d*50}}
   if(k==='raid'){ const L=J.T.filter(q=>!q.dead).map(q=>[q,Y(q.ly)]).filter(([q,y])=>!skip(q,y)&&y>40&&y<400).sort((a,b)=>b[1]-a[1]); const q=L[0]; tx=q?q[0].x+(R()-.5)*(skill>1?8:24):180; ty=q?Math.max(150,Math.min(540,q[1]+142)):440 }
   else if(J.st==='in'){ if(J.py>150){tx=279+(R()-.5)*(skill>1?4:12);ty=Math.max(120,J.py-72)} else {tx=180;ty=440} } else { tx=Math.max(70,Math.min(290,F.x+(180-F.x)*.25)); ty=400; for(const e of g.en) if(!e.dead&&e.y>F.y-190&&e.y<F.y+20&&Math.abs(e.x-F.x)<50&&R()<[.2,.7,.95][skill]) ax+=e.x<F.x?70:-70 }
   tx+=ax; ty+=ay }
  const vx=Math.max(-sp,Math.min(sp,(tx-F.x)*6)),vy=Math.max(-sp,Math.min(sp,(ty-F.y)*5)); F.x=Math.max(14,Math.min(346,F.x+vx*dt)); F.y=Math.max(70,Math.min(550,F.y+vy*dt));
  if(k==='raid'){ const near=Math.hypot(F.x-284,F.y-142-Y(1016))<(skill?62:40); if(cd<=0&&!near&&J.T.some(q=>!q.dead&&!sk.get(q)&&Math.abs(q.x-F.x)<26&&Math.abs(F.y-142-Y(q.ly))<24)){cd=.5;g.jobTap();window.__tap=.3} }
  else if(J.st==='in'&&!J.rope&&J.v<4&&Math.abs(F.x+5-284)<8&&Math.abs(J.py-F.y-72)<24&&cd<=0){cd=1;g.jobTap();window.__tap=.3}
  if(window.__tap>0)window.__tap-=dt; g.step(dt); return g.F===F };
 const cv=document.querySelector('canvas'),cx=cv.getContext('2d'); window.__shot=()=>{g.draw(); if(window.__tap>0){const k=cv.width/360,u=1-window.__tap/.3;cx.save();cx.setTransform(k,0,0,k,0,0);cx.globalAlpha=1-u;cx.fillStyle='rgba(255,246,220,.45)';cx.strokeStyle='#fff6dc';cx.lineWidth=3;cx.beginPath();cx.arc(300,548,13+22*u,0,7);cx.fill();cx.stroke();cx.restore()} return cv.toDataURL('image/jpeg',.93).slice(23)} }'''
async def main():
    D,k,A,n,sk=sys.argv[1],sys.argv[2],[int(x) for x in sys.argv[3].split(',')],int(sys.argv[4]),int(sys.argv[5]); out=sys.argv[6] if len(sys.argv)>6 else None
    async with async_playwright() as p:
        b,g=await opened(p,D,w=360,h=640,dpr=2 if out else 1); url=g.url; won=0; N=0
        for a in A:
            for i in range(n):
                if N: 
                    await g.goto(url); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(500)
                N+=1; await g.wait_for_function("window.__game.art.UI['d_fld%d'].complete"%a); await g.evaluate(BOT,[k,a,int(os.environ.get('SEED',1234))+i*77+a*13,sk,float(os.environ.get('MISS',0))])
                if not out:
                    r=await g.evaluate("()=>{let n=0,j=__J();while(n++<60*200&&__one())j=__J();return [n/60,j]}"); await g.wait_for_timeout(150); t=await g.evaluate("document.querySelector('.sheet4 .t')?.textContent"); won+=t in('CAPTURED!','STOLEN!'); print(k,a,'skill',sk,'secs',round(r[0]),r[1],t,flush=True)
                else:
                    film=out.endswith('.mp4'); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE) if film else None
                    if not film: os.makedirs(out,exist_ok=True)
                    for f in range(int(float(os.environ.get('SECS',30))*30)):
                        if not await g.evaluate('()=>{__one();return __one()}'): break
                        if film or f%int(os.environ.get('EVERY',15))==0:
                            d=base64.b64decode(await g.evaluate('()=>__shot()'))
                            if film: ff.stdin.write(d)
                            else: open(f'{out}/{a}_{f:04d}.jpg','wb').write(d)
                    if film: ff.stdin.close(); ff.wait()
                    print(await g.evaluate('()=>__J()')); await g.wait_for_timeout(300); await g.screenshot(path=f'/tmp/{k}end.png')
        print('won',won,'of',N,g.errs or ''); await b.close()
asyncio.run(main())
