from PIL import Image,ImageDraw,ImageFont
O='/home/claude/cockpit-commander/art/warden/'; N=['Agarica','Timberwatch','The Frozen Daggers','Crying Sun Canyon','Aetheris','Gloomwater','Prodesta','The Vortex']
from fontTools.ttLib import TTFont
f=TTFont('Body.woff2'); f.flavor=None; f.save('Body.ttf'); f=TTFont('Typed.woff2'); f.flavor=None; f.save('Typed.ttf'); f=TTFont('Panel.woff2'); f.flavor=None; f.save('Panel.ttf')
F=ImageFont.truetype('Body.ttf',24); W,H,k=1280,860,.8; B=[]
for i in range(8): a=Image.open(O+f'warden{i}.webp').convert('RGBA'); p=Image.open(O+f'wprop{i}.webp').convert('RGBA'); B.append((a,p))
fr=[]; n=33
for t in range(n):
    S=Image.new('RGB',(W,H),'#efdeb5'); d=ImageDraw.Draw(S)
    for i,(a,p) in enumerate(B):
        z=a.copy(); q=p.resize((p.width*2,)*2,3).rotate(-120*t/n-20,3).resize(p.size,Image.LANCZOS); z.alpha_composite(q,(round(.4995*a.width-p.width/2),round(.6841*a.height-p.height/2))); z=z.resize((round(a.width*k),round(a.height*k)),Image.LANCZOS); x=i%4*320+160; y=24+i//4*425; S.paste(z,(x-z.width//2,y),z); d.text((x,y+358),N[i],font=F,fill='#2b1a10',anchor='mm')
    fr.append(S)
pal=fr[0].quantize(200,dither=0); G=[x.quantize(palette=pal,dither=0) for x in fr]; G[0].save('/home/claude/r8/send/Warden medals.gif',save_all=True,append_images=G[1:],duration=20,loop=0,optimize=False); fr[3].save('/tmp/s.jpg')
import os; print(os.path.getsize('/home/claude/r8/send/Warden medals.gif'))
