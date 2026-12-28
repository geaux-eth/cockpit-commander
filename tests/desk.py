# the photo desk. desk.py <build> <out> page|room | make shape,picture,background,words,kind,who ...
import sys,base64; sys.path.insert(0,__file__.rsplit('/',1)[0]); from play_lib import *; import os
D,O,*J=sys.argv[1:]; os.makedirs(O,exist_ok=True); JS=open(__file__.rsplit('/',1)[0]+'/strays.js').read().split('\n',1)[1]
async def main():
    async with async_playwright() as p:
        b,g=await opened(p,D,lead='n1358',w=390,h=693,dpr=2); ev=g.evaluate
        async def snap(k,w=900): await g.wait_for_timeout(w); await g.screenshot(path=f'{O}/{k}.png'); [print('LAYOUT',k,q) for q in await ev(JS)]
        await ev("(()=>{const G=window.__game,S=G.S;S.basics=true;S.cleared={0:true};S.stage=1;S.squadron='Eastway';S.pilots.forEach(p=>{p.kit=1;p.up={armor:1,engine:1,guns:1}});G.openMap()})()"); await g.wait_for_function('window.__game.FL.st===2',timeout=60000)
        if J[0]=='room':
            await ev("window.__game.turn(0)"); await snap('room',1800); r=await ev("(()=>{const r=document.querySelector('canvas').getBoundingClientRect();return [r.left,r.top,r.width/360]})()"); await g.mouse.click(r[0]+150*r[2],r[1]+300*r[2]); await snap('desk',2600)
            bx=lambda: ev("(()=>{const r=document.getElementById('dkv').getBoundingClientRect();return [r.left,r.top,r.width,r.height]})()")
            await g.click('[data-act=dkSt][data-k=cock]',force=True); await snap('st1',900); b0=await bx(); await g.mouse.move(b0[0]+b0[2]*.24,b0[1]+b0[3]*.15); await g.mouse.down(); await g.mouse.move(b0[0]+b0[2]*.7,b0[1]+b0[3]*.14,steps=6); await g.mouse.up(); await g.click('[data-k=more]',force=True); await g.click('[data-k=flip]',force=True); await snap('st2',900); await g.click('[data-k=done]',force=True); await g.click('[data-act=dkSt][data-k=logo]',force=True); await snap('st3',900); await g.click('[data-k=del]',force=True); await snap('st4',900)
            for i in range(5): await g.click('[data-k=s][data-d="1"]',force=True); await snap(f'pic{i}',1100)
            await g.click('[data-k=z][data-d="1"]',force=True); await snap('dc',1200)
            for k in ('cock','bear','squad'): await g.click(f'[data-act=dkSt][data-k={k}]',force=True); await g.wait_for_timeout(300); await g.click('[data-k=done]',force=True); await g.wait_for_timeout(300)
            await snap('dc2',900); print(await ev("JSON.stringify(window.__game.DK.st)")); await g.click('[data-k=z][data-d="1"]',force=True); await snap('x',1200); await g.click('[data-k=png]',force=True); await snap('done',3000); await g.click('[data-act=dkAgain]',force=True); await g.click('[data-act=dkBack]',force=True); await snap('back',1200)
        else:
            for j in J[1:]:
                z,s,B,w,k,i=(j.split('|') if '|' in j else j.split(',')); t=await ev("""async([z,s,B,w,k,i])=>{const G=window.__game;G.DK.i=G.S.pilots.findIndex(p=>p.token==i);if(z!=="x"&&0){}G.S.pilots=G.S.pilots.filter(p=>[1358,1189,1654].includes(p.token));G.DK.i=G.S.pilots.findIndex(p=>p.token==i);G.DK.s=['nft','logo','squad','film','fire','night'].indexOf(s);const t=performance.now(),r=await G.dkFile(G.dkMen(),{z,s,b:B,st:w[0]==='['?JSON.parse(w):w==='none'?[]:[{k:'logo',x:.14,y:.3,w:.5}],kind:k},()=>{});const u=new Uint8Array(await r.blob.arrayBuffer());let q='';for(let n=0;n<u.length;n+=32768)q+=String.fromCharCode(...u.subarray(n,n+32768));return [r.name,btoa(q),performance.now()-t]}""",[z,s,B,w,k,i]); d=base64.b64decode(t[1]); open(f'{O}/{t[0]}','wb').write(d); print(t[0],round(len(d)/1e6,2),'MB',round(t[2]/1000,1),'s',flush=True)
        print('errors',g.errs[:4]); await b.close()
asyncio.run(main())
