# films Aetheris from the real game with its real sound (the published test folder). film.py <out.mp4>
import os,sys,subprocess; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *
ST="""const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one){const F=G.F,x0=F.x;__one();for(const i of G.items||[])if(i.k[0]==='W'&&!G.boss)i.gone=true;const MR=G.en.find(e=>e.type==='mirr'&&!e.dead);if(MR){if(MR.by&&MR.by.bt>1.4)window.__sawB=1;if(!window.__sawB)F.x=Math.max(30,Math.min(330,x0+Math.max(-3,Math.min(3,(MR.x<180?300:60)-x0))))}const R=[];for(const e of G.en)if(e.type==='ctwr'&&!e.dead&&e.m&&e.bt>.85)R.push(...G.aeP(e));R.push(...G.tnR());const Q=G.boss&&G.boss.q;
 if(R.length){const X=R.map(r=>{const d=r[3]-r[1];if(Math.abs(d)<60)return null;const u=(F.y-r[1])/d;return u<0||u>1?null:r[0]+(r[2]-r[0])*u}).filter(x=>x!==null);let b=F.x,bs=-1e9;for(let x=30;x<=330;x+=6){let s=-Math.abs(x-x0)*.4;for(const q of X)if(Math.abs(q-x)<56)s-=(56-Math.abs(q-x))*9;if(Q&&Q.bm)s-=Q.bm.s?(Q.bm.s[0]>0?x:360-x)*.9:Q.g[0].dead!==Q.g[7].dead?((Q.g[0].dead?x<Q.x:x>Q.x)?160:0):Math.abs(x-Q.x)*1.2;if(s>bs){bs=s;b=x}}F.x=x0+Math.max(-4.4,Math.min(4.4,b-x0))}
 else if(Q&&Q.tn&&Q.set&&!G.boss.sink){const P=G.tnP(),o=P.length&&P.reduce((a,b)=>Math.abs(a.x-F.x)<=Math.abs(b.x-F.x)?a:b);if(o){let gx=o.x+Math.sin(F.t*1.4)*20;const near=G.eb.find(b=>b.y>F.y-110&&b.y<F.y+10&&Math.abs(b.x-F.x)<34);if(near)gx=F.x+(near.x<F.x?70:-70);F.x=Math.max(24,Math.min(336,x0+Math.max(-3.4,Math.min(3.4,gx-x0))))}}}__tick(1/60)}1;1"""
SET="(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1,3:1};S.stage=4;S.lead='%s';G.S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(4)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*%s;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
async def main():
    async with async_playwright() as p:
        for n,(lead,sk,sec) in enumerate((('n1358',2,20),('n1654',88,10))):
            if str(n) not in os.environ.get("SEG","012"): continue   # SEG=12 films only those again
            async with Cam(p,lead=lead,secs=sec+8) as c:
                ev=c.g.evaluate; await ev(SET%lead); await ev(FLY); print(await ev(SKIP%sk)); await c.roll(f'/tmp/aeF__{n}.mp4'); await c.frames(30*sec,ST); await c.end(f'/tmp/aeF_F{n}.mp4')
        if '2' in os.environ.get('SEG','012'):
         async with Cam(p,lead='n1654',secs=120) as c:
            ev=c.g.evaluate; await ev(SET.replace('guns:1','guns:2')%'n1654'); await ev(FLY); n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*240&&!(G.F.air&&G.F.air.name)){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return i})()"); print('boss at',n/60); await c.roll('/tmp/aeF__2.mp4'); end=None
            while c.n<30*110:
                await c.frames(1,"const G0=window.__game;if(G0.F)for(const c of G0.F.crew)if(c.hp<4)c.hp+=.02;"+ST); q=await ev("(()=>{const G=window.__game,e=G.boss;return [!!e&&e.dead]})()")
                if q[0] and end is None: end=c.n
                if end and c.n>end+80: break
            print('end',c.n/30,q); await c.end('/tmp/aeF_F2.mp4')
asyncio.run(main())
f=''.join(f'[{i}:v]scale=608:1080:flags=lanczos,setsar=1,fps=30[v{i}];' for i in range(3))+''.join(f'[v{i}][{i}:a]' for i in range(3))+'concat=n=3:v=1:a=1[v][s]'
subprocess.run(['ffmpeg','-v','error','-y']+sum([['-i',f'/tmp/aeF_F{i}.mp4'] for i in range(3)],[])+['-filter_complex',f,'-map','[v]','-map','[s]','-c:v','libx264','-crf','27','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',sys.argv[1]],check=True)
