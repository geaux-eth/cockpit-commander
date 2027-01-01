# livetest.py <build> <out.jpg> <w>x<h> <skill> <times,comma>  : plays the fight with a simple pilot and takes pictures at those seconds
import asyncio,sys,http.server,threading,functools,base64,cv2,numpy as np; from playwright.async_api import async_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
BOT='''(sk)=>{const g=T.g,p=g.p,c=T.ppos();let bx=0,by=0;const s=Math.sin(p.a),k=Math.cos(p.a);
 // where the next rounds will pass, and a step away from them
 for(const r of g.red){const dx=r.p.x-c.x,dz=r.p.z-c.z,lx=dx*k-dz*s,lz=dx*s+dz*k,vz=r.v.x*s+r.v.z*k,vx=r.v.x*k-r.v.z*s;const tt=-lz/vz;if(tt<0||tt>sk.look)continue;const X=lx+(vx)*tt,Y=r.p.y-c.y+r.v.y*tt,R=r.big?20:9;if(Math.abs(X)<R&&Math.abs(Y)<R*.7){bx-=Math.sign(X||1)*(R-Math.abs(X));by-=Math.sign(Y||1)*(R*.7-Math.abs(Y))}}
 const go=Math.sin(g.t*.23+sk.ph)>-.2?1:-1;let tx=(Math.abs(bx)>1?Math.sign(bx)*22:go*18),ty=(Math.abs(by)>1?p.y+Math.sign(by)*16:38);if(g.stomp&&g.t>sk.react||g.ring&&!g.ring.hit)ty=Math.max(ty,sk.stomp?52:ty);if(Math.random()<sk.miss){tx=p.tx;ty=p.ty}p.tx=Math.max(-27,Math.min(27,tx));p.ty=Math.max(12,Math.min(72,ty))}'''
async def page(p,d,w,h,ang='swiftshader'):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=d)); threading.Thread(target=s.serve_forever,daemon=True).start()
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']); g=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2); g.set_default_timeout(300000)
    g.on('pageerror',lambda e:print('ERR',str(e)[:700])); g.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and 'Multiple inst' not in m.text and 'favicon' not in m.text else None)
    await g.goto(f'http://127.0.0.1:{s.server_port}/index.html'); await g.wait_for_function('window.ready',timeout=200000); return b,g
SK={0:dict(look=.25,miss=.9,stomp=0,ph=0,react=0),1:dict(look=.45,miss=.75,stomp=1,ph=1,react=0),2:dict(look=.8,miss=.2,stomp=1,ph=2,react=0)}
async def main():
    async with async_playwright() as p:
        w,h=map(int,sys.argv[3].split('x')); b,g=await page(p,sys.argv[1],w,h); R=[]
        await g.screenshot(path='/tmp/live_go.png'); await g.evaluate("T.mode='test';document.querySelector('#go').hidden=true;document.querySelector('#hud').hidden=false;T.hi=%d"%(h*2))
        sk=dict(SK[int(sys.argv[4])]); last=0
        for t in map(float,sys.argv[5].split(',')):
            r=await g.evaluate('([bot,sk,t])=>{const B=eval(bot);while(T.g.t<t&&!T.g.end&&!T.g.p.hit){if(T.g.it>5)B(sk);T.upd(1/60)}if(T.g.end)while(T.g.t<t)T.upd(1/60);T.draw();return [T.g.t,T.g.form,T.g.hp,T.g.p.hp,T.off(),T.st.w,T.st.h,T.st.c.toDataURL("image/jpeg",.92)]}',[BOT,sk,t])
            print([round(x,2) for x in r[:7]]); R.append(cv2.imdecode(np.frombuffer(base64.b64decode(r[7].split(',')[1]),np.uint8),1))
        await b.close(); H=900; R=[cv2.resize(x,(int(x.shape[1]*H/x.shape[0]),H),interpolation=cv2.INTER_AREA) for x in R]; cv2.imwrite(sys.argv[2],np.hstack(R))
if __name__=='__main__': asyncio.run(main())
