# the clip of the four pins and the sheet of the six aces
import numpy as np,subprocess,base64,re
from PIL import Image,ImageDraw,ImageFont
from fontTools.ttLib import TTFont
R='/home/claude/cockpit-commander/'; O='/home/claude/r3/out/'
f=TTFont(R+'art/fonts/body-cabin-500.woff2'); f.flavor=None; f.save('/tmp/cabin.ttf')
m=open(R+'master.html').read(); i=m.index('font-family:Typed'); b=re.search(r'base64,([A-Za-z0-9+/=]+)',m[i:]).group(1); open('/tmp/typed.woff2','wb').write(base64.b64decode(b)); f=TTFont('/tmp/typed.woff2'); f.flavor=None; f.save('/tmp/typed.ttf')
T=lambda z:ImageFont.truetype('/tmp/typed.ttf',z); B=lambda z:ImageFont.truetype('/tmp/cabin.ttf',z)
INK='#2b1a10'; PAPER='#f0dcb2'
def card(d,x,y,w,h): d.rounded_rectangle((x,y,x+w,y+h),14,fill=PAPER,outline=INK,width=5); d.rounded_rectangle((x+13,y+13,x+w-13,y+h-13),6,outline='#7d8a86',width=2)
# four pins, two by two
cw,ch=620,600; W=Image.new('RGB',(2*cw+60,2*ch+60),'#3a2416'); d=ImageDraw.Draw(W); names=[('a','A','The flame in the middle'),('b','B','Wings made of fire'),('c','C','Through the ring of fire'),('d','D','The burning propeller')]
for k,(id,l,t) in enumerate(names): x,y=20+(k%2)*(cw+20),20+(k//2)*(ch+20); card(d,x,y,cw,ch); d.text((x+34,y+26),l,font=T(56),fill='#a32a1e'); d.text((x+92,y+44),t,font=B(33),fill=INK)
A=[np.load(f'fire/{q[0]}.npy') for q in names]
def compose(n):
    F=W.copy()
    for k in range(4): x,y=20+(k%2)*(cw+20),20+(k//2)*(ch+20); im=Image.fromarray(A[k][n],'RGBA').resize((590,472),3); F.paste(im,(x+15,y+100),im)
    return F
L=[compose(n) for n in range(72)]; L[8].save('/tmp/pins.png'); w,h=W.size
ff=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {w}x{h} -r 24 -i - -c:v libx264 -crf 18 -preset slow -pix_fmt yuv420p -movflags +faststart {O}blazing-wings-options.mp4'.split(),stdin=subprocess.PIPE)
for r in range(4):
    for f_ in L: ff.stdin.write(f_.tobytes())
ff.stdin.close(); print('mp4',ff.wait())
# the six aces
P=['AGARICA','TIMBERWATCH','THE FROZEN DAGGERS','CRYING SUN CANYON','AETHERIS','GLOOMWATER']; cw,ch=620,830
S=Image.new('RGB',(2*cw+60,3*ch+80),'#3a2416'); d=ImageDraw.Draw(S)
def put(im,cx,cy,w,h): k=min(w/im.width,h/im.height); im=im.resize((round(im.width*k),round(im.height*k)),3); S.paste(im,(round(cx-im.width/2),round(cy-im.height/2)),im)
for i,n in enumerate(P):
    x,y=20+(i%2)*(cw+20),20+(i//2)*(ch+20); card(d,x,y,cw,ch); d.text((x+cw/2,y+50),n,font=T(38),fill=INK,anchor='mm')
    a=Image.open(R+f'art/duel/ace{i}.webp').convert('RGBA') if i!=1 else Image.open(R+'art/duel/fly1.webp').convert('RGBA'); put(a,x+cw/2,y+215,400,250)
    for j,(t,q) in enumerate((('Now',Image.open(R+f'art/duel/wings{i}.webp').convert('RGBA')),('1',Image.open(f'fire/q{i}.png')),('2',Image.open(f'fire/f{i}.png')))):
        yy=y+425+j*144; d.text((x+68,yy),t,font=T(30 if j==0 else 46),fill=INK if j==0 else '#a32a1e',anchor='mm'); put(q,x+345,yy,440,118)
S.save(O+'ace-wings.png'); S.resize((S.width*3//5,S.height*3//5),3).save('/tmp/s.jpg',quality=90)
