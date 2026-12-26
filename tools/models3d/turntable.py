# Each squadron aircraft turning in a full circle, for the Briefing Room (GEAUX, Dec 26: "the whole plane spins around in a circle"). Writes art/models/turn_<type>.mp4
import sys,asyncio,base64,http.server,threading,functools,os,subprocess,numpy as np,cv2
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'../../art/models')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=HERE)); threading.Thread(target=sv.serve_forever,daemon=True).start()
N=120; W,H=560,308; BG=np.array([0x8f,0xb9,0xcd],np.float32); only=sys.argv[1:] or None
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready')
        for k,i in {'cock':'fighter','bear':'bomber','rac':'helicopter'}.items():
            if only and k not in only: continue
            ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','23','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',f'{OUT}/turn_{k}.mp4'],stdin=subprocess.PIPE)
            for n in range(N):
                await g.evaluate('n=>window.spinTo&&spinTo(n)',n*37.5)
                a=cv2.imdecode(np.frombuffer(base64.b64decode((await g.evaluate('a=>shot(...a)',[i,-38+360*n/N,16,W*2,H*2,1])).split(',')[1]),np.uint8),-1).astype(np.float32); al=a[...,3:]/255
                f=cv2.resize(np.clip(a[...,:3]*al+BG*(1-al),0,255).astype(np.uint8),(W,H),interpolation=cv2.INTER_AREA); ff.stdin.write(f.tobytes())
                if n%30==0: cv2.imwrite(f'/home/claude/fb/tt_{k}_{n//30}.png',f)
            ff.stdin.close(); ff.wait(); print(k,os.path.getsize(f'{OUT}/turn_{k}.mp4')//1024,'KB',flush=True)
        await b.close()
asyncio.run(main())
