# films the six big power-ups from the real game with their real sound (build with publish first). film.py <out.mp4>
import sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
CH="const L=G.en.filter(e=>!e.dead&&!e.hid&&e.y>0&&e.y<F.y-50).sort((a,b)=>b.y-a.y),t=G.boss&&!G.boss.dead?{x:G.boss.x+Math.sin(F.t*1.3)*60}:F.wp&&F.wp.k==='spin'?{x:180+Math.sin(F.t)*70}:L[0];if(t)F.x+=Math.max(-2.6,Math.min(2.6,t.x-F.x));F.x=Math.max(40,Math.min(320,F.x));F.crew.forEach(c=>c.hp=Math.max(c.hp,c.max-3));"
ST="const G=window.__game,F=G.F;for(let i=0;i<2;i++){if(F&&G.state==='play'){"+CH+"}__tick(1/60)}1;1"
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1};S.stage=2;S.leader=S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(%d,false,%s);for(let i=0;i<60*%d;i++){const F=G.F;F.wpT=99;F.crew.forEach(c=>c.hp=c.max);%sG.step(1/60)}})()"
FOES="(()=>{const G=window.__game;[['gun',90,-30],['gun',270,-60],['fighter',180,-20],['fighter',60,-120],['fighter',300,-130]].forEach(q=>G.addE(...q));for(let i=0;i<9;i++)G.addE('fly',40+i*35,-30-(i%3)*46)})()"
async def main():
    async with async_playwright() as p:
        async with Cam(p,lead='n1189',secs=60) as c:
            ev=c.g.evaluate; await ev(SET%('n1189',1,'true',34,'')); await c.roll('/tmp/pw_a.mp4')
            for k,n in (('ball',5.2),('zap',5.4),('fire',4.8),('horn',4.8),('spin',5)):
                await ev(FOES if k in ('zap','horn','fire') else '1'); await ev(f"window.__game.wp('{k}')"); q=3 if k=='zap' else 1
                for h in range(q):
                    if h: await ev(FOES)
                    await c.frames(int(30*n/q),ST)
            await c.end('/tmp/pwA.mp4')
        async with Cam(p,lead='n1358',secs=40) as c:
            ev=c.g.evaluate; await ev(SET%('n1358',0,'false',3,'')); await ev("(()=>{const G=window.__game;for(let i=0;i<60*280&&!(G.boss&&G.boss.t>13);i++){const F=G.F;F.wpT=99;F.crew.forEach(c=>c.hp=c.max);if(i%2===0)G.en.forEach(e=>{if(e!==G.boss&&e.y>60&&e.y<500)e.hp=0.01});G.step(1/60)}})()"); await c.roll('/tmp/pw_b.mp4')
            await ev("window.__game.wp('ray')"); await c.frames(int(30*5.4),ST); await c.end('/tmp/pwB.mp4')
asyncio.run(main())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/pwB.mp4','-i','/tmp/pwA.mp4','-filter_complex','[0:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[a];[1:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[b];[a][0:a][b][1:a]concat=n=2:v=1:a=1[v][s]','-map','[v]','-map','[s]','-c:v','libx264','-crf','25','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
