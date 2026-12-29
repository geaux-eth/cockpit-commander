# a camera for the show page: runs the real game on its own slow clock, one video frame at a time, picture and sound together.
# The game's AudioContext is swapped for an OfflineAudioContext that waits for every frame, so what you hear is the game's own mix.
import asyncio,sys,base64,subprocess,os,re; sys.path.insert(0,'/home/claude/cockpit-commander/tests'); from play_lib import *
ROOT='/home/claude/cockpit-commander'
INIT="""(()=>{const RA=window.AudioContext,OA=window.OfflineAudioContext,SR=44100; window.__SECS=window.__SECS||70; window.__quiet=1;
 window.AudioContext=function(){const c=new OA(2,SR*window.__SECS,SR); const P=OA.prototype; c.__sus=t=>P.suspend.call(c,t); c.__res=()=>P.resume.call(c); Object.defineProperty(c,'state',{get:()=>'running'}); c.resume=()=>Promise.resolve(); c.suspend=()=>Promise.resolve(); c.close=()=>Promise.resolve(); return window.__ac=c}; window.webkitAudioContext=window.AudioContext;
 const st=AudioBufferSourceNode.prototype.start; AudioBufferSourceNode.prototype.start=function(...a){ if(window.__quiet&&!this.loop){return} return st.apply(this,a)};
 const os=OscillatorNode.prototype.start; OscillatorNode.prototype.start=function(...a){ if(window.__quiet)return; return os.apply(this,a)}; const op=OscillatorNode.prototype.stop; OscillatorNode.prototype.stop=function(...a){try{return op.apply(this,a)}catch(e){}}; const sp=AudioBufferSourceNode.prototype.stop; AudioBufferSourceNode.prototype.stop=function(...a){try{return sp.apply(this,a)}catch(e){}};
 // the clock: real until __hold(), then only __tick() moves it
 const pn=performance.now.bind(performance),ra=window.requestAnimationFrame.bind(window); let V=null,Q=[]; performance.now=()=>V===null?pn():V; window.requestAnimationFrame=f=>V===null?ra(t=>{V===null?f(t):Q.push(f)}):(Q.push(f),Q.length);
 window.__hold=()=>{V=pn()}; window.__tick=dt=>{V+=dt*1000; const q=Q; Q=[]; for(const f of q)f(V)};
 // sound: rendering stops at every frame and goes on when that frame is drawn
 let n=0; window.__roll=async()=>{const c=window.__ac; window.__quiet=0; const p=c.__sus(0); window.__buf=c.startRendering(); await p; n=0}; window.__next=async()=>{const c=window.__ac; n++; const p=c.__sus(n/30); c.__res(); await p};
 window.__cut=async()=>{const c=window.__ac; c.__res(); const b=await window.__buf, N=Math.min(b.length,Math.round(n/30*SR)), L=b.getChannelData(0),R=b.getChannelData(1),o=new Int16Array(N*2); let pk=0; for(let i=0;i<N;i++)pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i])); const k=pk>.97?.97/pk:1; for(let i=0;i<N;i++){o[i*2]=L[i]*k*32767;o[i*2+1]=R[i]*k*32767} const u=new Uint8Array(o.buffer); let s=''; for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode.apply(null,u.subarray(i,i+32768)); return [btoa(s),pk]};
})()"""
class Cam:
    """async with Cam(p, secs) as c: ... await c.roll(); await c.frames(n, js); await c.end(out)"""
    def __init__(s,p,lead='n1358',secs=70,three=False,q='',dpr=2): s.p,s.lead,s.secs,s.three,s.q,s.dpr=p,lead,secs,three,q,dpr
    async def __aenter__(s):
        port=serve(ROOT); s.b=await s.p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--autoplay-policy=no-user-gesture-required']); c=await s.b.new_context(viewport={'width':360,'height':640},device_scale_factor=s.dpr,has_touch=True); g=s.g=await c.new_page(); g.errs=[]; g.on('pageerror',lambda e:(g.errs.append(str(e)),print('ERR',str(e)[:300])))
        await g.add_init_script(f'window.__SECS={s.secs};'+INIT); 
        if s.dpr>2:   # the game draws at 2x at most; for a close-up the camera asks for more
            async def big(r): await r.fulfill(body=open(ROOT+'/test/index.html').read().replace('window.devicePixelRatio || 1, 2)','window.devicePixelRatio || 1, 4)'),content_type='text/html')
            await g.route('**/test/index.html*',big)
        await g.goto(f'http://127.0.0.1:{port}/test/index.html{s.q}'); await g.wait_for_function('window.__game&&window.__game.artReady',timeout=90000); await g.wait_for_timeout(900)
        if not s.q:
            await g.click('[data-act=titleGo]',force=True); await g.wait_for_timeout(1200)
            if await g.query_selector('[data-act=filmSkip]'): await g.click('[data-act=filmSkip]',force=True); await g.wait_for_timeout(2200)
            l=s.lead; await g.evaluate(f"window.__game.briefSel('{l}')"); await g.wait_for_timeout(1500); await g.click(f'[data-act=pickLeader][data-id={l}]',force=True); await g.fill('#sqn','Eastway'); await g.click('[data-act=confirmNames]',force=True); await g.wait_for_timeout(1000); await g.evaluate("window.__game.S.basics=true")
        else: await g.mouse.click(5,5)
        await g.wait_for_function("window.__game.LD.rest.ok",timeout=90000)
        if s.three: await g.evaluate("window.__game.hangar()"); await g.wait_for_function("window.__game.FL.st===2",timeout=90000)
        await g.wait_for_timeout(1500); return s
    async def __aexit__(s,*a): await s.b.close()
    async def roll(s,tmp='/tmp/show_v.mp4',crf=27):
        s.tmp=tmp; s.n=0; s.ff=subprocess.Popen(f'ffmpeg -v error -y -f image2pipe -c:v mjpeg -r 30 -i - -c:v libx264 -crf {crf} -preset slow -pix_fmt yuv420p {tmp}'.split(),stdin=subprocess.PIPE); await s.g.evaluate('__roll()')
    async def frames(s,n,js='__tick(1/60);__tick(1/60);1',shot="document.querySelector('canvas').toDataURL('image/jpeg',.94).slice(23)"):
        for _ in range(n):
            r=await s.g.evaluate(f"async()=>{{const k=(()=>{{{js.rsplit(';',1)[0]};return {js.rsplit(';',1)[1]}}})(); if(!k)return null; const u={shot}; await __next(); return u}}")
            if r is None: return False
            s.ff.stdin.write(base64.b64decode(r)); s.n+=1
        return True
    async def end(s,out,fade=.5):
        s.ff.stdin.close(); assert s.ff.wait()==0; b,pk=await s.g.evaluate('__cut()'); S=s.n/30; pcm=base64.b64decode(b); os.makedirs(os.path.dirname(out),exist_ok=True)
        subprocess.run(f'ffmpeg -v error -y -i {s.tmp} -f s16le -ar 44100 -ac 2 -i - -map 0:v -map 1:a -c:v copy -af loudnorm=I=-17:TP=-1.5,afade=t=in:d=0.15,afade=t=out:st={S-fade:.2f}:d={fade} -c:a aac -b:a 128k -shortest -movflags +faststart {out}'.split(),input=pcm,check=True); print(out,round(S,1),'s peak',round(pk,2),os.path.getsize(out)//1024,'KB',s.g.errs[:2],flush=True)
def bot(f,call):   # a test's own bot, flown by the game's clock instead of its own; it joins the flight that's already on
    t=open(f'{ROOT}/tests/{f}.py').read(); t=t[t.index("BOT='''")+7:t.index("'''\nasync def")]
    n=t.count('g.step(dt); return g.F===F'); assert n==1 and t.count(call)==1,(n,t.count(call)); return t.replace('window.requestAnimationFrame=()=>0;','').replace('g.step(dt); return g.F===F','return g.F===F').replace(call,'')
