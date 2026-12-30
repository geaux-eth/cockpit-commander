# every picture of the Viking aircraft again, without the dragon heads (GEAUX, Dec 30, 4:52 pm: "B"), then into master.html in place of the old ones
import sys,asyncio,base64,io,os,subprocess,cv2,numpy as np; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
R='/home/claude/cockpit-commander/'; O=R+'art/duel/'; N=48
def small(d,w,h): a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),-1).astype(np.float32); a[...,:3]*=a[...,3:]/255; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:]/255,1e-3); return Image.fromarray(cv2.cvtColor(np.clip(a,0,255).astype(np.uint8),cv2.COLOR_BGRA2RGBA))
def trim(F): b=[f.getbbox() for f in F]; x=(min(q[0] for q in b),min(q[1] for q in b),max(q[2] for q in b),max(q[3] for q in b)); return [f.crop(x) for f in F]
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        for n,k,y,pt,w,q in (('ace2','ace',-38,24,420,88),('top2','ace',180,89.9,260,88),('bomber2','bo',-38,24,420,90),('heli2','he',-38,20,420,90),('topB2','bo',180,89.9,300,90),('topR2','he',180,89.9,300,90)):
            x=Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>extra(...a)',[k,2,y,pt,900,900])).split(',')[1]))).convert('RGBA'); x=x.crop(x.getbbox()); r=w/x.width; x=x.convert('RGBa').resize((w,round(x.height*r)),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=q); print(n,x.size)
        for n,st,W,H,q in (('fly2','ace',420,340,70),('flyF2','fi',400,324,66),('flyB2','bo',400,324,66),('flyR2','he',400,324,66)):
            F=trim([small(await g.evaluate('a=>fly(...a)',[2,i,N,840,680,st]),W,H) for i in range(N)]); F[0].save(O+n+'.webp',save_all=True,append_images=F[1:],duration=42,loop=0,quality=q,method=4); print(n,F[0].size)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/base.html'); await g.wait_for_function('window.ready',timeout=30000)
        for n,id,uw,w,mode in (('bo2','bo',9,340,0),('he2','he',8.8,363,1)):
            d,c=await g.evaluate('a=>shot(...a)',[id,2,w*2,w*2,uw,mode]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); x=x.convert('RGBa').resize((round(x.width/2),round(x.height/2)),Image.LANCZOS).convert('RGBA'); x.save(R+f'art/base/{n}.webp',quality=90); print(n,x.size,c)
        await b.close()
asyncio.run(m())
s=open(R+'master.html').read()
for f in ['art/duel/'+n for n in 'ace2 top2 bomber2 heli2 topB2 topR2 fly2 flyF2 flyB2 flyR2'.split()]+['art/base/bo2','art/base/he2']:
    f+='.webp'; old=base64.b64encode(subprocess.run(['git','-C',R,'show','HEAD:'+f],capture_output=True).stdout).decode(); n=s.count(old); s=s.replace(old,base64.b64encode(open(R+f,'rb').read()).decode()); print(f,'in the game',n,'times')
open(R+'master.html','w').write(s)
