import sys,asyncio; sys.path.insert(0,'/home/claude/w3'); from shoot import *; from PIL import Image,ImageDraw,ImageFont
T=[('bomber',-38,18),('bomber',90,4),('bomber',0,4),('bomber',205,20),('bomber',180,89),('light',36,18),('light',90,4),('light',0,4),('light',205,20),('light',180,89)]
it='fighter,helicopter,mushroom,forest,viking,steam,dark,ammo,armor,repair,bell,pistol,bigbomb,parachute,compass,case,toolbelt,panel,radio'.split(',')
J=[[f'/tmp/a{n}.png',i,y,p,560,440] for n,(i,y,p) in enumerate(T)]+[[f'/tmp/b_{i}.png',i,None,None,560,440] for i in it]+[['/tmp/h.png','hangar',0,11,1960,1000]]
asyncio.run(run(J)); W=2000; F=ImageFont.truetype('/home/claude/uinew/f/'+__import__('os').listdir('/home/claude/uinew/f')[0],44) if 0 else None
import glob; ff=[f for f in glob.glob('/home/claude/uinew/f/*') if 'tencil' in f or 'anel' in f]; print(ff)
try: F=ImageFont.truetype(ff[0],46)
except Exception as e: print(e); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',38)
S=Image.new('RGB',(W,3190),(191,214,210)); D=ImageDraw.Draw(S)
def cell(f,x,y,w): a=Image.open(f).convert('RGBA'); a=a.resize((w,round(w*a.height/a.width)),Image.LANCZOS); S.paste(a,(x,y),a)
D.text((24,16),'One model, every view',font=F,fill=(42,33,26))
for n in range(10): cell(f'/tmp/a{n}.png',(n%5)*400,80+(n//5)*310,400)
D.text((24,716),'Everything else',font=F,fill=(42,33,26))
for n,i in enumerate(it): cell(f'/tmp/b_{i}.png',(n%5)*400,775+(n//5)*318,400)
D.rectangle((0,2060,W,3190),fill=(74,84,124)); D.text((24,2076),'The Hangar',font=F,fill=(255,247,226)); cell('/tmp/h.png',20,2140,1960); S.save('/home/claude/shots/Squad Leader 3D build preview.png')
