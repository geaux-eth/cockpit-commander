# small pictures for the pages: the medal, and the two on a pilot's file (his own aircraft = missions flown; a Gnome plane going down = shot down). Writes art/models/ic_*.webp
import sys,asyncio,base64,io; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image,ImageDraw
O='/home/claude/cockpit-commander/art/models/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        async def pic(i,y,pt,w=900,h=700):
            x=Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>shot(...a)',[i,y,pt,w,h])).split(',')[1]))).convert('RGBA'); return x.crop(x.getbbox())
        def out(x,h,n): x=x.convert('RGBa').resize((round(x.width*h/x.height),h),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=90); print(n,x.size); return x
        L=[out(await pic('medal',-16,6,700,900),200,'ic_medal')]
        for k,i in(('cock','fighter'),('bear','bomber'),('rac','helicopter')): L.append(out(await pic(i,-34,30),150,'ic_fly_'+k))
        x=await pic('mushroom',-52,34); x=x.rotate(24,Image.BICUBIC,expand=True); x=x.crop(x.getbbox()); W=Image.new('RGBA',(x.width+150,x.height+260),(0,0,0,0)); d=ImageDraw.Draw(W)
        for (cx,cy,r),c in(((x.width*.80,70,58),'#6f6862'),((x.width*.90,150,46),'#857d75'),((x.width*.70,170,64),'#5d5752'),((x.width*.62,262,56),'#4e4945')): d.ellipse([cx-r-9,cy-r-9,cx+r+9,cy+r+9],fill='#181310'); 
        for (cx,cy,r),c in(((x.width*.80,70,58),'#8a827a'),((x.width*.90,150,46),'#9a928a'),((x.width*.70,170,64),'#6f6862'),((x.width*.62,262,56),'#5a544f')): d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
        W.alpha_composite(x,(0,230)); L.append(out(W.crop(W.getbbox()),170,'ic_down'))
        S=Image.new('RGB',(1300,230),'#f0dfb6'); q=10
        for x in L: S.paste(x,(q,10),x); q+=x.width+20
        S.save('/tmp/s.jpg'); await b.close()
asyncio.run(m())
