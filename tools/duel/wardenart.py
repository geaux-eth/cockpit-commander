# the Warden's Star for each place (warden0..7.webp without its propeller, wprop0..7.webp the propeller, which the page turns), and the coin that stands for points. Writes art/warden/*.webp
import sys,asyncio,base64,io,os; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
O='/home/claude/cockpit-commander/art/warden/'; os.makedirs(O,exist_ok=True)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000)
        async def flat(a,w,h,uw,cy): return Image.open(io.BytesIO(base64.b64decode((await g.evaluate('a=>flat(...a)',['wd',a,w,h,uw,cy])).split(',')[1]))).convert('RGBA')
        A=[]
        for i in range(8):
            x=await flat([i,'body'],1150,1300,4.6,.9); bb=x.getbbox(); q=await flat([i,'prop'],1000,1000,4.0,0); r=round(.92*250); q=q.crop((500-r,500-r,500+r,500+r))
            c=(575-bb[0],650+.9*250-bb[1]); x=x.crop(bb); k=420/x.height; f=(c[0]/x.width,c[1]/x.height,2*r/x.width); print(i,x.size,'centre',[round(v,4) for v in f],'alpha at edge',max(q.getchannel('A').crop((0,0,q.width,3)).getdata()))
            sz=lambda im,k:im.convert('RGBa').resize((round(im.width*k),round(im.height*k)),Image.LANCZOS).convert('RGBA')
            a,p2=sz(x,k),sz(q,k); a.save(O+f'warden{i}.webp',quality=92); p2.save(O+f'wprop{i}.webp',quality=92); z=a.copy(); p2r=p2.rotate(-22,3); z.alpha_composite(p2r,(round(f[0]*a.width-p2.width/2),round(f[1]*a.height-p2.height/2))); A.append(z)
        S=Image.new('RGB',(4*400+40,2*450+20),'#efdeb5')
        for i,x in enumerate(A): S.paste(x,(20+i%4*400+(400-x.width)//2,20+i//4*450),x)
        S.save('/tmp/w.jpg',quality=92); S.save('/home/claude/bd/stars.png'); await b.close()
asyncio.run(m())
