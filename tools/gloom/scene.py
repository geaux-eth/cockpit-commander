# Gloomwater before it's built: land, water, every enemy and DOOMTOOTH at the game's one scale -> one picture for GEAUX
import math,numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont,ImageFilter
R='/home/claude/cockpit-commander/art/'; K=3; W,H=360,640; N=lambda n:Image.open(f'/tmp/sw/{n}.png').convert('RGBA')
def rz(im,z): return im.resize((max(1,round(im.width*z)),max(1,round(im.height*z))),Image.LANCZOS)
def trim(i): return i.crop(i.getbbox())
def flat(c,m,x,y,col,al):   # one flat tone in the shape of a mask
    l=Image.new('RGBA',c.size); q=Image.new('RGBA',m.size,col+(255,)); q.putalpha(m.point(lambda v:int(v*al))); l.paste(q,(round(x*K-m.width/2),round(y*K-m.height/2))); c.alpha_composite(l)
def put(c,i,x,y,sh=None):
    if sh: flat(c,i.split()[3],x+sh[0],y+sh[1],(29,34,62),sh[2])
    l=Image.new('RGBA',c.size); l.paste(i,(round(x*K-i.width/2),round(y*K-i.height/2))); c.alpha_composite(l)
def tile(off,n=0): g=Image.open(R+f'grounds/gw{n}.webp').convert('RGBA').resize((1200,3360),Image.LANCZOS); g2=Image.new('RGBA',(1200,6720)); g2.paste(g,(0,0)); g2.paste(g,(0,3360)); return g2.crop((60,off*K,60+W*K,(off+H)*K))
def foam(c,i,x,y,seed,r1=6,r2=2.4,k=26):   # the water it pushes aside: torn flat patches, open in places, never an even line all the way round
    p=60; a=np.pad(np.asarray(i.split()[3]),p); d=cv2.distanceTransform((a<128).astype(np.uint8),cv2.DIST_L2,5)/K; r=np.random.RandomState(seed); q=lambda z:cv2.resize(r.rand(a.shape[0]//z+3,a.shape[1]//z+3).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC)-.5
    n,g=q(k),q(k*3); 
    for R_,col,al,cut in((r1,(94,108,156),.8,-.22),(r2,(168,176,208),.85,.02)): m=((d<R_*(.75+n*1.7))&(g+n*.35>cut)*1).astype(np.uint8)*255; m=cv2.GaussianBlur(m,(0,0),1.2); flat(c,Image.fromarray(np.clip((m.astype(np.float32)-90)*3,0,255).astype(np.uint8)),x,y,col,al)
def rings(c,x,y,P,col=(150,160,200)):   # ripples: hand-drawn crescents, fat in the middle, thin at the ends, never a compass arc
    S=2; l=Image.new('L',(c.width*S,c.height*S)); d=ImageDraw.Draw(l)
    for j,(r,a0,a1,w) in enumerate(P):
        A=[];B=[]
        for i in range(31):
            u=i/30; a=math.radians(a0+(a1-a0)*u); q=r*(1+.05*math.sin(a*3+j*2)+.03*math.sin(a*7+j)); t=w*1.5*math.sin(math.pi*u)**.7; A.append(((x+math.cos(a)*(q+t))*K*S,(y+math.sin(a)*(q+t)*.72)*K*S)); B.append(((x+math.cos(a)*(q-t*.4))*K*S,(y+math.sin(a)*(q-t*.4)*.72)*K*S))
        d.polygon(A+B[::-1],fill=255)
    q=Image.new('RGBA',c.size,col+(255,)); q.putalpha(l.resize(c.size,Image.LANCZOS)); c.alpha_composite(q)
def beam(c,x,y,a,L,w0,w1):
    S=2; l=Image.new('L',(c.width*S,c.height*S)); d=ImageDraw.Draw(l); u=(math.cos(a),math.sin(a)); v=(-u[1],u[0]); ex,ey=x+u[0]*L,y+u[1]*L; d.polygon([((x+v[0]*w0)*K*S,(y+v[1]*w0)*K*S),((ex+v[0]*w1)*K*S,(ey+v[1]*w1)*K*S),((ex-v[0]*w1)*K*S,(ey-v[1]*w1)*K*S),((x-v[0]*w0)*K*S,(y-v[1]*w0)*K*S)],fill=255); d.ellipse([(ex-w1)*K*S,(ey-w1)*K*S,(ex+w1)*K*S,(ey+w1)*K*S],fill=255); m=l.resize(c.size,Image.LANCZOS)
    q=Image.new('RGBA',c.size,(255,226,140,255)); q.putalpha(m.point(lambda t:int(t*.30))); c.alpha_composite(q); m2=Image.new('L',c.size); ImageDraw.Draw(m2).ellipse([(ex-w1*.8)*K,(ey-w1*.8)*K,(ex+w1*.8)*K,(ey+w1*.8)*K],fill=255); q=Image.new('RGBA',c.size,(255,244,205,255)); q.putalpha(m2.point(lambda t:int(t*.16))); c.alpha_composite(q)
def craft(c,f,x,y,w,rot=0,z=1,sh=(13,27,.42)): i=Image.open(R+f).convert('RGBA'); i=trim(i); i=rz(i,w*K/i.width).rotate(rot,expand=True,resample=Image.BICUBIC); put(c,i,x,y,sh)
def fire(c,P,s=12):
    for x,y in P: q=Image.new('L',(round(s*3.4*K),)*2); ImageDraw.Draw(q).ellipse([s*.95*K,s*.95*K,s*2.45*K,s*2.45*K],fill=150); flat(c,q.filter(ImageFilter.GaussianBlur(s*.32*K)),x,y,(255,40,30),.8)
    e=Image.open(R+'eShell.webp').convert('RGBA'); [put(c,rz(e,s*K/e.width),x,y) for x,y in P]
def rotor(c,x,y,w=76): i=Image.open(R+'rotor-s1.webp').convert('RGBA'); put(c,rz(i,w*K/i.width),x,y)
def prop(c,x,y,n=1,w=36): i=Image.open(R+f'prop2/e{n}.png').convert('RGBA'); put(c,rz(i,w*K/i.width),x,y)
ZS,ZH,ZB=.46,.47,.43
def sub(c,x,y,rot,seed): i=trim(N('psub_0')); i=rz(i,ZS).rotate(rot,expand=True,resample=Image.BICUBIC); foam(c,i,x,y,seed); put(c,i,x,y)
def under(c,i,x,y,al=.55): m=np.asarray(i.split()[3]).astype(np.float32); h,w=m.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); m=cv2.remap(m,X+3.2*np.sin(Y/19),Y,cv2.INTER_LINEAR); flat(c,Image.fromarray(m.astype(np.uint8)),x,y,(24,27,50),al)
def house(c,x,y): i=rz(trim(N('whouse_0')),ZH); put(c,i,x,y,(5,8,.5))
def A():
    c=tile(80); house(c,250,128); house(c,96,418)
    b=rz(trim(N('barge_0')),ZB); b2=b.rotate(24,expand=True,resample=Image.BICUBIC); foam(c,b2,118,214,3); put(c,b2,118,214)
    i=rz(trim(N('psub_0')),ZS).rotate(-14,expand=True,resample=Image.BICUBIC); sub(c,300,318,-16,5); under(c,i,306,470,.6); rings(c,306,470,[(34,200,320,1),(34,20,120,1),(44,150,230,.8),(44,330,400,.8)])
    beam(c,273,126,math.atan2(534-126,196-273),400,4,38); 
    for x,y in((292,46),(328,72),(58,54)): craft(c,'duel/top5.webp',x,y,62,180)
    fire(c,[(250,176),(262,180),(238,214),(252,222),(288,378),(298,382),(280,402),(290,407),(88,474),(100,478),(236,262),(224,304)]); fire(c,[(150,284)],26)
    craft(c,'fighter-clean.webp',196,556,63); prop(c,196,529); return c
def gator(open_): i=Image.open(R+f"bosses/{'gatorOpen' if open_ else 'gator'}.webp").convert('RGBA'); return trim(i)
ZG=.72
def B():
    c=tile(250,1); g=rz(gator(1),ZG); foam(c,g,180,186,11,15,6,40); put(c,g,180,186); fire(c,[(180,430),(160,424),(200,424),(140,414),(220,414),(118,398),(242,398),(180,462),(80,250),(66,276),(284,250),(300,276)]); craft(c,'bomber-clean.webp',196,566,100); prop(c,178,540,1,34); prop(c,214.5,540,2,34); return c
def Cc():
    c=tile(760,1); g=rz(gator(0),ZG); under(c,g.rotate(38,expand=True,resample=Image.BICUBIC),176,250,.8); a=math.radians(38)
    q=np.asarray(g).copy(); hot=(q[...,0]>200)&(q[...,1]>70)&(q[...,2]<120)&(q[...,3]>200); hot[:int(q.shape[0]*.66)]=False; q[~hot]=0; put(c,Image.fromarray(q).rotate(38,expand=True,resample=Image.BICUBIC),176,250)
    rings(c,250,356,[(40,20,150,1.4),(40,190,300,1.2),(56,40,120,1),(56,210,280,1),(72,60,140,.9)]); sub(c,300,120,-12,8); fire(c,[(292,186),(302,188),(284,214),(294,216)])
    craft(c,'heli-clean.webp',120,556,30); rotor(c,120,545); return c
if __name__=='__main__':
    F=ImageFont.truetype('/home/claude/fonts/saira.ttf',44); L=[(A(),'THE WAY IN'),(B(),'DOOMTOOTH'),(Cc(),'UNDER THE WATER')]; o=Image.new('RGB',(len(L)*(W*K+30)-30,H*K+90),'#efe4c8'); d=ImageDraw.Draw(o)
    for i,(c,s) in enumerate(L): o.paste(c.convert('RGB'),(i*(W*K+30),90)); d.text((i*(W*K+30)+24,18),s,font=F,fill='#3a2a1c')
    o.save('/home/claude/Gloomwater first look.jpg',quality=89); print(o.size)
