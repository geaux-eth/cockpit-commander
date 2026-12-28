# contact sheet of models: sheetm.py out.png id:yaw:pitch ...
import sys; sys.argv,A=[sys.argv[0]],sys.argv[1:]
from ex import *
async def main2(out,ids,cw=420,ch=340,cols=6):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000); W=Image.new('RGB',(cols*cw,((len(ids)+cols-1)//cols)*ch),'#c9d6cf')
        for i,q in enumerate(ids):
            k,y,pt=q.split(':'); d=await g.evaluate('a=>shot(...a)',[k,float(y),float(pt),cw*2,ch*2]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize((cw,ch),3); W.paste(x,((i%cols)*cw,(i//cols)*ch),x)
        W.save(out); await b.close()
asyncio.run(main2(A[0],A[1:]))
