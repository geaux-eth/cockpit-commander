import asyncio, io
from playwright.async_api import async_playwright
from PIL import Image
FAKE='''async()=>{const g=window.__game;
 const mk=(w,h,col)=>new Promise(r=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle=col;x.strokeStyle='#000';x.lineWidth=4;x.beginPath();x.roundRect(2,2,w-4,h-4,12);x.fill();x.stroke();c.toBlob(r)});
 const pieces=[{i:0,w:70,h:90,png:await mk(70,90,'#6b4a2e')},{i:1,w:80,h:70,png:await mk(80,70,'#8a5a3c')},{i:2,w:20,h:50,png:await mk(20,50,'#5a3a20')},{i:3,w:22,h:55,png:await mk(22,55,'#5a3a20')},{i:4,w:80,h:70,png:await mk(80,70,'#cfcfe8')}];
 // body joint = hips (200,300); head joint = neck (200,215); arm at shoulder (225,230); leg at hip (205,300)
 const parts=[{i:0,part:'body',parent:null,ax:200,ay:300,px:35,py:85,z:2,r:0,k:1},{i:1,part:'head',parent:'body',ax:200,ay:215,px:40,py:66,z:3,r:0,k:1},
  {i:2,part:'armF',parent:'body',ax:225,ay:230,px:10,py:5,z:4,r:0,k:1},{i:3,part:'legF',parent:'body',ax:205,ay:300,px:11,py:4,z:1,r:0,k:1},{i:4,part:'head',alt:'closed',parent:'body',ax:200,ay:215,px:40,py:66,z:3,r:0,k:1}];
 const F=(n,fn)=>Array.from({length:n},(_,i)=>fn(i/n*Math.PI*2));
 const moves={idle:F(12,a=>({dx:0,dy:Math.sin(a)*.01,rot:0,head:Math.sin(a)*3,armF:Math.sin(a)*8,legF:0})),
  sleep:F(12,a=>({dx:-.05,dy:.28,rot:-14,head:-18+Math.sin(a)*2,armF:30,legF:-70})),
  cheer:F(12,a=>({dx:0,dy:-Math.abs(Math.sin(a))*.08,rot:0,head:0,armF:-150+Math.sin(a*2)*20,legF:0}))};
 await g.loadPuppets([{id:1189,species:'bear',name:'t',height:.9,pieces,parts,ref:{g:360,u:70},moves,fps:12}]);
 return Object.keys(g.PUPS)}'''
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width':390,'height':780}, device_scale_factor=2); errs=[]; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto('file:///home/claude/flyer/index.html'); await pg.wait_for_timeout(1200)
        await pg.click('[data-act=titleGo]', force=True); await pg.wait_for_timeout(400)
        await pg.evaluate("window.__game.briefSel('n44')"); await pg.click('[data-act=pickLeader][data-id=n44]'); await pg.wait_for_timeout(300)
        await pg.fill('#sqn','Vault Aces'); await pg.click('[data-act=confirmNames]'); await pg.wait_for_timeout(900)
        # use a bear pilot token that has no hand-drawn art: 2000, and give the fake puppet that id
        print(await pg.evaluate(FAKE.replace('id:1189','id:2000')))
        await pg.evaluate("()=>{const g=window.__game; const p=g.S.pilots.find(p=>p.type==='bear'); p.token=2000; g.S.deployed=g.S.deployed.filter(id=>id!==p.id); g.hangar(); g.goSel(g.S.pilots.indexOf(p))}")
        await pg.wait_for_timeout(1500); a=await pg.screenshot(type='png')
        await pg.evaluate("()=>{const g=window.__game; const p=g.S.pilots.find(p=>p.type==='bear'); g.S.deployed.push(p.id)}")
        await pg.wait_for_timeout(400); c=await pg.screenshot(type='png'); await pg.wait_for_timeout(1500); d=await pg.screenshot(type='png')
        ims=[Image.open(io.BytesIO(x)).crop((0,560,560,960)) for x in (a,c,d)]; w,h=ims[0].size; o=Image.new('RGB',(w*3+20,h),'white')
        for i,im in enumerate(ims): o.paste(im,(i*(w+10),0))
        o.save('/home/claude/shots/pup_test.jpg',quality=88); print(errs); await b.close()
asyncio.run(main())
