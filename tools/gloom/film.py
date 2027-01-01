# films Gloomwater from the real game with its real sound (the published test folder). film.py <out.mp4>
import os,sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
AIM=""
ST="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){const F=G.F,Q=G.boss&&G.boss.q;for(const it of G.items||[])if(it.k[0]==='W'&&!G.boss)it.gone=true;if(!(Q&&G.cnBombs()&&Q.set))__one();else{const t=F.t;let gx=Q.x+Math.sin(t*1.5)*20;const it=(G.items||[]).find(i=>i.k.length>1&&i.y>60&&i.y<F.y+20);if(it)gx=it.x;const near=G.eb.filter(b=>b.y>F.y-120&&b.y<F.y+16&&Math.abs(b.x+b.vx*(F.y-b.y)/Math.max(60,b.vy)-F.x)<50).sort((a,b)=>b.y-a.y)[0];if(near)gx=F.x+(near.x<F.x?70:-70);F.x=Math.max(40,Math.min(320,F.x+Math.max(-3.1,Math.min(3.1,gx-F.x))));const wy=near?560:Q.mo?546:510;F.y+=Math.max(-2.2,Math.min(2.2,wy-F.y));if(Math.abs(F.x-Q.x)<44&&Math.floor(t*1.8)!==window.__tp){window.__tp=Math.floor(t*1.8);G.cnTap()}}}__tick(1/60)}1;1"
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1,3:1,4:1};S.stage=5;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:2,engine:1,guns:2}});__hold();G.hangar();G.launch(5)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
async def main():
    async with async_playwright() as p:
        for n,(lead,sk,sec) in enumerate((('n1358',35,15),('n1654',104,13))):
            if str(n) not in os.environ.get("SEG","012"): continue   # SEG=12 films only those again
            async with Cam(p,lead=lead,secs=sec+8) as c:
                ev=c.g.evaluate; await ev(SET%lead); await ev(FLY); print(await ev(SKIP%sk)); await c.roll(f'/tmp/glf_{n}.mp4'); await c.frames(30*sec,ST); await c.end(f'/tmp/glF{n}.mp4')
        if '2' in os.environ.get('SEG','012'):
         async with Cam(p,lead='n1189',secs=120) as c:
            ev=c.g.evaluate; await ev(SET%'n1189'); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*240&&!(G.F.air&&G.F.air.name)){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return i})()"); print('boss at',n/60); await c.roll('/tmp/glf_2.mp4'); end=None
            while c.n<30*170:
                await c.frames(1,"const G0=window.__game;if(G0.F)for(const c of G0.F.crew)if(c.hp<4)c.hp+=.02;"+ST); q=await ev("(()=>{const G=window.__game,e=G.boss;return [!!e&&e.dead]})()")
                if q[0] and end is None: end=c.n
                if end and c.n>end+80: break
            print('end',c.n/30,q); await c.end('/tmp/glFull.mp4'); L=(end or c.n)/30; subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/glFull.mp4','-filter_complex',f'[0:v]trim=0:44,setpts=PTS-STARTPTS[a];[0:a]atrim=0:44,asetpts=PTS-STARTPTS,afade=t=out:st=43.6:d=0.4[b];[0:v]trim=start={L-13},setpts=PTS-STARTPTS[c];[0:a]atrim=start={L-13},asetpts=PTS-STARTPTS,afade=t=in:d=0.3[d];[a][b][c][d]concat=n=2:v=1:a=1[v][s]','-map','[v]','-map','[s]','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','/tmp/glF2.mp4'],check=True)
asyncio.run(main())
f=''.join(f'[{i}:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[v{i}];' for i in range(3))+''.join(f'[v{i}][{i}:a]' for i in range(3))+'concat=n=3:v=1:a=1[v][s]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f'/tmp/glF{i}.mp4'] for i in range(3)],[])+['-filter_complex',f,'-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
