import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,'/home/claude/deploytest',lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate
        await ev("(()=>{const G=window.__game;G.S.pilots=G.S.pilots.filter(p=>['n1358','n1189','n1654'].includes(p.id));for(const p of G.S.pilots){p.pts=0;p.xp=0;p.lvl=1};G.hangar()})()")
        async def end(js,name): await ev(f"(()=>{{const G=window.__game;{js}}})()"); await g.wait_for_timeout(3600); await g.screenshot(path=f'/tmp/pg_{name}.png')
        await end("G.launch(0);const F=G.F;F.score=29250;F.spawned=160;F.downed=145;F.crew.forEach((c,i)=>{const x=[380,1240,300][i];c.xp=x;c.p.xp+=x;if(i==1){c.p.lvl++;c.p.pts++;c.p.xp=390}});G.endMission('clear')",'clear')
        await end("G.hangar();G.launch(0);const F=G.F;F.score=9250;F.spawned=160;F.downed=85;F.crew.forEach((c,i)=>{c.xp=90;c.p.xp+=90;if(c.p.type==='rac')c.down=true});G.endMission('clear')",'nomedal')
        await end("G.hangar();G.launch(0);const F=G.F;F.score=9250;F.spawned=160;F.downed=85;G.endMission('fail')",'fail')
        await end("G.hangar();const J=G.jobMake('rescue',[G.pilot('n1189')]);G.launch(0,false,false,J);G.F.crew[0].xp=170;G.F.crew[0].p.xp+=170;G.F.job.men[0].st='in';G.endMission('clear')",'rescue')
        await end("G.hangar();const J=G.jobMake('convoy');G.launch(0,false,false,J);G.F.job.trucks.forEach((t,i)=>t.dead=i<9?1:0);G.F.job.lost=1;G.endMission('fail')",'convoy')
        print(g.errs); await b.close()
asyncio.run(main())
