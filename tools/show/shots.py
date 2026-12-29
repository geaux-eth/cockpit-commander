# films every clip on the show page. shots.py <clip> [clip ...]  -> show/v/<clip>.mp4 (and a picture beside it)
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from cam import *
OUT=ROOT+'/show/v/'; WON="S.stage=6;S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};"
film=open(ROOT+'/tools/dread/film.py').read(); PIL=film[film.index('window.__one=(fast)=>{'):film.index('g.step(1/60)};')]+'};'   # the test pilot from the Dreadnought films, on the game's own clock
FLY="()=>{const g=window.__game,F0=g.F,v={x:0,y:0};window.__god=1;"+PIL.replace('const F=g.F;if(!F)return;','const F=g.F;if(!F)return;if(window.__noinv===undefined)F.inv=F.inv;')+"}"
STEP="const G=window.__game;for(let i=0;i<2;i++){if(G.F&&G.state==='play'&&window.__one)__one();__tick(1/60)}1;1"
async def bounty(p,name,kind,place,f,arg,secs,fix='',how=2.6,skill=2,seed=1234,tail=60):
    async with Cam(p,lead='n1358',three=True,secs=secs+6) as c:
        g=c.g; ev=g.evaluate; men="[G.pilot('n1358'),G.pilot('n1189')]" if kind=='rescue' else str(place)
        await ev(f"(()=>{{const G=window.__game,S=G.S;{WON}G.FL.q=2;window.__kind='{kind}';__hold();for(let i=0;i<30;i++)__tick(1/60)}})()")
        await c.roll('/tmp/show_%s.mp4'%name); await ev(f"(()=>{{const G=window.__game;G.depart({place if kind=='duel' else 0},false,G.jobMake('{kind}',{men}))}})()"); n=0
        while not await ev("!!window.__game.F&&window.__game.state==='play'") and n<330: await c.frames(1); n+=1
        call={'duel':"g.job('duel',a);",'base_jobs':'g.job(k,a);','jobs':"g.job(k,[g.pilot('n1358'),g.pilot('n1189')]);"}[f]
        B=bot(f,call).replace("S.stage=6; S.cleared={0:1,1:1,2:1,3:1,4:1,5:1};","").replace("S.stage=1; S.cleared={0:true};","")
        await ev(B,arg); await ev(f"(()=>{{const J=window.__game.F.job;J.how={how};window.__shot0=0;{fix}}})()")
        ok=await c.frames(int(secs*30)-c.n,"const G=window.__game;if(G.state!=='play'||!G.F)return 0;for(let i=0;i<2;i++){if(!__one())return 0;__tick(1/60)}1;1")
        print(name,'takeoff',n,'frames, ends by itself' if not ok else 'cut'); await c.end(OUT+name+'.mp4')
async def dogfight(p): await bounty(p,'dogfight','duel',1,'duel',[1,1234,2,'111'],42,"J.A.hp*=.5;window.__heal=1;")
async def basestrike(p): await bounty(p,'basestrike','raid',3,'base_jobs',['raid',3,1234,2,0],36)
async def nightraid(p): await bounty(p,'nightraid','theft',5,'base_jobs',['theft',5,1234,2,0],42)
async def convoy(p): await bounty(p,'convoy','convoy',0,'jobs',['convoy',1234,2],36)
async def rescue(p): await bounty(p,'rescue','rescue',0,'jobs',['rescue',1234,2],36)
async def flight(p,name,lead,pre,secs,start='',during={},gold=False,three=False,takeoff=False,aim=''):   # a stretch of Mission 1: `pre` seconds are flown before the camera rolls
    async with Cam(p,lead=lead,secs=secs+4,three=three or takeoff) as c:
        g=c.g; ev=g.evaluate; await ev(f"(()=>{{const G=window.__game,S=G.S;{'S.acc=Object.fromEntries([0,1,2,3,4,5,6,7].map(i=>[i,true]));G.S.pilots.forEach(p=>{p.up={armor:2,engine:2,guns:3};p.gilt=1});' if gold else ''}S.basics=true;S.cleared={{0:1}};S.stage=1;S.lead='{lead}';__hold()}})()")
        if takeoff:
            await ev("for(let i=0;i<20;i++)__tick(1/60);window.__game.FL.q=2"); await c.roll('/tmp/show_%s.mp4'%name); await ev("window.__game.depart(0,false,null)"); n=0
            while not await ev("!!window.__game.F&&window.__game.state==='play'") and n<330: await c.frames(1); n+=1
            await ev(FLY)
        else:
            await ev("(()=>{const G=window.__game;G.hangar();G.launch(0)})()"); await ev(FLY); await ev(f"(()=>{{{start}}})()")
            await ev(f"(()=>{{const G=window.__game;for(let i=0;i<60*{pre};i++){{__one();G.step(1/60)}}}})()"); await ev(f"(()=>{{{aim}}})()"); await c.roll('/tmp/show_%s.mp4'%name)
        n=0
        for t in sorted(during)+[secs]:
            if t*30>c.n: await c.frames(int(t*30)-c.n,STEP)
            if t in during: await ev(f"(()=>{{const G=window.__game;{during[t]}}})()")
        await c.end(OUT+name+'.mp4')
