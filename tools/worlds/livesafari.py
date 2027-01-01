# the circling fight in Safari's engine. xvfb-run python3 livesafari.py <build>
import sys,time,functools,threading,http.server,base64
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=sys.argv[1])); threading.Thread(target=sv.serve_forever,daemon=True).start()
from selenium import webdriver; from selenium.webdriver.webkitgtk.options import Options; from selenium.webdriver.webkitgtk.service import Service
o=Options(); o.binary_location='/usr/lib/x86_64-linux-gnu/webkit2gtk-4.1/MiniBrowser'; o.add_argument('--automation'); d=webdriver.WebKitGTK(options=o,service=Service('/usr/bin/WebKitWebDriver')); d.set_script_timeout(200); d.get(f'http://127.0.0.1:{sv.server_port}/index.html')
for _ in range(400):
    if d.execute_script('return !!window.ready||!!document.querySelector("#load h1")'): break
    time.sleep(.5)
print(d.execute_script('return [!!window.ready,document.querySelector("#load").innerText,document.querySelector("#load").hidden]'))
r=d.execute_script("T.mode='test';T.hi=600;while(T.g.t<7)T.upd(1/60);T.draw();const gl=T.st.r.getContext();return [gl.getError(),T.st.c.toDataURL('image/jpeg',.9)]"); print('gl error',r[0]); open('/tmp/safari.jpg','wb').write(base64.b64decode(r[1].split(',')[1])); d.quit()
