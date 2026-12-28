# the raid and the theft in Safari's engine
import http.server,threading,functools,time
from selenium import webdriver
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/cockpit-commander')); threading.Thread(target=sv.serve_forever,daemon=True).start()
from selenium.webdriver.webkitgtk.options import Options
o=Options(); o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; o.add_argument('--automation')
d=webdriver.WebKitGTK(options=o); d.set_window_size(420,860); d.set_script_timeout(60); d.get(f'http://127.0.0.1:{sv.server_port}/test/index.html?job=raid')
for i in range(30):
    time.sleep(2); r=d.execute_script("return window.__game?[__game.FL.st,__game.FL.ok,__game.FL.k||'']:0"); 
    if r and r[0]==2 and r[2]: break
print('safari 3D',r)
print(d.execute_script("""window.requestAnimationFrame=()=>0;const G=__game;G.job('raid',2);const J=G.F.job;J.how=0;const t=performance.now();for(let i=0;i<60*6;i++){G.F.crew[0].hp=15;G.step(1/60)}const t1=performance.now();for(let i=0;i<20;i++)G.draw();return [J.t,(t1-t)/360,(performance.now()-t1)/20]"""));d.save_screenshot('/tmp/sf1.png')
print(d.execute_script("""const G=__game;G.job('theft',4);const J=G.F.job;J.how=0;for(let i=0;i<60*14;i++){G.F.crew[0].hp=13;G.F.x=279;G.F.y=J.py>150?J.py-72:440;if(J.st==='in'&&J.v<4&&!J.rope&&J.py>400)G.jobTap();G.step(1/60)}G.draw();return [J.st,J.prog]"""));d.save_screenshot('/tmp/sf2.png');d.quit()