async def radio(p): await flight(p,'radio','n1358',0,15)
async def formation(p): await flight(p,'formation','n1358',60,14,during={.6:"G.drop('F',G.F.x,G.F.y-120)"})
async def shield(p):   # close up: filmed at twice the size, then cut to the plane
    async with Cam(p,lead='n1358',secs=16,dpr=4) as c:
        ev=c.g.evaluate; await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1};S.stage=1;S.lead='n1358';__hold();G.hangar();G.launch(0);const F=G.F;window.__one=()=>{F.crew.forEach(c=>c.hp=c.max);F.x=200+28*Math.sin(F.t*1.5);F.y=470;G.en.length=0;G.eb.length=0};for(let i=0;i<60*28;i++){F.inv=1;__one();G.step(1/60)};})()")
        await c.roll('/tmp/show_shield.mp4'); await c.frames(20,STEP); await ev("(()=>{const G=window.__game;G.drop('S',G.F.x+20,G.F.y-130)})()"); await c.frames(150,STEP)
        for _ in range(2):
            await ev("(()=>{const G=window.__game;G.F.inv=0;G.F.fade=0;G.hitMe()})()"); await c.frames(50,STEP); await ev("(()=>{const G=window.__game;G.drop('S',G.F.x-10,G.F.y-90)})()"); await c.frames(80,STEP)
        c.ff.stdin.close(); c.ff.wait(); subprocess.run('ffmpeg -v error -y -i /tmp/show_shield.mp4 -vf crop=760:1351:440:1000,scale=720:1280:flags=lanczos -c:v libx264 -crf 24 -preset slow -pix_fmt yuv420p /tmp/show_shield2.mp4'.split(),check=True); c.tmp='/tmp/show_shield2.mp4'
        class N:  # already closed
            stdin=type('q',(),{'close':lambda s:None})(); wait=lambda s:0
        c.ff=N(); await c.end(OUT+'shield.mp4')
async def gold(p): await flight(p,'gold','n1358',0,17,gold=True,takeoff=True)
async def dreadnought(p):
    async with Cam(p,lead='n1358',secs=75) as c:
        g=c.g; ev=g.evaluate; await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1};S.stage=1;S.lead='n1358';G.S.pilots.forEach(p=>{p.up={armor:0,engine:0,guns:0}});__hold();G.hangar();G.launch(0)})()"); await ev(FLY)
        n=await ev("(()=>{const G=window.__game;let i=0;while(i++<60*230&&!G.F.air){__one();G.step(1/60)}return i})()"); print('air at',n/60)
        await c.roll('/tmp/show_dreadnought.mp4'); await c.frames(30*10,STEP); end=None
        while c.n<30*66:
            await c.frames(1,STEP); q=await ev("(()=>{const G=window.__game;return [!G.boss||G.boss.dead,G.boss?G.boss.gone:0,G.F?G.F.bombs:0]})()")
            if q[1]>=9 and not getattr(c,'s1',0): c.s1=1; await ev("window.__game.bomb()")
            if q[0] and end is None: end=c.n
            if end and c.n>end+75: break
        await c.end(OUT+'dreadnought.mp4',1)
async def crew_(p,name,place,skip,secs,df):
    async with Cam(p,secs=secs+4) as c:
        ev=c.g.evaluate; t=open(ROOT+'/tests/crew.py').read(); t=t[t.index("BOT='''")+7:t.index("'''\nasync def")]; t2=t.replace('window.requestAnimationFrame=()=>0;','').replace('g.step(dt); return g.F===F','if(!window.__live)g.step(dt); return g.F===F'); assert t2.count('__live')==1
        await ev('__hold()'); await ev(t2,[1234,2,df,0,place]); await ev(f"(()=>{{for(let i=0;i<{int(skip*60)};i++)__one();window.__live=1}})()"); await c.roll('/tmp/show_%s.mp4'%name)
        await c.frames(int(secs*30),"for(let i=0;i<2;i++){if(!__one())return 0;__tick(1/60)}1;1"); await c.end(OUT+name+'.mp4')
