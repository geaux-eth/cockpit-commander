# Does anything stay on the screen after a plane goes down? Shoots one down, then for 8 seconds draws each moment twice: as it is, and with every effect wiped.
# What differs is what's left behind. --prep adds the test hooks (wipe, still, lists) to a COPY of the build. Usage: residue.py <copy folder> chrome|webkit [picture.png]
import sys, json, base64, functools, threading, http.server, time, io
import numpy as np, cv2
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
SV=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=SV.serve_forever,daemon=True).start(); URL=f'http://127.0.0.1:{SV.server_port}/index.html'
from selenium import webdriver
if sys.argv[2]=='webkit':
    from selenium.webdriver.webkitgtk.options import Options; from selenium.webdriver.webkitgtk.service import Service
    o=Options(); o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; o.add_argument('--automation'); d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver'))
else:
    from playwright.sync_api import sync_playwright
    pw=sync_playwright().start(); br=pw.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=br.new_page(viewport={'width':390,'height':844},device_scale_factor=2)
    class D:
        def get(s,u): pg.goto(u)
        def execute_script(s,j): return pg.evaluate('()=>{'+j+'}')
        def quit(s): br.close(); pw.stop()
    d=D()
d.get(URL)
for _ in range(80):
    time.sleep(.5)
    if d.execute_script("return !!(window.__game&&window.__game.artReady)"): break
time.sleep(2); print(d.execute_script("return navigator.userAgent")[-60:])
d.execute_script("document.querySelector('[data-act=titleGo]').click()"); time.sleep(.5)
d.execute_script("const g=window.__game;g.briefSel('n44');document.querySelector('[data-act=pickLeader][data-id=n44]').click()"); time.sleep(.4)
d.execute_script("document.querySelector('#sqn').value='A';document.querySelector('[data-act=confirmNames]').click()"); time.sleep(.6)
d.execute_script("""window.requestAnimationFrame=()=>0;
window.__run=(type,mode,how)=>{const g=window.__game;let s=11;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};g.launch(0);const F=g.F;let e=null;if(type==='boss'){for(let i=0;i<60*156;i++){F.inv=.0001;F.x=24;F.y=545;F.fireT=9;g.eb.length=0;F.crew.forEach(c=>c.hp=c.max);for(const o of g.en)if(o.type!=='boss')o.dead=true;g.step(1/60)}}
 const quiet=()=>{F.inv=.0001;F.x=24;F.y=545;F.fireT=9;F.shield=0;g.eb.length=0;if(g.clearRadio)g.clearRadio()};
 for(let i=0;i<60*175&&!e;i++){quiet();for(const o of g.en)if(o.type!==type)o.dead=true;F.crew.forEach(c=>c.hp=c.max);g.step(1/60);e=g.en.find(o=>o.type===type&&!o.dead&&(type==='boss'?o.t>3.2:o.y>170&&o.y<330&&o.x>80&&o.x<280))}
 if(!e)return null;s=99;const at=[e.x,e.y];if(mode==='kill'){if(how==='slow'){let n=0;while(!e.dead&&n++<400){const h=e.hp;g.hurt(e,Math.max(1,e.maxhp/12),'cock');for(let j=0;j<4;j++){quiet();for(const o of g.en)if(o!==e)o.dead=true;g.step(1/60)}}}else g.hurt(e,99999,'cock')}else e.dead=true;
 const cv=document.querySelector('canvas'),z={i:0,stop:[18,45,75,110,150,240,360,480]};
 const snap=()=>{g.draw();const c=document.createElement('canvas');c.width=360;c.height=640;c.getContext('2d').drawImage(cv,0,0,360,640);return c.toDataURL('image/png').slice(22)};
 window.__next=()=>{const to=z.stop.shift();if(!to||(type==='boss'&&to>200))return null;for(;z.i<to;z.i++){quiet();for(const o of g.en)o.dead=true;g.step(1/60)}g.still();const L=g.lists();return {t:to/60,a:snap(),L}};
 window.__bare=()=>{g.wipe();return snap()};return {at}}""")
rows=[]
for ty in ('gun','bomber','boss'):
  for how in ('fast','slow'):
    row=[]; print(ty,how)
    for n in range(8):   # each look needs its own run, because wiping ends it
        k=d.execute_script(f"return window.__run('{ty}','kill','{how}')")
        if not k: print('  not reached'); break
        r=None
        for _ in range(n+1): r=d.execute_script("return window.__next()")
        if not r: break
        im=lambda b:cv2.imdecode(np.frombuffer(base64.b64decode(b),np.uint8),1); A=im(r['a']); B=im(d.execute_script("return window.__bare()"))
        df=cv2.absdiff(A,B).max(2); m=(df>6).astype(np.uint8); q,l,st,_=cv2.connectedComponentsWithStats(cv2.dilate(m,np.ones((7,7),np.uint8)))
        print('  %.1fs'%r['t'],{x:v for x,v in r['L'].items() if v},[tuple(int(v) for v in z[:4]) for z in st[1:]][:8]); row.append(np.vstack([A,np.repeat(np.clip(df.astype(int)*5,0,255).astype(np.uint8)[...,None],3,2)]))
    row+=[np.zeros((1280,360,3),np.uint8)]*(8-len(row)); rows.append(np.hstack(row))
if len(sys.argv)>3: cv2.imwrite(sys.argv[3],cv2.resize(np.vstack(rows),None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA))
d.quit()
