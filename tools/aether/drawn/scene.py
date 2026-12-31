# the redrawn Aetheris at the game's own scale -> one picture for GEAUX, with the first version beside it
import sys; sys.path.insert(0,'/home/claude/cockpit-commander/tools/aether'); sys.path.insert(0,'/home/claude/cockpit-commander/tools/aether/drawn'); import pieces as D; from PIL import Image,ImageDraw,ImageFont,ImageFilter; import math,numpy as np
R='/home/claude/cockpit-commander/art/'; K=3; W,H=360,640
def rz(im,z): return im.resize((max(1,round(im.width*z)),max(1,round(im.height*z))),Image.LANCZOS)
def put(c,i,x,y,sh=None):
    X,Y=round(x*K-i.width/2),round(y*K-i.height/2)
    if sh: dx,dy,bl,al=sh; l=Image.new('RGBA',c.size); m=Image.new('RGBA',i.size,(30,42,60,255)); m.putalpha(i.split()[3].point(lambda v:int(v*al))); l.paste(m,(X+dx*K,Y+dy*K)); c.alpha_composite(l.filter(ImageFilter.GaussianBlur(bl*K)))
    l=Image.new('RGBA',c.size); l.paste(i,(X,Y)); c.alpha_composite(l)
def sky(n,off): g=Image.open(R+f'grounds/ae{n}.webp').convert('RGBA').resize((1200,3360),1); c=Image.new('RGBA',(W*K,H*K)); c.paste(g,(-60,-off*K)); return c
isl=lambda n:rz(Image.open(R+f'aether/{n}.webp').convert('RGBA'),1.5)
def beam(c,x0,y0,x1,y1,z=.6):
    b=Image.open(R+'aether/beam.webp').convert('RGBA').crop((0,0,768,132)); L=math.hypot(x1-x0,y1-y0)*K; b=rz(b,z); s=Image.new('RGBA',(round(L),b.height)); [s.paste(b,(u,0)) for u in range(0,round(L),b.width)]; t=math.degrees(math.atan2(-(y1-y0),x1-x0)); s=s.rotate(t,expand=True,resample=Image.BICUBIC); put(c,s,(x0+x1)/2,(y0+y1)/2)
def plane(c,f,x,y,w,rot=180): i=Image.open(R+f).convert('RGBA'); i=rz(i,w*K/i.width).rotate(rot,expand=True,resample=Image.BICUBIC); put(c,i,x,y,(13,27,1,.4))
def fire(c,P): e=Image.open(R+'eShell.webp').convert('RGBA'); [put(c,rz(e,12*K/e.width),x,y) for x,y in P]
def A():
    a=sky(0,300)
    for n,x,y in (('i3',58,176),('i5',190,262),('i0',300,350),('i4',152,540),('i1',36,448)): put(a,isl(n),x,y,(30,66,9,.3))
    T=.86; put(a,D.tower(3).out(K*T),300,350-50-11*T,(5,9,2,.3)); put(a,D.tower(0).out(K*T),36,448-64-11*T,(5,9,2,.3)); beam(a,300,276,146,356); beam(a,146,356,112,640)
    put(a,D.mship(-.6).out(K),146,356,(18,36,4,.32)); beam(a,143,366,112,640) if 0 else None
    put(a,D.platform(gun=-8).out(K),222,150,(18,36,4,.32)); put(a,D.platform(gun=20).out(K),92,76,(18,36,4,.32))
    for x,y in ((306,40),(336,74),(276,74)): plane(a,'duel/top4.webp',x,y,56)
    fire(a,[(240,212),(228,214),(244,236),(232,238),(116,130),(106,134)]); plane(a,'fighter-clean.webp',214,566,63,0); return a.convert('RGB')
def B():
    b=sky(1,120); put(b,isl('i6'),326,600,(30,66,9,.3)); put(b,isl('i4'),34,574,(30,66,9,.3)); put(b,D.tonitrus().out(K),180,214,(38,80,9,.4)); fire(b,[(180,402),(168,420),(192,420),(84,320),(276,322),(120,440),(250,452)]); plane(b,'fighter-clean.webp',204,556,63,0); return b.convert('RGB')
if __name__=='__main__':
    F=ImageFont.truetype('/home/claude/fonts/saira.ttf',44); L=[(A(),'THE WAY UP'),(B(),'TONITRUS')]; o=Image.new('RGB',(W*K*2+30,H*K+90),'#efe4c8'); d=ImageDraw.Draw(o)
    for i,(c,s) in enumerate(L): o.paste(c,(i*(W*K+30),90)); d.text((i*(W*K+30)+24,18),s,font=F,fill='#3a2a1c')
    o.save('/home/claude/Aetheris redrawn.jpg',quality=89)