async def groundcrew(p): await crew_(p,'groundcrew',0,24,20,['bags','gun2'])
async def groundnight(p): await crew_(p,'groundnight',5,26,20,['bags','balloons'])
async def room(p,name,setup,plan,secs):   # the rooms, page and all: plan = {second: 'x,y' to tap, or js}
    async with Cam(p,secs=secs+4) as c:
        g=c.g; ev=g.evaluate; await ev("(()=>{const G=window.__game,S=G.S;S.cleared={0:1,1:1,2:1};S.stage=3;S.points=61250;S.best=29250;S.bests={0:29250,1:18400,2:13600};S.acc={0:1,2:1};S.aces={0:1,2:1,1:1};S.raids={0:1,2:1};S.thefts={0:1,1:1};S.held={0:1};S.pilots=S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));S.pilots.forEach(p=>p.kit=1);%s})()"%setup); await g.wait_for_timeout(1800); await ev("(()=>{__hold();for(let i=0;i<40;i++)__tick(1/60)})()"); await c.roll('/tmp/show_%s.mp4'%name)
        for i in range(int(secs*30)):
            a=plan.get(round(i/30,2)) if i%3==0 else None
            if a and a[0].isdigit(): x,y=map(int,a.split(',')); r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+x*r[2],r[1]+y*r[2])
            elif a: await ev(a)
            await ev("__tick(1/60);__tick(1/60)"); c.ff.stdin.write(await g.screenshot(type='jpeg',quality=93)); await ev("__next()"); c.n+=1
        await c.end(OUT+name+'.mp4')
async def hangar(p): await room(p,'hangar',"G.hangar();G.goSel(0)",{2.0:"window.__game.goSel(1)",5.0:"window.__game.goSel(2)",8.0:"window.__game.goSel(0)"},10)
OW="document.querySelector('[data-act=%s]').click()"
async def opsroom(p): await room(p,'opsroom',"G.openMap();G.turn(0)",{1.5:'130,200',4.5:OW%'zoomOut',5.7:'245,190',8.4:OW%'zoomOut',9.6:OW%'owNext',11.6:'255,390',14.6:OW%'zoomOut',15.8:OW%'owNext',18.2:OW%'owNext'},20.4)
async def strike(p):
    async with Cam(p,lead='n1358',secs=16) as c:
        ev=c.g.evaluate; await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1};S.stage=1;S.lead='n1358';__hold();G.hangar();G.launch(0)})()"); await ev(FLY)
        # wait for a full sky: big ones and a crowd
        print(await ev("(()=>{const G=window.__game;let i=0;while(i++<60*170){if(i>60*20){const L=G.en.filter(e=>!e.dead&&e.y>20&&e.y<430&&e.x>10&&e.x<350);if(L.length>=8&&L.some(e=>e.type==='bomber'||e.type==='gun'))return [i/60,L.length]}G.F.fireT=1;__one();G.step(1/60)}return 'none'})()"))
        await c.roll('/tmp/show_strike.mp4'); await c.frames(18,STEP); await ev("window.__game.bomb()"); await c.frames(30*8,STEP); await c.end(OUT+'strike.mp4')
async def sky(p):
    async with Cam(p,secs=4) as c:
        ev=c.g.evaluate; await ev("(async()=>{const G=window.__game;await G.dkLoad([G.dkMen()[0]])})()"); d='/tmp/sky'; os.makedirs(d,exist_ok=True); N=96
        for i in range(N):
            u=await ev(f"(()=>{{const G=window.__game,c=window.__sk=window.__sk||Object.assign(document.createElement('canvas'),{{width:1600,height:900}}),g=c.getContext('2d'),di=g.drawImage;G.dkDraw(g,1600,900,{i}/{N},{{s:'sky-only',b:'sky',men:[G.dkMen()[0]],st:[]}});return c.toDataURL('image/jpeg',.95).slice(23)}})()"); open(f'{d}/{i:03d}.jpg','wb').write(base64.b64decode(u))
        subprocess.run(f'ffmpeg -v error -y -framerate 24 -i {d}/%03d.jpg -c:v libx264 -crf 25 -preset slow -pix_fmt yuv420p -movflags +faststart {OUT}sky.mp4'.split(),check=True); os.system(f'cp {d}/000.jpg {ROOT}/show/i/sky.jpg')
async def main():
    async with async_playwright() as p:
        for k in sys.argv[1:]:
            await globals()[k](p); o=OUT+k; S=float(subprocess.run(f'ffprobe -v error -show_entries format=duration -of csv=p=0 {o}.mp4'.split(),capture_output=True,text=True).stdout)
            subprocess.run(['ffmpeg','-v','error','-y','-i',o+'.mp4','-vf',f'fps={12/S},scale=170:-1,tile=12x1','-frames:v','1',f'/tmp/sheet_{k}.jpg'])
if __name__=='__main__': asyncio.run(main())
