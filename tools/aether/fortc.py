# the whole of TONITRUS put together the way the game will, to check it
import math; from PIL import Image
D='/tmp/ae/'; L=lambda n,i=0:Image.open(f'{D}{n}_{i}.png').convert('RGBA'); PX=30
s66,c66=math.sin(math.radians(66)),math.cos(math.radians(66))
def pt(x,y,z,oz=-3,w=30,h=36): return (w/2+x)*PX,(h/2+(z-oz)*s66-y*c66)*PX
def fort(ph=(0,20,40,60),gone=(),guns=True,hot=False):
    o=Image.new('RGBA',(42*PX,42*PX)); ox,oy=6*PX,3*PX; put=lambda im,x,y:o.alpha_composite(im,(round(ox+x-im.width/2),round(oy+y-im.height/2)))
    def bl(i):
        a=i*math.pi/2+math.pi/4; X,Z=math.sin(a)*13.6,math.cos(a)*13.6; b=L('tbl').rotate(ph[i],Image.BICUBIC); b=b.resize((b.width,round(b.height*s66)),Image.LANCZOS); put(b,*pt(X,1.7,Z))
    for i in (1,2): put(L('tbrk' if i in gone else 'tarm',i),15*PX,18*PX); i in gone or bl(i)
    for i in (0,3): put(L('tbrk' if i in gone else 'tarm',i),15*PX,18*PX)
    put(L('thot' if hot else 'tcore'),15*PX,18*PX)
    if guns:
        g=L('tgate',4); g=g.resize((round(g.width*.82),round(g.height*.82)),Image.LANCZOS); GT=lambda:put(g,*pt(0,3.3,10.1))
        for i in (3,4,2,5,1,6,-1,0,7):
            if i<0: GT(); continue
            a=(i+.5)/8*2*math.pi; k=round(math.degrees(a)/15)%24; X,Y=pt(math.sin(a)*8.1,3.9,math.cos(a)*8.1); put(L('tcr',3 if hot else 0),X,Y-10) if i in (0,7) else put(L('tbig' if i in (3,4) else 'tgun',{3:3,4:21}.get(i,k)),X,Y)
    for i in (0,3): i in gone or bl(i)
    return o
if __name__=='__main__':
    bg=Image.new('RGB',(1700,1000),'#7f9fae'); f=fort().resize((900,900),Image.LANCZOS); bg.paste(f,(0,40),f); f=fort(gone=(0,2)).resize((700,700),Image.LANCZOS); bg.paste(f,(930,-30),f)
    for j,(n,i) in enumerate((('atw',0),('atw',5),('ams',0))): m=L(n,i); m.thumbnail((290,420)); bg.paste(m,(880+j*270,620),m)
    bg.save('/tmp/s2.jpg',quality=87)
