# films Timberwatch from the real game with its real sound. film.py <out.mp4>
import sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
AIM="const e=G.boss;if(e&&e.q&&e.q.set){const w=e.q.tw.filter(t=>!t.dead).pop();e.x=w?e.q.x+w.dx:e.q.x}"
ST="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){"+AIM+"__one()}__tick(1/60)}1;1"
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1};S.stage=1;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(1)})()"
async def main():
    async with async_playwright() as p:
        async with Cam(p,lead='n1189',secs=40) as c:
            ev=c.g.evaluate; await ev(SET%'n1189'); await ev(FLY); await ev("(()=>{const G=window.__game;for(let i=0;i<60*7.5;i++){__one();G.step(1/60)}})()"); await c.roll('/tmp/tw_a.mp4'); await c.frames(30*30,ST); await c.end('/tmp/twA.mp4')
        async with Cam(p,lead='n1189',secs=110) as c:
            ev=c.g.evaluate; await ev(SET%'n1189'); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*230&&!G.boss){__one();G.step(1/60)}return i})()"); print('boss at',n/60); await c.roll('/tmp/tw_b.mp4'); end=None
            while c.n<30*100:
                await c.frames(1,ST); q=await ev("(()=>{const G=window.__game,e=G.boss;return [!e||e.dead,e&&e.q?e.q.tw.filter(t=>t.dead).length:0,e&&e.q&&e.q.st]})()")
                if q[1]>=2 and not getattr(c,'s1',0): c.s1=1; await ev("window.__game.bomb()")
                if q[0] and end is None: end=c.n
                if end and c.n>end+80: break
            print('end',c.n/30,q); await c.end('/tmp/twB.mp4')
asyncio.run(main())
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/twA.mp4','-i','/tmp/twB.mp4','-filter_complex','[0:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[a];[1:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[b];[a][0:a][b][1:a]concat=n=2:v=1:a=1[v][s]','-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
