# Renders the game's pictures from the 3D models: rocking power-ups, the pilots' gear, and the height maps that let the drawn planes roll. Writes art/models/.
import sys,asyncio,json,base64,http.server,threading,functools,os
import numpy as np, cv2
from playwright.async_api import async_playwright
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'../../art/models'); os.makedirs(OUT,exist_ok=True)
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=HERE)); threading.Thread(target=sv.serve_forever,daemon=True).start()
dec=lambda d:cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1)
def premul_small(a,w,h): f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(w,h),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); return np.clip(f,0,255).astype(np.uint8)
ITEMS={'P':'ammo','S':'armor','B':'bigbomb','H':'repair','F':'bell'}; GEAR=['armor','parachute','compass','case','toolbelt','vest','jacket']; N=12; C=112
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready')
        for k,i in ITEMS.items():
            fr=[premul_small(dec(await g.evaluate('a=>shotYaw(...a)',[i,-34+68*n/(N-1),0,448,448])),C,C) for n in range(N)]; cv2.imwrite(f'{OUT}/pu_{k}.webp',cv2.hconcat(fr),[cv2.IMWRITE_WEBP_QUALITY,88])
        for i in GEAR:
            a=dec(await g.evaluate('a=>shot(...a)',[i,None,None,900,700])); y,x=np.where(a[...,3]>8); a=a[y.min():y.max()+1,x.min():x.max()+1]; s=min(300/a.shape[1],150/a.shape[0]); cv2.imwrite(f'{OUT}/gear_{i}.webp',premul_small(a,round(a.shape[1]*s),round(a.shape[0]*s)),[cv2.IMWRITE_WEBP_QUALITY,90])
        R={}; n=64
        for k,i in {'fighter':'fighter','bomber':'bomber','heli':'helicopter','m1':'mushroom'}.items():
            d=await g.evaluate('a=>heightmap(...a)',[i,n]); h=np.array([np.nan if v is None else v for v in d['h']],float).reshape(n,n)
            while np.isnan(h).any():      # outside the model: carry the nearest edge outwards
                q=np.pad(h,1,constant_values=np.nan); s=np.stack([q[1:-1,:-2],q[1:-1,2:],q[:-2,1:-1],q[2:,1:-1]]); m=np.isnan(h)&~np.isnan(s).all(0); h[m]=np.nanmean(s[:,m],0)
            h=cv2.GaussianBlur(h.astype(np.float32),(3,3),.7)/d['w']; lo,hi=float(h.min()),float(h.max()); R[k]=dict(lo=round(lo,4),hi=round(hi,4),b=base64.b64encode(np.round((h-lo)/(hi-lo)*255).astype(np.uint8).tobytes()).decode()); print(k,round(d['w'],2),round(d['len'],2),round(lo,3),round(hi,3)); cv2.imwrite(f'/home/claude/w3/h_{k}.png',cv2.resize(((h-lo)/(hi-lo)*255).astype(np.uint8),(256,256)))
        json.dump(R,open(f'{OUT}/relief.json','w')); await b.close()
asyncio.run(main())
# the loose flying helmet from GEAUX's own Cock kit sheet
a=cv2.imread(os.path.join(HERE,'../../art/pilots/kit/cock1358_kit_v3.png'))[10:395,930:1290]; f=a.astype(int); cy=(f[...,0]>150)&(f[...,1]>150)&(f[...,2]<130); fl=np.zeros(cy.shape,np.uint8); al=np.where(cy,0,255).astype(np.uint8)
al=cv2.erode(al,np.ones((3,3),np.uint8)); n_,l,st,_=cv2.connectedComponentsWithStats(al); al=np.where(l==1+np.argmax(st[1:,4]),255,0).astype(np.uint8); al=cv2.GaussianBlur(al,(3,3),.8); a=np.dstack([a,al]); y,x=np.where(al>8); a=a[y.min():y.max()+1,x.min():x.max()+1]; s=150/a.shape[0]; cv2.imwrite(f'{OUT}/gear_helmet.webp',premul_small(a,round(a.shape[1]*s),150),[cv2.IMWRITE_WEBP_QUALITY,90])
