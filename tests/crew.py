# plays GROUND CREW with a bot, by the game's own sight. crew.py <build> <runs> <skill 0|1|2> [film.mp4 | look_dir]   env DEF=bags,gun2,balloons HELD=n SECS EVERY SEED
import sys,subprocess,base64,os; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *
BOT='''([seed,skill,def,held])=>{const g=window.__game,S=g.S; window.requestAnimationFrame=()=>0; let s=seed; const R=()=>(s=(s*16807)%2147483647)/2147483647; Math.random=R; S.basics=true; S.stage=1; S.cleared={0:1}; S.def=Object.fromEntries(def.map(k=>[k,1])); S.held=held?{0:held}:{};
 g.crewStart(0); const F=g.F,G=F.gc; F.fog=0; let think=0,ax=180,ay=250,cur=null; const sp=[260,420,640][skill],err=[26,15,7][skill];
 window.__J=()=>({t:+G.t.toFixed(1),hp:F.crew[0].hp,max:G.max,down:F.downed,of:F.spawned,lost:!!G.lost,dead:G.B.filter(b=>b.dead).map(b=>b.k).join('+'),score:Math.round(F.score)});
 window.__one=()=>{ if(g.F!==F)return false; const dt=1/60; think-=dt; if(think<=0){ think=[.42,.26,.13][skill]; let b=null,bs=1e9; for(const e of G.en){ if(e.dead||e.t<=0||e.y<15||e.out||e.y>440)continue; const w=(440-e.y)*(e.type==='gun'?1.5:e.type==='bomber'?1.3:1)+Math.hypot(e.x-G.tx,e.y-G.ty)*.5; if(w<bs){bs=w;b=e} } if(skill) for(const o of G.bo){ if(o.gone||o.kind==='pellet'||o.y>400)continue; const w=(420-o.y)*.7+Math.hypot(o.x-G.tx,o.y-G.ty)*.6; if(w<bs){bs=w;b=o} } cur=b; if(b){ const d=Math.hypot(b.x-180,b.y-524),T=.06+d/1250+.08*(2-skill); ax=b.x+(b.vx||0)*T+(R()-.5)*2*err; ay=b.y+(b.vy||0)*T+(R()-.5)*2*err } }
  const dx=ax-G.tx,dy=ay-G.ty,d=Math.hypot(dx,dy)||1,m=Math.min(d,sp*dt); G.tx+=dx/d*m; G.ty+=dy/d*m; g.step(dt); return g.F===F };
 const cv=document.querySelector('canvas'); window.__shot=()=>{g.draw(); return cv.toDataURL('image/jpeg',.93).slice(23)} }'''
async def main():
    D,n,sk=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); out=sys.argv[4] if len(sys.argv)>4 else None; df=[x for x in os.environ.get('DEF','').split(',') if x]
    async with async_playwright() as p:
        b,g=await opened(p,D,w=360,h=640,dpr=2 if out else 1); url=g.url; won=0
        for i in range(n):
            if i: await g.goto(url); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(400)
            await g.evaluate(BOT,[int(os.environ.get('SEED',1234))+i*77,sk,df,int(os.environ.get('HELD',0))])
            if not out:
                r=await g.evaluate("()=>{let n=0,j=__J();while(n++<60*200&&__one())j=__J();return j}"); await g.wait_for_timeout(150); t=await g.evaluate("document.querySelector('.sheet4 .t')?.textContent"); won+=t=='HELD!'; print('skill',sk,r,t,flush=True)
            else:
                film=out.endswith('.mp4'); ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf 23 -preset veryfast -pix_fmt yuv420p -movflags +faststart {out}'.split(),stdin=subprocess.PIPE) if film else None
                if not film: os.makedirs(out,exist_ok=True)
                skip=float(os.environ.get('SKIP',0)); await g.evaluate(f'()=>{{for(let i=0;i<{int(skip*60)};i++)__one()}}')
                for f in range(int(float(os.environ.get('SECS',30))*30)):
                    if not await g.evaluate('()=>{__one();return __one()}'): break
                    if film or f%int(os.environ.get('EVERY',15))==0:
                        d=base64.b64decode(await g.evaluate('()=>__shot()'))
                        if film: ff.stdin.write(d)
                        else: open(f'{out}/{i}_{f:04d}.jpg','wb').write(d)
                if film: ff.stdin.close(); ff.wait()
                print(await g.evaluate('()=>__J()'))
        print('held',won,'of',n,g.errs or ''); await b.close()
asyncio.run(main())
