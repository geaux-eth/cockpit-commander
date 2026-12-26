import asyncio,http.server,threading,functools,base64,io,sys,os,json,subprocess
from playwright.async_api import async_playwright
from PIL import Image,ImageDraw,ImageFont
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory='/home/claude/nt3d/site')); threading.Thread(target=sv.serve_forever,daemon=True).start()
P=json.load(open('audit.json')); import csv,re; TR={r['id']:[r[k] for k in('Skin','Eyes','Mouth','Outfit','Accessory','Background')] for r in csv.DictReader(open('/home/claude/tokens.csv'))}; DT=json.load(open('donortab.json')); LIM={'Ghost':(-14,14),'Gnome':(-14,17),'Gecko':(-14,17)}; TRc={r['id']:r['Character'] for r in csv.DictReader(open('/home/claude/tokens.csv'))}; F_=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15)
async def m(chs,only=None,ver='',w=int(os.environ.get('W','800'))):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
        for ch in chs:
            g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',e)); await g.goto(f'http://127.0.0.1:{sv.server_port}/t.html'); await g.wait_for_function('window.ready')
            for k,(n,c,new) in enumerate(P[ch]):
                if only and n not in only: continue
                if k and k%8==0: await g.reload(); await g.wait_for_function('window.ready')
                f=f'site/p/{n}.webp'
                if not os.path.exists(f):
                    d=subprocess.run(['curl','-s','-m','30',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{n}.png'],capture_output=True).stdout; Image.open(io.BytesIO(d)).convert('RGB').resize((1024,1024),Image.LANCZOS).save(f,quality=95)
                dn=None; tr=TR[n]
                if re.search('McNibbles|Newsboy|Pilot|Hard Cap|Captain|Visor|Glasses (Red|Yellow)|Wolf Glasses',tr[4]): q=DT.get(ch,{}).get(tr[0],{}); dn=q.get(tr[1].replace(ch+' ','').strip()) or q.get('*')
                if dn:
                    df=f'site/p/{dn}.webp'
                    if not os.path.exists(df): d=subprocess.run(['curl','-s','-m','30',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{dn}.png'],capture_output=True).stdout; Image.open(io.BytesIO(d)).convert('RGB').resize((1024,1024),Image.LANCZOS).save(df,quality=95)
                S=Image.new('RGB',(2*w,w+20),'white')
                for j,y in enumerate(LIM.get(ch,(-14,20))):
                    u,ms=await g.evaluate(f"shot('p/{n}.webp',{y},0,'{ch}',{json.dumps(TR[n])},{json.dumps(f'p/{dn}.webp' if dn else None)})"); S.paste(Image.open(io.BytesIO(base64.b64decode(u.split(',')[1]))).convert('RGB').resize((w,w),Image.LANCZOS),(j*w,20))
                ImageDraw.Draw(S).text((3,1),f"#{n} "+', '.join(v.replace(ch+' ','') for _,v in new),fill='black',font=F_); S.save(f'audit/{ch}_{n}{ver}.png')
            await g.close(); print(ch,'done',flush=True)
        await b.close()
def sheets(ch,ver='',cols=3,per=15,only=None):
    L=[n for n,_,_ in P[ch] if not only or n in only]; out=[]
    for s in range(0,len(L),per):
        I=[Image.open(f'audit/{ch}_{n}{ver}.png') for n in L[s:s+per]]; W,H=I[0].size; S=Image.new('RGB',(W*cols,H*-(-len(I)//cols)),'white'); [S.paste(a,(i%cols*W,i//cols*H)) for i,a in enumerate(I)]; f=f'audit/sheet_{ch}{ver}_{s//per}.png'; S.save(f); out.append(f)
    print(out)
if __name__=='__main__':
    if sys.argv[1]=='pick':
        want=sys.argv[2].split(','); ALL={c:[[n,c,[]] for n in want if TRc[n]==c] for c in set(TRc[n] for n in want)}; P.update(ALL); asyncio.run(m(list(ALL),None,'_p')); I=[Image.open(f'audit/{TRc[n]}_{n}_p.png') for n in want]; W,H=I[0].size; cols=int(sys.argv[3]); S=Image.new('RGB',(W*cols,H*-(-len(I)//cols)),'white'); [S.paste(q,(i%cols*W,i//cols*H)) for i,q in enumerate(I)]; S.save('big.png')
    else: chs=sys.argv[1].split(','); asyncio.run(m(chs)); [sheets(c) for c in chs]
