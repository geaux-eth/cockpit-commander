# the raid's and the theft's things, seen from straight above -> art/base, and the clans' bombers and helicopters without their rotors
import sys; W=sys.argv[1:]; sys.argv=['x']
from ex import *; import json
O='/home/claude/cockpit-commander/art/base/'
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/base.html'); await g.wait_for_function('window.ready',timeout=30000)
        async def pic(id,a,uw,w,mode=0): 
            d,c=await g.evaluate('a=>shot(...a)',[id,a,w*2,w*2,uw,mode]); return Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'),c
        INFO={}
        async def out(n,id,a,uw,w,mode=0,crop=True):
            x,c=await pic(id,a,uw,w,mode); 
            if crop: x=x.crop(x.getbbox())
            x=x.convert('RGBa').resize((round(x.width/2),round(x.height/2)),Image.LANCZOS).convert('RGBA'); x.save(O+n+'.webp',quality=90); INFO[n]=[x.width,x.height,round(uw/w,5),c]
        for i in range(6): await out(f'hangar{i}','hangar',i,7,260); await out(f'tank{i}','tank',i,5,190); await out(f'dump{i}','dump',i,5,170)
        await out('lbase','lightbase',0,4,130); await out('lamp','lamp',0,4,130)
        for i in range(6): await out(f'bo{i}','bo',i,9,340,0,False); await out(f'he{i}','he',i,8.8,363,1,False); await out(f'rot{i}','he',i,6,260,4,False)
        json.dump(INFO,open('/home/claude/r4/base.json','w')); print({k:v for k,v in INFO.items() if k[:2] in('he','ro')}); await b.close()
    fs=[f'hangar{i}' for i in range(6)]+[f'tank{i}' for i in range(6)]+[f'dump{i}' for i in range(6)]+[f'he{i}' for i in range(6)]+[f'rot{i}' for i in range(6)]+[f'bo{i}' for i in range(6)]+['lbase','lamp']; S=Image.new('RGB',(6*340,7*340),'#93a33e')
    for i,f in enumerate(fs): x=Image.open(O+f+'.webp'); S.paste(x,((i%6)*340,(i//6)*340),x)
    S.save('/home/claude/r4/base.png')
asyncio.run(m())
