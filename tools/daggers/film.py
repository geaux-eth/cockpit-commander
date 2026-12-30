# films The Frozen Daggers from the real game with its real sound (the published test folder). film.py <out.mp4>
import sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
AIM="const e=G.boss;if(e&&e.q&&e.q.dk&&e.q.set){const L=e.q.p.filter(o=>!o.dead).sort((a,b)=>'tub pit tur'.indexOf(a.k)-'tub pit tur'.indexOf(b.k)||b.z-a.z);if(L[0])e.x=e.q.x+L[0].x*7.2}"
ST="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){"+AIM+"__one()}__tick(1/60)}1;1"
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1};S.stage=2;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(2)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
async def main():
    async with async_playwright() as p:
        for n,(lead,sk,sec) in enumerate((('n1654',5,18),('n1358',33,12))):
            async with Cam(p,lead=lead,secs=sec+8) as c:
                ev=c.g.evaluate; await ev(SET%lead); await ev(FLY); print(await ev(SKIP%sk)); await c.roll(f'/tmp/dg_{n}.mp4'); await c.frames(30*sec,ST); await c.end(f'/tmp/dgF{n}.mp4')
        async with Cam(p,lead='n1654',secs=110) as c:
            ev=c.g.evaluate; await ev(SET%'n1654'); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*240&&!(G.F.air&&G.F.air.name)){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return i})()"); print('boss at',n/60); await c.roll('/tmp/dg_2.mp4'); end=None
            while c.n<30*100:
                await c.frames(1,"const G0=window.__game;if(G0.F)for(const c of G0.F.crew)if(c.hp<4)c.hp+=.02;"+ST); q=await ev("(()=>{const G=window.__game,e=G.boss;return [!!e&&e.dead,e&&e.q?e.q.p.filter(t=>t.dead).length:0,e&&e.q&&e.q.st]})()")
                if q[1]>=3 and not getattr(c,'s1',0): c.s1=1; await ev("window.__game.bomb()")
                if q[0] and end is None: end=c.n
                if end and c.n>end+80: break
            print('end',c.n/30,q); await c.end('/tmp/dgF2.mp4')
asyncio.run(main())
f=''.join(f'[{i}:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[v{i}];' for i in range(3))+''.join(f'[v{i}][{i}:a]' for i in range(3))+'concat=n=3:v=1:a=1[v][s]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f'/tmp/dgF{i}.mp4'] for i in range(3)],[])+['-filter_complex',f,'-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
