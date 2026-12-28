# the other clans' trophies for the peg rack -> art/office/trophies/hat_<clan>.webp. Drawn in 3D, then faded into the office's own palette with a little paper grain
import sys,asyncio,base64,io,shutil,cv2,numpy as np; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
shutil.copy(__file__.replace('.py','.html'),'/home/claude/w3/hats.html'); O='/home/claude/cockpit-commander/art/office/trophies/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500])); await g.goto(f'http://127.0.0.1:{sv.server_port}/hats.html'); await g.wait_for_function('window.ready',timeout=30000); R=[]
        for n in ('forest','viking','steam','light','dark'):
            d=await g.evaluate('a=>shot(...a)',[n,1080,1350]); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1).astype(np.float32); al=a[...,3:]/255; c=a[...,:3]; gr=c.mean(2,keepdims=True); c=gr+(c-gr)*.86; c=c*np.array([.88,.97,1.0]); rng=np.random.default_rng(2); q=cv2.GaussianBlur(rng.normal(0,1,c.shape[:2]).astype(np.float32),(0,0),1.6)*9+cv2.GaussianBlur(rng.normal(0,1,c.shape[:2]).astype(np.float32),(0,0),26)*150; c=np.clip(c+q[...,None]*(c.mean(2,keepdims=True)>50),0,255)
            im=Image.fromarray(np.dstack([c[...,::-1],a[...,3]]).astype(np.uint8),'RGBA'); im=im.crop(im.getbbox()); im=im.convert('RGBa').resize((round(im.width*480/im.height),480),Image.LANCZOS).convert('RGBA'); im.save(O+f'hat_{n}.webp',quality=92); R.append(im); print(n,im.size)
        await b.close(); S=Image.new('RGBA',(2210,500),'#c9a878'); x=10
        for im in [Image.open(O+'cap_mushroom.png').convert('RGBA')]+R: im=im.resize((round(im.width*470/im.height),470),3); S.alpha_composite(im,(x,12)); x+=im.width+18
        S.convert('RGB').save('/home/claude/r8/hats.png')
asyncio.run(m())
