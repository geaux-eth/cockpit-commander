import sys; from film import *; from mix import mix
M=.7
async def lay(g): return json.loads(await g.evaluate("__r3.snd()"))
MU=lambda a,S:[('m1',0,a,[(0,.95*M*.8),(S,.95*M*.8)],(1.161,69.335)),('engF',0,3,[(0,.16),(S,.16)],(.03,24.0))]
async def strike(p):
    b,g=await opened(p); await g.evaluate("window.__REC=0;for(let i=0;i<60*129.4;i++){if(i>60*124.5)window.__game.F.fireT=1;__one()}"); sfx,mus=await lay(g); await g.evaluate("window.__REC=1;__r3.log.length=0"); t0=await g.evaluate("__r3.T")
    r=Rec(g,'/tmp/strike_v.mp4'); await r.go(27); await g.evaluate("window.__game.bomb()"); await r.go(205); r.end(); S=r.n/30; log=await g.evaluate("__r3.log"); print(g.errs[:2],S); mix('out_strike.mp4',S,t0,log,sfx,mus,MU(40,S),'/tmp/strike_v.mp4'); await b.close()
async def boss(p):
    b,g=await opened(p); await g.evaluate("window.__NEWBOSS=1;window.__REC=0;const G=window.__game;for(let i=0;i<60*158;i++)__one();G.en.length=0;for(let i=0;i<20;i++)__one()"); sfx,mus=await lay(g); await g.evaluate("window.__REC=1;__r3.log.length=0"); t0=await g.evaluate("__r3.T")
    r=Rec(g,'/tmp/boss_v.mp4'); bt=None; called=False; end=None
    while r.n<30*60:
        await r.go(1); q=await g.evaluate("(()=>{const G=window.__game;if(!G.F)return null;const b=G.en.find(e=>e.type==='boss');return [b?b.gone||0:-1,!!(b&&b.sunk),!!b]})()")
        if q is None: break
        if q[2] and bt is None: bt=r.n/30; print('arrives',bt)
        if q[0]>=9 and not called: called=True; await g.evaluate("window.__game.bomb()"); print('strike',r.n/30)
        if called and not q[2] and end is None: end=r.n; print('gone',end/30)
        if end and r.n>end+66: break
    r.end(); S=r.n/30; log=await g.evaluate("__r3.log"); print(g.errs[:2],S)
    L=MU(20,S)+[('dreadIn',bt,0,[(bt,.44),(S,.44)],None),('dreadLoop',bt+4,0,[(bt+4,0),(bt+8,.24),((end or r.n)/30-2.3,.24),((end or r.n)/30-1.2,0),(S,0)],(.03,4.4))]
    mix('out_boss.mp4',S,t0,log,sfx,mus,L,'/tmp/boss_v.mp4'); json.dump([bt,S],open('/tmp/boss_t.json','w')); await b.close()
async def warn(p):   # the arrival as it is in the game today, then the same pictures with his air-raid siren
    b,g=await opened(p); await g.evaluate("window.__STRIKE=0;window.__REC=0;const G=window.__game;for(let i=0;i<60*158;i++)__one();G.en.length=0;for(let i=0;i<20;i++)__one()"); sfx,mus=await lay(g); await g.evaluate("window.__REC=1;__r3.log.length=0"); t0=await g.evaluate("__r3.T")
    r=Rec(g,'/tmp/warn_v.mp4'); bt=None
    for i in range(30*13):
        await r.go(1)
        if bt is None and await g.evaluate("window.__game.en.some(e=>e.type==='boss')"): bt=r.n/30
    r.end(); S=r.n/30; log=await g.evaluate("__r3.log"); print(g.errs[:2],S,bt,sorted(set(x[1] for x in log)))
    D=[('dreadIn',bt,0,[(bt,.44),(S,.44)],None),('dreadLoop',bt+4,0,[(bt+4,0),(bt+8,.24),(S,.24)],(.03,4.4))]
    mix('out_warnA.mp4',S,t0,log,sfx,mus,MU(20,S)+D,'/tmp/warn_v.mp4')
    L2=[x for x in log if x[1]!='alarm']+[[t0+bt,'siren',.75,1]]; L=MU(20,S); L[0]=('m1',0,20,[(0,.532),(bt,.532),(bt+.5,0),(bt+4.2,0),(bt+4.5,.532),(S,.532)],(1.161,69.335))
    mix('out_warnB.mp4',S,t0,L2,sfx,mus,L+D[:1],'/tmp/warn_v.mp4'); await b.close()
async def main():
    async with async_playwright() as p: await globals()[sys.argv[1]](p)
asyncio.run(main())
