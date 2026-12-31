# films Crying Sun Canyon from the real game with its real sound (the published test folder). film.py <out.mp4>
import os,sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
AIM=""
ST="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){const F=G.F,P=G.wrP();if(!(G.cnBombs()&&P.length))__one();else if(G.cnBombs()&&P.length){const o=P.reduce((a,b)=>Math.abs(a.x-F.x)<=Math.abs(b.x-F.x)?a:b),t=F.t,Q=G.boss.q;let gx=o.x+Math.sin(t*1.7)*16;const it=(G.items||[]).find(i=>i.k.length>1&&i.y>60);if(it)gx=it.x;if(Q.c[3].dead&&(Q.jt<.8||Q.J.length)){const mid=Q.J.length?(Q.jn-1)%2:Q.jn%2;gx=mid?(F.x<180?34:326):180}F.x+=Math.max(-2.6,Math.min(2.6,gx-F.x));const wy=Math.min(560,o.y+210);F.y+=Math.max(-2.2,Math.min(2.2,wy-F.y));if(Math.abs(F.x-o.x)<50&&Math.abs(F.y-210-o.y)<60&&Math.floor(t*1.7)!==window.__tp){window.__tp=Math.floor(t*1.7);G.cnTap()}}}__tick(1/60)}1;1"
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1};S.stage=3;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(3)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
async def main():
    async with async_playwright() as p:
        for n,(lead,sk,sec) in enumerate((('n1358',5,24),('n1654',60,13))):
            if str(n) not in os.environ.get("SEG","012"): continue   # SEG=12 films only those again
            async with Cam(p,lead=lead,secs=sec+8) as c:
                ev=c.g.evaluate; await ev(SET%lead); await ev(FLY); print(await ev(SKIP%sk)); await c.roll(f'/tmp/cs_{n}.mp4'); await c.frames(30*sec,ST); await c.end(f'/tmp/csF{n}.mp4')
        if '2' in os.environ.get('SEG','012'):
         async with Cam(p,lead='n1189',secs=120) as c:
            ev=c.g.evaluate; await ev(SET%'n1189'); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*240&&!(G.F.air&&G.F.air.name)){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return i})()"); print('boss at',n/60); await c.roll('/tmp/cs_2.mp4'); end=None
            while c.n<30*110:
                await c.frames(1,"const G0=window.__game;if(G0.F)for(const c of G0.F.crew)if(c.hp<4)c.hp+=.02;"+ST); q=await ev("(()=>{const G=window.__game,e=G.boss;return [!!e&&e.dead]})()")
                if q[0] and end is None: end=c.n
                if end and c.n>end+80: break
            print('end',c.n/30,q); await c.end('/tmp/csF2.mp4')
asyncio.run(main())
f=''.join(f'[{i}:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[v{i}];' for i in range(3))+''.join(f'[v{i}][{i}:a]' for i in range(3))+'concat=n=3:v=1:a=1[v][s]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f'/tmp/csF{i}.mp4'] for i in range(3)],[])+['-filter_complex',f,'-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
