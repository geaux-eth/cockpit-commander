# the same 15 seconds of the canyon at one scale. film.py A
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/show'); from shots import *; import cam
N=sys.argv[1]; PG=open(f'/home/claude/scl/{N}/index.html').read(); SECS=15
class C2(Cam):
    async def __aenter__(s):
        ob=s.p.chromium.launch
        async def launch(**k):
            b=await ob(**k); onp=b.new_page
            async def new_page(*a,**kw):
                g=await onp(*a,**kw)
                async def pg(r): await r.fulfill(body=PG,content_type='text/html')
                await g.route('**/test/index.html*',pg); return g
            b.new_page=new_page; onc=b.new_context
            async def new_context(*a,**kw):
                c=await onc(*a,**kw)
                async def pg(r): await r.fulfill(body=PG,content_type='text/html')
                await c.route('**/test/index.html*',pg); return c
            b.new_context=new_context; return b
        s.p.chromium.launch=launch
        try: return await super().__aenter__()
        finally: s.p.chromium.launch=ob
SET="(()=>{let sd=77;Math.random=()=>(sd=(sd*16807)%2147483647)/2147483647;const G=window.__game,S=G.S;S.basics=true;S.cleared={0:1,1:1,2:1};S.stage=3;S.lead='n1358';S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});__hold();G.hangar();G.launch(3)})()"
SKIP="(()=>{const G=window.__game;for(let i=0;i<60*14.5;i++){for(const c of G.F.crew)c.hp=c.max;__one();G.step(1/60)}return G.F.t})()"
# the same path for every scale, so the three can be compared: a slow weave up the middle, guns on
ST="const G=window.__game;for(let i=0;i<2;i++){const F=G.F;if(F){for(const c of F.crew)c.hp=c.max;F.x=180+118*Math.sin(F.t*.62);F.y=520}__tick(1/60)}1;1"
async def main():
    async with async_playwright() as p:
        async with C2(p,lead='n1358',secs=SECS+8) as c:
            ev=c.g.evaluate; await ev(SET); await ev(FLY); print(N,await ev(SKIP),await ev("typeof __ev")); await c.roll(f'/tmp/sc_{N}.mp4'); await c.frames(30*SECS,ST); await c.end(f'/tmp/scF{N}.mp4')
asyncio.run(main())
