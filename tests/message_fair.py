# the fight waits for Orpington: flies whole missions and writes down what happens while a message (or the WARNING tape) is on screen. message_fair.py <build> <missions 0,1,..> <runs> <skill>
# must be 0: damage, new enemies, shots fired, red fire on screen, small enemies on screen. "waited" = seconds from wanting to speak to speaking
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; src=open(__file__.rsplit('/',1)[0]+'/play.py').read()
JS=src[src.index("JS='''")+6:src.index("'''\n",src.index("JS='''")+6)]
JS=JS.replace("([type,seed,skill,maxT])=>{","([type,seed,skill,maxT,si])=>{").replace("const SI=@SI@;S.cleared=SI?{0:true}:{};S.stage=SI;","const SI=si;S.cleared={};for(let i=0;i<si;i++)S.cleared[i]=true;S.stage=si;").replace("g.launch(SI);const F=g.F;","g.launch(SI);const F=g.F;const LOG=[];let cur=null,pend=0,air={hurt:0,shots:0};")
JS=JS.replace("g.step(1/60);\n","""{const h0=F.crew.map(q=>q.hp).join(),nb=new Set(g.eb),ne=new Set(g.en),up0=g.card,aw=!!F.air; g.step(1/60); if(!g.F)break; const hurt=F.crew.map(q=>q.hp).join()<h0&&F.crew.reduce((a,q)=>a+q.hp,0)<h0.split(',').reduce((a,q)=>a+ +q,0), shots=g.eb.filter(b=>!nb.has(b)).length, nw=g.en.filter(e=>!ne.has(e)&&!['boss','robot','mage'].includes(e.type)).length;
 if(aw){air.hurt+=hurt;air.shots+=shots} if(g.radio&&!g.card)pend+=1/60; if(g.card){ if(!cur)LOG.push(cur={at:+F.t.toFixed(1),waited:+pend.toFixed(1),up:0,hurt:0,shots:0,fresh:0,fire:0,small:0,ymax:0}); pend=0; if(up0){cur.up+=1/60;cur.hurt+=hurt;cur.shots+=shots;cur.fresh+=nw;cur.fire=Math.max(cur.fire,g.eb.length);cur.small=Math.max(cur.small,g.en.filter(e=>!e.dead&&['fly','dive','fighter'].includes(e.type)).length);if(g.radK>=1)cur.ymax=Math.max(cur.ymax,F.y)} } else {if(cur)cur.up=+cur.up.toFixed(1);cur=null} }
""",1).replace("return {type,","return {LOG,air,type,")
assert 'LOG.push' in JS and 'LOG,air' in JS
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,sys.argv[1]); await g.evaluate("window.requestAnimationFrame=()=>0;0"); bad=0
        for si in map(int,sys.argv[2].split(',')):
            for sd in range(int(sys.argv[3])):
                ty=('cock','bear','rac')[sd%3]; o=await g.evaluate(JS,[ty,1234+sd*77,int(sys.argv[4]),300,si]); print('mission',si,ty,'WIN ' if o['bossHp'] is not None and o['bossHp']<=0 else 'lost','t',o['t'],'boss at',o['boss0'],'down',o['downed'],'/',o['spawned'],'warning tape',o['air'],flush=True)
                for q in o['LOG']: x=q['hurt']+q['shots']+q['fresh']+q['fire']+q['small']; bad+=x>0; print('   ','BAD' if x else 'ok ',q)
                await g.evaluate("window.__game.hangar()"); await g.wait_for_timeout(150)
        print('messages that were not fair:',bad,g.errs[:3]); await b.close()
asyncio.run(main())
