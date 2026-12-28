# Ground Crew's things -> art/crew/<name>.webp, each with how many game units one model unit is in SIZE
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image; import asyncio,base64,io,json
O='/home/claude/cockpit-commander/art/crew/'
J=[('track',28.571,800,{}),('car',4.6,200,{}),('ammo',6.2,260,{}),('pit',6.2,260,{}),('top',6.6,280,{}),('pit2',4.4,190,{}),('top2',4.6,190,{}),('tent',6.2,240,{}),('crates',5,200,{}),('radio',6,220,{}),('fuel',5,200,{}),('bags',4.4,190,{}),('balloon',5.6,200,{}),('bags2',4.2,190,{'id':'bags','yaw':20,'pitch':34,'cy':.4}),('balloon2',5.2,190,{'id':'balloonS','yaw':74,'pitch':9,'cy':.4}),('flag',4.4,220,{'yaw':-10,'pitch':5,'cy':1.3,'ph':.15,'dx':-1.3}),*[(f'cflag{i}',4.4,220,{'id':'cflag','yaw':-10,'pitch':5,'cy':1.3,'ph':.15,'dx':-1.3,'k':i}) for i in range(6)],('supply',2.6,150,{'yaw':28,'pitch':26,'cy':.55})]
import shutil; shutil.copy(__file__.replace('crew.py','crew.html'),'/home/claude/w3/crew.html')
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/crew.html'); await g.wait_for_function('window.ready',timeout=30000); I={}
        for n,uw,w,o in J:
            if len(sys.argv)>1 and n not in sys.argv[1:]: continue
            d=await g.evaluate('a=>shot(...a)',[o.get('id',n),w*2,(w*2 if n!='track' else 160),uw,o]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); 
            if n not in('pit','top','pit2','top2','car','ammo','track'): x=x.crop(x.getbbox())
            x=x.convert('RGBa').resize((round(x.width/2),round(x.height/2)),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=92); I[n]=x.size
        F=[]
        for i in range(0 if len(sys.argv)>1 else 20):
            d=await g.evaluate('a=>shot(...a)',['flag',1000,1000,4.4,{'yaw':-10,'pitch':5,'cy':1.3,'ph':i/20,'dx':-1.3}]); F.append(Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'))
        if not F: print(I); await b.close(); return
        bb=[f.getbbox() for f in F]; bx=(min(q[0] for q in bb),min(q[1] for q in bb),max(q[2] for q in bb),max(q[3] for q in bb)); F=[f.crop(bx).convert('RGBa').resize((400,round(400*(bx[3]-bx[1])/(bx[2]-bx[0]))),Image.LANCZOS).convert('RGBA') for f in F]; F[0].save(O+'flagWave.webp',save_all=True,append_images=F[1:],duration=55,loop=0,quality=80,method=4); print('wave',F[0].size)
        a=Image.open(O+'pit2.webp').convert('RGBA'); t=Image.open(O+'top2.webp').convert('RGBA'); k=a.width/4.4/(t.width/4.6); t=t.resize((round(t.width*k),)*2,3).rotate(-24,3); q=Image.new('RGBA',(max(a.width,t.width),)*2); q.alpha_composite(a,((q.width-a.width)//2,)*2); q.alpha_composite(t,((q.width-t.width)//2,)*2); q.crop(q.getbbox()).save(O+'gun2.webp',quality=92)
        print(I); await b.close()
    fs=[j[0] for j in J]+['gun2']; S=Image.new('RGB',(4*300,4*300),'#a99a6c')
    for i,f in enumerate(fs): x=Image.open(O+f+'.webp').convert('RGBA'); S.paste(x,((i%4)*300+150-x.width//2,(i//4)*300+150-x.height//2),x)
    S.save('/home/claude/r7/crew.png')
asyncio.run(m())
