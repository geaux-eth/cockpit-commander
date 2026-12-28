# flies the duels with a bot. duel.py <build> <aces e.g. 0,1,2> <runs> <skill 0|1|2> [film.mp4 | look_dir]   env UP=012 upgrades, SECS, EVERY, NO3D=1
import sys,subprocess,base64,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
BOT='''([a,seed,skill,up])=>{const g=window.__game,S=g.S; window.requestAnimationFrame=()=>0; let s=seed; Math.random=()=>(s=(s*16807)%2147483647)/2147483647; S.basics=true; if(window.GOLD)S.acc=Object.fromEntries([0,1,2,3,4,5,6,7].map(i=>[i,true])); for(const p of S.pilots){p.lvl=1;p.xp=0;p.pts=0;delete p.mia} if(up)g.pilot('n1358').up={armor:+up[0],engine:+up[1],guns:+up[2]};
 g.job('duel',a); const F=g.F,J=F.job,A=J.A; g.clearRadio(); let think=0,tx=180,ty=400,late=0,hits=0,h0=F.crew[0].hp,loops=0,beh=0,fro=0; window.__J=()=>({t:+J.t.toFixed(1),hp:F.crew[0].hp,max:F.crew[0].max,ace:Math.round(A.hp),st:A.st,loops,hits,beh:+beh.toFixed(1),fro:+fro.toFixed(1),done:J.done,state:g.state});
 window.__one=()=>{ if(g.F!==F)return false; const dt=1/60; if(F.crew[0].hp<h0){hits++} h0=F.crew[0].hp; if(A.st==='behind')beh+=dt; if(A.st==='front')fro+=dt; think-=dt;
  if(think<=0){ think=[.34,.22,.13][skill]; if(A.st==='front'||A.st==='pass'||A.st==='in'){tx=A.x+A.vx*(skill>1?.25:.12)+(Math.random()-.5)*[46,26,10][skill];ty=300} else { ty=330; tx=F.x; }
   let bad=null; for(const b of g.eb){const dy=b.y-F.y,t=dy/-b.vy; if(t<0||t>.75)continue; const px=b.x+b.vx*t; if(Math.abs(px-F.x)<32&&Math.random()<[.35,.62,.85][skill]) bad=px}
   if(bad!==null||A.st==='wind'||A.st==='ram'){const c=bad===null?A.x:bad; const d=F.x<60?1:F.x>300?-1:c<=F.x?1:-1; tx=F.x+d*70} else if(A.st==='behind'&&Math.random()<.5) tx=F.x+(Math.random()-.5)*120; tx=Math.max(26,Math.min(334,tx)) }
  if(A.st==='behind'&&J.cd<=0&&!J.lp){late+=dt; if(late>[1.8,1.0,.45][skill]&&Math.random()<.08){g.bomb();loops++;late=0;window.__tap=.42}} else late=0;
  const sp=560; F.x=Math.max(14,Math.min(346,F.x+Math.max(-sp,Math.min(sp,(tx-F.x)*6.5))*dt)); if(!J.lp)F.y+=Math.max(-300,Math.min(300,(ty-F.y)*4))*dt; if(window.__tap>0)window.__tap-=dt; g.step(dt); return g.F===F };
 const cv=document.querySelector('canvas'),cx=cv.getContext('2d'); window.__shot=()=>{g.draw(); if(window.__tap>0){const q=.42-window.__tap,k=cv.width/360; for(const o of[0,.17]){const u=(q-o)/.25;if(u>0&&u<1){cx.save();cx.setTransform(k,0,0,k,0,0);cx.globalAlpha=1-u;cx.fillStyle='rgba(255,246,220,.45)';cx.strokeStyle='#fff6dc';cx.lineWidth=3;cx.beginPath();cx.arc(296,520,14+22*u,0,7);cx.fill();cx.stroke();cx.restore()}}} return cv.toDataURL('image/jpeg',.93).slice(23)} }'''
async def main():
    D=sys.argv[1]; L=[int(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[3]); sk=int(sys.argv[4]); out=sys.argv[5] if len(sys.argv)>5 else None; W=0; tot=0
    film=out and out.endswith('.mp4'); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE) if film else None
    async with async_playwright() as p:
        b,g=await opened(p,D,w=360,h=640,dpr=2 if out else 1)
        if out and not os.environ.get('NO3D'):
            await g.evaluate("window.__game.hangar()")
            for _ in range(120):
                await g.wait_for_timeout(500)
                if await g.evaluate("window.__game.FL.st===2"): break
            print('3D',await g.evaluate("window.__game.FL.ok"))
        for a in L:
            for i in range(n):
                await g.evaluate("window.__game.hangar()") if out is None else None
                await g.evaluate(BOT,[a,int(os.environ.get('SEED',1234))+i*77+a*7,sk,os.environ.get('UP')])
                if not out:
                    r=await g.evaluate("()=>{let n=0,j=__J();while(n++<60*200&&__one())j=__J();return [n/60,j]}"); await g.wait_for_timeout(60); w=r[1]['ace']<=0; W+=w; tot+=1; print('ace',a,'WIN ' if w else 'LOSS',round(r[0]),r[1])
                else:
                    if not film: os.makedirs(out,exist_ok=True)
                    if os.environ.get('SKIP'): await g.evaluate(f"()=>{{window.__game.F.job.how=1.3;let n=0;while(n++<{int(float(os.environ['SKIP'])*60)})__one();const A=window.__game.F.job.A;A.hp*={os.environ.get('HP',1)} }}")
                    for f in range(int(float(os.environ.get('SECS',40))*30)):
                        if not await g.evaluate('()=>{__one();return __one()}'): break
                        if film or f%int(os.environ.get('EVERY',15))==0:
                            d=base64.b64decode(await g.evaluate('()=>__shot()'))
                            if film: ff.stdin.write(d)
                            else: open(f'{out}/{a}_{f:04d}.jpg','wb').write(d)
                    print(a,await g.evaluate('()=>__J()')); await g.wait_for_timeout(200); await g.screenshot(path=f'/tmp/duelend{a}.png')
        if ff: ff.stdin.close(); ff.wait()
        print('won',W,'of',tot,g.errs or ''); await b.close()
asyncio.run(main())
