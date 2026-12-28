# the squadron's aircraft at any upgrade: look_up.py out.png yaw:pitch fighter:0,0,0 fighter:1,1,1 ...   (armor, engine, guns)
import sys,asyncio,base64,io,shutil; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
async def m():
    y,p_=sys.argv[2].split(':'); L=sys.argv[3:]
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda e:print('LOG',e.text[:200]) if e.type in('error','warning') and 'stall' not in e.text and '404' not in e.text else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000); W=Image.new('RGB',(3*640,((len(L)+2)//3)*460),'#c9d6cf')
        for i,a in enumerate(L):
            k,u=a.split(':'); u=[int(v) for v in u.split(',')]; d=await g.evaluate('a=>shotU(...a)',[k,dict(armor=u[0],engine=u[1],guns=u[2]),float(y),float(p_),1280,920]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize((640,460),3); W.paste(x,((i%3)*640,(i//3)*460),x)
        W.save(sys.argv[1]); await b.close()
asyncio.run(m())
