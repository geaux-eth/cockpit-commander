# Films a real fight with a bigger plane (your guns firing until it goes down) in WebKit, close up. Usage: fight_look.py <copy folder with hooks> out.png
import sys, base64, functools, threading, http.server, time, numpy as np, cv2
from selenium import webdriver; from selenium.webdriver.webkitgtk.options import Options; from selenium.webdriver.webkitgtk.service import Service
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
SV=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=SV.serve_forever,daemon=True).start()
o=Options(); o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; o.add_argument('--automation'); d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver'))
d.get(f'http://127.0.0.1:{SV.server_port}/index.html')
for _ in range(80):
    time.sleep(.5)
    if d.execute_script("return !!(window.__game&&window.__game.artReady)"): break
time.sleep(2); d.execute_script("document.querySelector('[data-act=titleGo]').click()"); time.sleep(.5)
d.execute_script("const g=window.__game;g.briefSel('n44');document.querySelector('[data-act=pickLeader][data-id=n44]').click()"); time.sleep(.4)
d.execute_script("document.querySelector('#sqn').value='A';document.querySelector('[data-act=confirmNames]').click()"); time.sleep(.6)
rows=[]
for ty in ('gun','bomber'):
    r=d.execute_script("""window.requestAnimationFrame=()=>0;const ty='"""+ty+"""',g=window.__game;let s=21;Math.random=()=>{s=(s*16807)%2147483647;return s/2147483647};g.launch(0);const F=g.F,cv=document.querySelector('canvas'),k=cv.width/360,out=[];let e=null;
      const q=()=>{F.inv=.0001;F.crew.forEach(c=>c.hp=c.max);g.eb.length=0};
      for(let i=0;i<60*140&&!e;i++){q();F.x=24;F.y=545;F.fireT=9;for(const o of g.en)if(o.type!==ty)o.dead=true;g.step(1/60);e=g.en.find(o=>o.type===ty&&!o.dead&&o.y>120&&o.x>90&&o.x<270)}
      if(!e)return out;let cx=e.x,cy=e.y,after=0,n=0;const shot=()=>{g.draw();const c=document.createElement('canvas');c.width=c.height=300;c.getContext('2d').drawImage(cv,(cx-90)*k,(cy-90)*k,180*k,180*k,0,0,300,300);out.push(c.toDataURL('image/jpeg',.93).slice(23))};
      while(after<110&&n++<1500){q();if(!e.dead){cx=e.x;cy=e.y;F.x=e.x;F.y=Math.min(545,e.y+190)}else{after++;cy+=.7;F.x=24;F.fireT=9}for(const o of g.en)if(o!==e)o.dead=true;g.step(1/60);if((!e.dead&&n%40===5&&out.length<3)||(e.dead&&[2,8,14,20,27,34,42,52,64,78,104].includes(after)))shot()}return out""")
    im=[cv2.resize(cv2.imdecode(np.frombuffer(base64.b64decode(b),np.uint8),1),(214,214),interpolation=cv2.INTER_AREA) for b in r]; print(ty,len(im)); im+=[im[0]*0]*(14-len(im)); rows+=[np.hstack(im[:7]),np.hstack(im[7:14])]
cv2.imwrite(sys.argv[2],np.vstack(rows)); d.quit()
