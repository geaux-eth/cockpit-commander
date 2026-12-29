# line drawing of the big gun for the blueprint: the same gun as in Ground Crew, from the side, barrels up
import sys,asyncio,base64,io; sys.path.insert(0,'/home/claude/cockpit-commander/tools/models3d'); from shoot import *; from PIL import Image
s=open('/home/claude/w3/crew.html').read()
s=s.replace("const MK={","""const Wt='#ffffff';
const MK={
 bp(){ [-1.9,1.9].forEach(x=>S.forEach(()=>0)); // rails, sleepers
  box(.1,.13,9,Wt,{at:[0,-.02,0],sh:0}); for(let i=0;i<11;i++) box(.3,.2,.34,Wt,{at:[0,-.2,-4.1+i*.82],sh:0});
  [-2.1,-1.35,1.35,2.1].forEach(z=>{ cyl(.34,.34,.12,Wt,{at:[0,.36,z],rot:[0,0,90],sh:0}); cyl(.12,.12,.16,Wt,{at:[.02,.36,z],rot:[0,0,90],sh:0}) }); [-1.72,1.72].forEach(z=>box(.1,.2,1.5,Wt,{at:[.1,.36,z],sh:0}));
  rbox(.6,.34,6.0,.08,Wt,{at:[0,.82,0],sh:0}); [-2.6,-1.3,0,1.3,2.6].forEach(z=>box(.05,.3,.05,Wt,{at:[.32,.82,z],sh:0})); [-3.12,3.12].forEach(z=>cylz(.13,.13,.24,Wt,{at:[0,.82,z],sh:0}));
  cyl(1.0,1.1,.26,Wt,{at:[0,1.12,-.2],sh:0}); cyl(.7,.8,.34,Wt,{at:[0,1.42,-.2],sh:0}); plate([[-.75,0],[.75,0],[.42,1.35],[-.42,1.35]],.3,Wt,{at:[.3,1.55,-.2],rot:[0,90,0],sh:0});
  group(g=>{ g.position.set(.1,2.55,-.2); g.rotation.x=-42*D; cylz(.33,.36,1.7,Wt,{at:[0,0,.35],sh:0}); cylz(.2,.24,1.3,Wt,{at:[0,0,1.75],sh:0}); cylz(.13,.17,1.9,Wt,{at:[0,0,3.2],sh:0}); cylz(.25,.15,.46,Wt,{at:[0,0,4.3],sh:0}); ring(.2,.05,Wt,{at:[0,0,2.4],sh:0}); box(.5,.6,1.0,Wt,{at:[0,0,-.75],sh:0}); cylz(.13,.13,1.5,Wt,{at:[0,-.42,.9],sh:0}); box(.3,.34,.5,Wt,{at:[.1,.48,-.35],sh:0}); });
  cyl(.3,.3,.1,Wt,{at:[.55,2.55,-.2],rot:[0,0,90],sh:0}); cyl(.1,.1,.14,Wt,{at:[.58,2.55,-.2],rot:[0,0,90],sh:0}); ring(.3,.05,Wt,{at:[.6,1.95,-1.0],rot:[0,90,0],sh:0}); rod([.5,1.95,-1.0],[.5,1.95,-.5],.05,Wt); box(.4,.12,.62,Wt,{at:[.2,1.75,-1.75],sh:0}); box(.4,.6,.1,Wt,{at:[.2,2.05,-2.05],sh:0}); rod([.2,1.0,-1.7],[.2,1.72,-1.7],.07,Wt);
  [[2.0],[2.42]].forEach(([z])=>{ cyl(.15,.15,.6,Wt,{at:[.1,1.3,z],sh:0}); cyl(.02,.15,.34,Wt,{at:[.1,1.77,z],sh:0}) }) },""")
open('/home/claude/w3/bp.html','w').write(s)
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']); g=await b.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        await g.goto(f'http://127.0.0.1:{sv.server_port}/bp.html'); await g.wait_for_function('window.ready',timeout=30000)
        d=await g.evaluate('a=>shot(...a)',['bp',2000,1500,9.6,{'yaw':78,'pitch':5,'cy':2.5,'lw':5}]); x=Image.open(io.BytesIO(base64.b64decode(d.split(',')[1]))).convert('RGBA'); x=x.crop(x.getbbox()); x.save('/home/claude/bd/gun.png'); print(x.size); j=Image.new('RGB',x.size,'#456'); j.paste(x,(0,0),x); j.thumbnail((1000,800)); j.save('/tmp/g.jpg'); await b.close()
asyncio.run(m())
