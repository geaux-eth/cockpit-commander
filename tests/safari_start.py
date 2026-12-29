# the loading, the movie and Skip in Safari's engine. xvfb-run python3 safari_start.py <build>  (env as in CLAUDE.md)
import sys,time,functools,threading,http.server
sys.path.insert(0,__file__.rsplit('/',1)[0]); src=open(__file__.rsplit('/',1)[0]+'/net_start.py').read(); D=sys.argv[1]; sys.argv0=sys.argv[1:]; sys.argv=['x',D]; import re; exec(src[:src.index('WATCH=')])
from selenium import webdriver; from selenium.webdriver.webkitgtk.options import Options; from selenium.webdriver.webkitgtk.service import Service
o=Options(); o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; o.add_argument('--automation'); d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver')); u=f'http://127.0.0.1:{sv.server_port}/index.html'
if 'mute' in sys.argv0: d.get(u+'?x'); d.execute_script("localStorage.setItem('sl-mute','1')")   # this machine has no speakers, and its Safari engine gives up on a video with sound
t=time.time(); d.get(u); d.execute_script("window.__e=[];addEventListener('error',e=>__e.push(e.message));addEventListener('unhandledrejection',e=>__e.push('rej '+e.reason))")
for _ in range(240):
    if d.execute_script("return !!document.querySelector('[data-act=titleGo]')"): break
    time.sleep(.25)
print('start button',round(time.time()-t,1),'s',d.execute_script("return [__game.LD.film.ok,__game.LD.film.got,__e,!!document.getElementById('boot')]"))
d.find_element('css selector','[data-act=titleGo]').click(); time.sleep(1.5); print('at 1.5 s',d.execute_script("const v=document.querySelector('#film video');return [!!v,v&&v.currentTime,v&&v.muted,v&&v.error&&(v.error.code+' '+v.error.message)]")); time.sleep(5)
print('movie',d.execute_script("const v=document.querySelector('#film video');return [!!v,v&&v.currentTime,v&&v.readyState,v&&v.error&&v.error.code,document.body.innerText.slice(0,60),__e]"))
for _ in range(120):
    if d.execute_script("const k=document.querySelector('[data-act=filmSkip]');return !k||!k.hidden"): break
    time.sleep(.25)
d.execute_script("const k=document.querySelector('[data-act=filmSkip]');k&&k.click()"); time.sleep(3); print('after skip',d.execute_script("return [__game.artReady,!!document.querySelector('.dlg'),__e]")); d.quit()
