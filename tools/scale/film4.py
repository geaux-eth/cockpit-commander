# all four missions at the one scale, from the real game (the published test folder). film4.py <out.mp4>
import sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
SEG=[(0,'n1358',100,11),(1,'n1189',29.5,13),(2,'n1358',60,13),(3,'n1358',12,13)]
SET="(()=>{let sd=77;Math.random=()=>(sd=(sd*16807)%%2147483647)/2147483647;const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1};S.stage=%d;S.lead='%s';S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(%d);G.F.wpT=999})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
ST="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){for(const c of G.F.crew)c.hp=Math.max(c.hp,8);__one()}__tick(1/60)}1;1"
async def main():
    async with async_playwright() as p:
        for i,l,sk,sec in SEG:
            async with Cam(p,lead=l,secs=sec+8) as c:
                ev=c.g.evaluate; await ev(SET%(i,l,i)); await ev(FLY); print(i,await ev(SKIP%sk),flush=True); await c.roll(f'/tmp/f4_{i}.mp4'); await c.frames(30*sec,ST); await c.end(f'/tmp/f4F{i}.mp4')
asyncio.run(main())
n=len(SEG); f=''.join(f'[{i}:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[v{i}];' for i in range(n))+''.join(f'[v{i}][{i}:a]' for i in range(n))+f'concat=n={n}:v=1:a=1[v][s]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f'/tmp/f4F{i}.mp4'] for i in range(n)],[])+['-filter_complex',f,'-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
