# plays the two jobs with a bot by the game's own controls. jobs.py <build> rescue|convoy <runs> [skill 1|2] [film.mp4 | look_dir]
import sys,subprocess,base64,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
BOT='''([k,seed,skill])=>{const g=window.__game,S=g.S; window.requestAnimationFrame=()=>0; let s=seed; const R=()=>(s=(s*16807)%2147483647)/2147483647; const mr=Math.random; Math.random=R; S.basics=true; S.stage=1; S.cleared={0:true}; for(const p of S.pilots){p.lvl=1;p.xp=0;p.pts=0;delete p.mia}
 g.job(k,[g.pilot('n1358'),g.pilot('n1189')]); const F=g.F,J=F.job; g.clearRadio(); window.__log=[]; let cd=0,h0=F.crew[0].hp,tx=F.x,ty=F.y,think=0,taps=0,snaps=0,fr0=0,wasFall=0,shots=0;
 window.__J=()=>({t:+J.t.toFixed(1),hp:F.crew[0].hp,done:J.done,i:J.i,rope:J.rope&&J.rope.st,fr:J.fr,z:J.z,edge:J.edge&&Math.round(J.edge),left:J.trucks&&J.trucks.filter(q=>!q.dead).length,lost:J.lost,hot:J.hot,shots,snaps,state:g.state,x:F.x,y:F.y});
 window.__one=()=>{ if(g.F!==F) return false; const dt=1/60; cd-=dt; if(window.__heal)F.crew[0].hp=Math.max(6,F.crew[0].hp); think-=dt; const sp=(k==='rescue'?270:215)*2*(k==='rescue'&&J.rope?(J.rope.st==='up'?.3:.55):1)*.8;
  if(think<=0){ think=skill>1?.12:.24; const c=F.crew[0]; let dodge=0; for(const b of g.eb){const dy=F.y-b.y;if(dy<-10||dy>110)continue;const px=b.x+b.vx*dy/Math.max(60,b.vy);if(Math.abs(px-F.x)<24&&R()<(skill>1?.8:skill?.5:0))dodge=px<F.x?1:-1}
   if(k==='rescue'){ const m=J.men[J.i]; if(J.rope&&J.rope.st==='up'){tx=F.x+dodge*46;ty=F.y} else if(m&&m.st!=='wait'&&m.y>60){ const foes=g.en.filter(e=>!e.dead&&e.y>0&&e.type==='fighter'); if(foes.length&&!J.rope){const e=foes[0];tx=e.x+(R()-.5)*30+dodge*50;ty=430} else {tx=m.x-5+(R()-.5)*(skill>1?4:12)+(J.rope?0:dodge*40);ty=Math.max(120,m.y-70)} } else {const e=g.en.find(e=>!e.dead&&e.y>0);tx=(e?e.x:180)+dodge*50;ty=420} }
   else { const q=J.trucks.filter(q=>!q.dead).sort((a,b)=>b.y-a.y)[0]; if(window.__off>0){tx=62;ty=460} else if(q){tx=q.x+(R()-.5)*(skill>1?6:16);ty=Math.max(120,q.y+99+(R()-.5)*(skill>1?14:34))} if(J.hot>(skill>1?.86:.97)&&!(window.__off>0))window.__off=1.25 } }
  if(window.__off>0)window.__off-=dt; if(k==='rescue'&&F.crew[0]){ if(J.fall&&!wasFall)snaps++; if(J.fr>fr0)shots++; fr0=J.fr; wasFall=!!J.fall }
  const vx=Math.max(-sp,Math.min(sp,(tx-F.x)*6)),vy=Math.max(-sp,Math.min(sp,(ty-F.y)*5)); F.x=Math.max(14,Math.min(346,F.x+vx*dt)); F.y=Math.max(70,Math.min(550,F.y+vy*dt));
  if(k==='rescue'){const m=J.men[J.i];if(!J.rope&&m&&m.st==='sea'&&J.v<4&&Math.abs(F.x+5-m.x)<7&&Math.abs(m.y-F.y-70)<22&&cd<=0&&!g.en.some(e=>!e.dead&&e.type==='fighter')){cd=.8;g.jobTap();window.__tap=.3}}
  else {const q=J.trucks.find(q=>!q.dead&&Math.abs(q.x-F.x)<16&&Math.abs(F.y-99-q.y)<30&&R()<(skill>1?.2:.08));if(q&&cd<=0&&!(window.__off>0)){cd=skill>1?.55:.8;shots++;g.jobTap();window.__tap=.3}}
  if(window.__tap>0)window.__tap-=dt; g.step(dt); return g.F===F };
 const cv=document.querySelector('canvas'),cx=cv.getContext('2d'); window.__shot=()=>{g.draw(); if(window.__tap>0){const k=cv.width/360,u=1-window.__tap/.3;cx.save();cx.setTransform(k,0,0,k,0,0);cx.globalAlpha=1-u;cx.fillStyle='rgba(255,246,220,.45)';cx.strokeStyle='#fff6dc';cx.lineWidth=3;cx.beginPath();cx.arc(300,548,13+22*u,0,7);cx.fill();cx.stroke();cx.restore()} return cv.toDataURL('image/jpeg',.93).slice(23)} }'''
async def main():
    D,k,n=sys.argv[1],sys.argv[2],int(sys.argv[3]); sk=int(sys.argv[4]) if len(sys.argv)>4 else 1; out=sys.argv[5] if len(sys.argv)>5 else None
    async with async_playwright() as p:
        for i in range(n):
            b,g=await opened(p,D,w=360,h=640,dpr=2 if out else 1); await g.evaluate(f"window.__heal={os.environ.get('HEAL',0)}"); await g.evaluate(BOT,[k,int(os.environ.get('SEED',1234))+i*77,sk]); last=None
            if not out:
                r=await g.evaluate("()=>{let n=0,j=__J();while(n++<60*180&&__one())j=__J();return [n/60,j]}"); await g.wait_for_timeout(150); print(k,'skill',sk,'secs',round(r[0]),r[1],(await g.evaluate("document.querySelector('.sheet4 .t')?.textContent")))
            else:
                film=out.endswith('.mp4'); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 23 -preset fast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE) if film else None
                if not film: os.makedirs(out,exist_ok=True)
                for f in range(int(float(os.environ.get('SECS',30))*30)):
                    if not await g.evaluate('()=>{__one();return __one()}'): break
                    if film or f%int(os.environ.get('EVERY',15))==0:
                        d=base64.b64decode(await g.evaluate('()=>__shot()'))
                        if film: ff.stdin.write(d)
                        else: open(f'{out}/{f:04d}.jpg','wb').write(d)
                if film: ff.stdin.close(); ff.wait()
                print(await g.evaluate('()=>__J()')); await g.wait_for_timeout(300); await g.screenshot(path='/tmp/jobend.png')
            print(g.errs or ''); await b.close()
asyncio.run(main())
