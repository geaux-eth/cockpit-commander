# look.py Kind [id] : the model at the sheet's five angles, over the sheet's own five drawings, plus the picture's angle against the picture
import sys,asyncio,http.server,threading,functools,base64,io,json,os,subprocess
from playwright.async_api import async_playwright
from PIL import Image
sys.path.insert(0,'/home/claude/full'); os.chdir('/home/claude/full')
from rule import V,A,B,R,axis
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/full')); threading.Thread(target=sv.serve_forever,daemon=True).start()
def get(n):
    f=f'p/{n}.png'
    if not os.path.exists(f): open(f,'wb').write(subprocess.run(['curl','-s','-m','40',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{n}.png'],capture_output=True).stdout)
    return f
async def run(jobs,w):
    out=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:600])); g.on('console',lambda e:print('LOG',e.text[:700]) if e.type in('error','warning') and 'GPU stall' not in e.text and 'favicon' not in e.text and '404' not in e.text else None)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready',timeout=20000)
        for j in jobs: out.append([Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB') for u in await g.evaluate('a=>shot(...a)',[j['k'],j['art'],j.get('bare'),j['yaws'],w,j.get('extra',''),j.get('tr')])])
        await b.close()
    return out
if __name__=='__main__':
    k=sys.argv[1]; n=sys.argv[2] if len(sys.argv)>2 else B[k]; th=float(sys.argv[3]) if len(sys.argv)>3 else 45; w=420
    I=asyncio.run(run([dict(k=k,art=get(n),bare=get(sys.argv[4]) if len(sys.argv)>4 else None,extra=json.dumps(sys.argv[5]) if len(sys.argv)>5 else '',yaws=[th,0,90,180-th,180])],w))[0]; S=Image.new('RGB',(w*6,w*2),'white'); art=Image.open(get(n)).convert('RGB').resize((w,w),Image.LANCZOS)
    for i,im in enumerate([I[1],I[0],I[2],I[3],I[4]]): S.paste(im,(i*w,0))
    S.paste(art,(5*w,0)); S.paste(Image.blend(art,I[0],.5),(5*w,w)); a=Image.open(R+k+'.png').convert('RGB'); s=A[k]['s']; f=w/1024
    for j in range(5):
        x,y,ww,h=V[k][j]; X0=x+ww/2-512/s if j!=1 else V[k][1][0]-3-A[k]['ox']/s; Y0=V[k][1][1]-3-A[k]['oy']/s; S.paste(a.transform((w,w),Image.AFFINE,(1/f/s,0,X0,0,1/f/s,Y0),Image.BICUBIC),(j*w,w))
    S.save('v.png')
