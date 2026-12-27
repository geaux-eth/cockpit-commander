# the arrival, once, then the same pictures with each of the four mixes
import sys; from film import *; import mix as M; from mix import mix
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'film2.html'); await g.evaluate("window.__REC=0;(()=>{const G=window.__game;for(let i=0;i<60*158.6;i++)__one();G.items.length=0;G.clearRadio()})()"); sfx,mus=json.loads(await g.evaluate("__r3.snd()")); await g.evaluate("window.__REC=1;__r3.log.length=0"); t0=await g.evaluate("__r3.T")
        r=Rec(g,'/tmp/al_v.mp4'); air=bt=None
        for i in range(30*13):
            await r.go(1); q=await g.evaluate("[!!window.__game.F.air,window.__game.en.some(e=>e.type==='boss')]")
            if q[0] and air is None: air=r.n/30
            if q[1] and bt is None: bt=r.n/30
        r.end(); S=r.n/30; log=await g.evaluate("__r3.log"); print(g.errs[:2],S,air,bt); await b.close()
    a0=[x[0] for x in log if x[1]=='bossAlarm'][0]-t0; print('alarm at',a0)
    m=.95*.7*.8
    for n in ('A-together','B-back-and-forth','C-build','D-build-deep-loudspeaker'):
        M.XS['bossAlarm']=lambda n=n: M.f(f'/home/claude/r3/alarms/{n}.mp3')
        L=[('m1',0,20,[(0,m),(a0,m),(a0+.35,0),(a0+6.9,0),(a0+7.8,m),(S,m)],(1.161,69.335)),('engF',0,3,[(0,.16),(S,.16)],(.03,24.0)),('dreadIn',bt,0,[(bt,.44),(S,.44)],None),('dreadLoop',bt+4,0,[(bt+4,0),(min(S,bt+8),.24),(S+1,.24)],(.03,4.4))]
        mix(f'/home/claude/r3/out/alarm-{n}.mp4',S,t0,log,sfx,mus,L,'/tmp/al_v.mp4')
asyncio.run(main())
