import re,asyncio
from playwright.async_api import async_playwright
s=open('/home/claude/cockpit-commander/master.html').read(); FF=''.join(re.findall(r"@font-face\s*\{[^}]*\}",s)); D='file:///home/claude/cockpit-commander/art/duel/'
CSS=FF+'''*{box-sizing:border-box;margin:0}body{background:#efe2c4;color:#2b1a10;font-family:Body;padding:34px}h1{font:400 54px/1 Typed;text-align:center;margin:8px 0 26px}.g{display:grid;gap:24px}.g img.p{width:100%;border:7px solid #2b1a10;border-radius:14px;display:block}h2{font:400 42px/1.05 Typed;margin:18px 0 8px}p{font-size:29px;line-height:1.28}.n{position:absolute;left:18px;top:18px;background:#f2b93c;border:6px solid #2b1a10;border-radius:14px;font:400 58px/1 Panel;padding:10px 20px 8px}.c{position:relative}'''
def sheet(t,it,sz): return f'<meta charset=utf-8><style>{CSS}</style><h1>{t}</h1><div class=g style="grid-template-columns:repeat({len(it)},1fr)">'+''.join(f'<div class=c><img class=p src="file:///home/claude/r6/{i}.png"><div class=n>{l}</div><h2>{n}</h2><p>{d}</p></div>' for l,i,n,d in it)+'</div>'
P={}
P['robot-three-fights']=(1800,sheet('The Robot Gnome, three fights',[('1','robJ','The jet','He comes in fast. His hat is the nose.'),('2','robB','The warrior','Shoot the jet down and it stands up.'),('3','robC','The siege gun','Beat the warrior and he drops onto six legs. His hat opens into the biggest gun in the war.')],0))
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
        for n,(w,h) in P.items():
            open(f'/home/claude/r6/{n}.html','w').write(h); g=await b.new_page(viewport=dict(width=w,height=900)); await g.goto(f'file:///home/claude/r6/{n}.html'); await g.evaluate('document.fonts.ready'); await g.wait_for_timeout(400); await g.screenshot(path=f'/home/claude/r6/{n}.jpg',type='jpeg',quality=90,full_page=True)
        await b.close()
asyncio.run(m())
