# livebots.py <build> <runs> : how the fight goes for a poor, a middling and a good pilot
import asyncio,sys; from playwright.async_api import async_playwright; from livetest import page,BOT,SK
async def m():
    async with async_playwright() as p:
        b,g=await page(p,sys.argv[1],390,844)
        for k in SK:
            w=0;L=[]
            for n in range(int(sys.argv[2])):
                sk=dict(SK[k],ph=n*1.7)
                r=await g.evaluate('([bot,sk])=>{const B=eval(bot);T.begin();T.mode="test";let f=0,o=0,n=0,hp1=0;while(T.g.t<240&&!T.g.end&&!T.g.p.hit){if(T.g.it>5)B(sk);T.upd(1/60);if(!f&&T.g.form===2){f=T.g.t;hp1=T.g.p.hp}o+=Math.abs(T.off())>.95;n++}return [T.g.end?1:0,T.g.t,f,hp1,T.g.p.hp,o/n,T.g.form]}',[BOT,sk]); w+=r[0]; L.append([round(x,1) for x in r])
            print('skill',k,w,'of',len(L),L)
        L=[]
        for n in range(6):
            r=await g.evaluate('(c)=>{T.begin();T.mode="test";while(T.g.t<240&&!T.g.end&&!T.g.p.hit){const p=T.g.p;if(T.g.it>5){p.tx=c;p.ty=(T.g.stomp>.35||T.g.ring&&!T.g.ring.hit)?55:38}T.upd(1/60)}return [T.g.end?1:0,T.g.t,T.g.p.hp,T.g.form]}',27 if n%2 else -27); L.append([round(x,1) for x in r])
        print('only circles',L); print(await g.evaluate('()=>{T.g.it=9;T.draw();let n=0;T.S.scene.traverse(o=>{if(o.isMesh&&o.visible)n+=o.geometry.attributes.position.count/3*(o.isInstancedMesh?o.count:1)});return [Math.round(n)]}'))
        await b.close()
asyncio.run(m())
