import sys,asyncio,base64,io,json; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
async def main(jobs,out,cols,cw,ch):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400])); g.on('console',lambda e:print('LOG',e.text[:300]) if e.type=='error' and '404' not in e.text else 0)
        await g.goto(f'http://127.0.0.1:{sv.server_port}/tu.html'); await g.wait_for_function('window.ready',timeout=30000); W=Image.new('RGB',(cols*cw,((len(jobs)+cols-1)//cols)*ch),'#c9d6cf')
        for i,(k,a,y,pt) in enumerate(jobs):
            d=await g.evaluate('a=>extra(...a)',[k,a,y,pt,cw*2,ch*2]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA').resize((cw,ch),3); W.paste(x,((i%cols)*cw,(i//cols)*ch),x)
        W.save(out); await b.close()
if __name__=='__main__': J=json.loads(sys.argv[2]); asyncio.run(main(J,sys.argv[1],*map(int,sys.argv[3:6])))
