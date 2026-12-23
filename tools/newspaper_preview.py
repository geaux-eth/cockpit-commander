import asyncio, base64, io
from PIL import Image
from playwright.async_api import async_playwright
A='/home/claude/cockpit-commander/art/intro/'
def uri(im,q=92): b=io.BytesIO(); im.convert('RGB').save(b,'JPEG',quality=q); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
def crop(f,y=None):
    im=Image.open(A+f).convert('RGB'); w,h=im.size; H=round(w*504/940)
    if y is None: y=(h-H)//2
    return uri(im.crop((0,y,w,y+H)))
F=lambda p:base64.b64encode(open('fonts/node_modules/@fontsource/'+p,'rb').read()).decode()
css=f"@font-face{{font-family:P;src:url(data:font/woff2;base64,{F('playfair-display/files/playfair-display-latin-900-normal.woff2')})}}@font-face{{font-family:O;src:url(data:font/woff2;base64,{F('old-standard-tt/files/old-standard-tt-latin-400-italic.woff2')})}}@font-face{{font-family:I;src:url(data:font/woff2;base64,{F('inter/files/inter-latin-700-normal.woff2')})}}*{{box-sizing:border-box;margin:0}}"
paper=uri(Image.open(A+'paper_v2.png')); ad=uri(Image.open(A+'ad_v2.png'))
adh=lambda w:f'<div style="position:relative;width:{w}px;height:{w*4/3}px"><img src="{ad}" style="width:100%;display:block"><div style="position:absolute;top:3.4%;left:4%;right:4%;height:14.6%;display:grid;place-items:center;text-align:center;font:900 {w*.088}px/1 P;color:#1a100a">SQUAD LEADER<br>WANTED</div><div style="position:absolute;bottom:3%;left:4%;right:4%;height:16%;display:grid;place-items:center;text-align:center;font:900 {w*.062}px/1.15 P;color:#1a100a">INQUIRE AT<br>EASTWAY AIRFIELD</div></div>'
pages=[('1','ORCHARD YIELDS BEST<br>CROP IN YEARS',62,'Franky with this season\'s apples.',crop('photo1_final.png',190)),
('2','GNOME ARMY GATHERS<br>IN THE HILLS',62,'Gnome officers study a map as their army marches.',crop('photo2_final_v2.png',14)),
('3','GNOME ARMADA<br>ON THE MOVE',66,'Aircraft of all six Gnome clans, in the air at once.',crop('photo3_v2_armada.png')),
('4','EASTWAY ON ALERT',92,'Commander Buff Orpington calls up every pilot.',None)]
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1024,'height':1536})
        for n,h,fs,c,ph in pages:
            box=f'<img src="{ph}" style="width:100%;height:100%;object-fit:cover;display:block">' if ph else '<div style="height:100%;display:grid;place-content:center;text-align:center;background:repeating-linear-gradient(45deg,#d93a2b22 0 22px,#0000 22px 44px);color:#b3261a;font:700 44px/1.3 I">PICTURE STILL NEEDED<div style="font-size:30px;color:#2b1a10;margin-top:12px">Commander Orpington by his fighter,<br>in front of the hangar</div></div>'
            await pg.set_content(f'<style>{css}</style><div style="position:relative;width:1024px;height:1536px"><img src="{paper}" style="position:absolute;inset:0"><div style="position:absolute;left:36px;right:36px;top:238px;height:148px;display:grid;place-items:center;text-align:center;font:900 {fs}px/1.03 P;color:#1a100a">{h}</div><div style="position:absolute;left:44px;top:396px;width:940px;height:504px;overflow:hidden">{box}</div><div style="position:absolute;left:44px;top:925px;width:940px;height:30px;font:italic 25px/30px O;text-align:center;color:#1a100a">{c}</div><div style="position:absolute;left:770px;top:1252px;mix-blend-mode:multiply">{adh(166)}</div></div>')
            await pg.wait_for_timeout(250); await pg.screenshot(path=f'np/page{n}.png')
        await pg.set_viewport_size({'width':1086,'height':1448}); await pg.set_content(f'<style>{css}</style>{adh(1086)}'); await pg.wait_for_timeout(250); await pg.screenshot(path='np/ad.png')
        cell=lambda f,t,ok,s:f'<div style="display:grid;gap:12px;align-content:start"><div style="font:700 38px I;display:flex;justify-content:space-between;align-items:center;color:#fbf1dc">{t}<span style="font-size:28px;padding:6px 18px;border-radius:99px;background:{"#2f7d3a" if ok else "#d93a2b"};color:#fff">{s}</span></div><img src="{uri(Image.open("np/"+f))}" style="width:100%;border-radius:6px"></div>'
        await pg.set_viewport_size({'width':1600,'height':1000}); await pg.set_content(f'<style>{css}body{{background:#0f4650;padding:40px}}</style><div style="display:grid;grid-template-columns:1fr 1fr;gap:44px 40px">{cell("page1.png","Page 1",1,"Finished")}{cell("page2.png","Page 2",1,"New sky, check it")}{cell("page3.png","Page 3",1,"New, check it")}{cell("page4.png","Page 4",0,"Needs a picture")}<div style="grid-column:1/3;width:50%;margin:auto">{cell("ad.png","Then the ad",1,"Finished")}</div></div>')
        await pg.wait_for_timeout(300); await pg.screenshot(path='np/Newspaper pages so far.png',full_page=True); await b.close()
asyncio.run(main())
