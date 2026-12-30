# the three new bosses on their own grounds beside our fighter, at the size they'd be in the game -> <out>.jpg   (pieces from bossshoot.py in /tmp/bs)
import sys,numpy as np; from PIL import Image,ImageFilter,ImageDraw,ImageChops
R='/home/claude/cockpit-commander/art/'; K=3; W,H=360*K,640*K; rng=np.random.default_rng(4)
def ground(n,off=0): g=Image.open(R+f'grounds/{n}.webp').convert('RGB'); g=g.resize((400*K,round(g.height*400*K/g.width)),Image.LANCZOS); c=Image.new('RGB',(W,H)); y=-off*K
def tile(n,off=0):
    g=Image.open(R+f'grounds/{n}.webp').convert('RGB'); g=g.resize((400*K,round(g.height*400*K/g.width)),Image.LANCZOS); c=Image.new('RGBA',(W,H)); y=-off*K
    while y<H: c.paste(g,(-20*K,y)); y+=g.height
    return c
pc=lambda n,s:(lambda i:i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS))(Image.open(f'/tmp/bs/{n}_0.png').convert('RGBA'))
def put(c,im,x,y): l=Image.new('RGBA',c.size); l.paste(im,(round(x*K-im.width/2),round(y*K-im.height/2))); c.alpha_composite(l); return l
def shadow(c,l,dx,dy,b,a): m=l.split()[3].filter(ImageFilter.GaussianBlur(b)).point(lambda v:v*a); m=ImageChops.offset(m,dx,dy); c.paste(Image.new('RGBA',c.size,(16,24,34,255)),(0,0),m)
def craft(c,x,y,f='fighter-clean',w=62):
    s=Image.open(R+f+'.webp').convert('RGBA'); s=s.resize((w*K,round(s.height*w*K/s.width)),Image.LANCZOS); l=Image.new('RGBA',c.size); l.paste(s,(round(x*K-s.width/2),round(y*K-s.height/2))); shadow(c,l,60,75,4,.4); c.alpha_composite(l); B='bomber' in f; z=21 if B else 32; p=Image.open(R+'prop2/e1.png').convert('RGBA'); p=p.resize((z*K,round(z*K*p.height/p.width)),Image.LANCZOS)   # the game's own propeller, on its own hubs
    for hx,hy in (((106.5,52),(196,52)) if B else ((114.3,12.3),)): q=w/(300 if B else 230); put(c,p,x-w/2+hx*q,y-s.height/K/2+hy*q+p.height/K*.08)
def spr(c,f,x,y,z,a=1): i=Image.open(R+f+'.webp').convert('RGBA'); i=i.resize((round(z*K),round(z*K*i.height/i.width)),Image.LANCZOS); i.putalpha(i.split()[3].point(lambda v:int(v*a))); put(c,i,x,y)
def foam(c,l,r1,r2,col=(236,246,244),a=.9):
    m=l.split()[3].resize((W//3,H//3)); n=Image.fromarray((rng.random((H//24,W//24))*255).astype(np.uint8)).resize((W//3,H//3),Image.BICUBIC); d=np.asarray(m.filter(ImageFilter.GaussianBlur(r2)),float)+(np.asarray(n,float)-128)*.22; k=((d>r1)*255*a).astype(np.uint8); k=Image.fromarray(k).filter(ImageFilter.GaussianBlur(.7)).resize((W,H),Image.BICUBIC); c.paste(Image.new('RGBA',c.size,col+(255,)),(0,0),k)
def fire(c,x,y,z=30): spr(c,'boomS2',x,y,z)
def shells(c,L):
    i=Image.open(R+'eShell.webp').convert('RGBA').resize((26*K,round(26*K)),Image.LANCZOS)
    for x,y,a in L: h=Image.new('RGBA',(40*K,40*K)); d=ImageDraw.Draw(h); d.ellipse((8*K,8*K,32*K,32*K),fill=(235,40,25,110)); put(c,h.filter(ImageFilter.GaussianBlur(9)),x,y); put(c,i.rotate(a,expand=True),x,y)
def sea():
    import glob; g=Image.open(sorted(glob.glob(R+'**/water*.webp',recursive=True)+glob.glob(R+'**/sea*.webp',recursive=True))[0]).convert('RGB'); g=g.resize((560*K,560*K),Image.LANCZOS); a=np.asarray(g,float); a=np.clip(a*[.80,.90,.93]+[4,2,6],0,255); g=Image.fromarray(a.astype(np.uint8)); c=Image.new('RGBA',(W,H)); [c.paste(g,(-100*K,y*K)) for y in (-200,360)]
    d=tile('daggers',250); m=Image.new('L',(W,H),0); q=ImageDraw.Draw(m); return c
def flag():
    c=sea(); s=pc('flagship',.76); l=Image.new('RGBA',c.size); l.paste(s,(round(180*K-s.width/2),round(258*K-s.height/2))); hull=l.copy(); foam(c,hull,58,7,(214,236,238),.5); foam(c,hull,104,4); c.alpha_composite(l)
    for x in (-13,13):
        for i in range(5): spr(c,f'smokeD{1+i}',180+x+i*4,176-i*26,22+i*8,.95-.13*i)
    for x,y in ((174,303),(181,303),(188,303),(167,370),(177,371),(187,372)): fire(c,x,y,17)
    for x,y in ((95,257),(102,326)): fire(c,x,y,17); fire(c,360-x,y,17)
    for y in (188,263,344): fire(c,87,y,17); fire(c,273,y,17)
    fire(c,180,541,44); spr(c,'boomS2',180,556,30); shells(c,[(130,470,20),(236,490,-16),(92,420,36),(272,440,-30),(40,330,70),(322,300,-70),(150,600,8)]); craft(c,262,596); return c
def straight():   # the bridge piece with the camera's perspective taken out, cut to whole bays so it repeats without a step
    b=Image.open('/tmp/bs/wbridge_0.png').convert('RGBA'); a=np.asarray(b); g=lambda y:np.flatnonzero((abs(a[y-3:y+3,:,:3].astype(int)-[141,143,146]).max(-1)<26).sum(0)>3); w,h=b.size
    t,u=h*.12,h*.88; W1=np.ptp(g(int(t))); W2=np.ptp(g(int(u))); f=lambda y:(W1+(W2-W1)*(y-t)/(u-t))/((W1+W2)/2); print('rails',W1,W2)
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); import cv2; k=f(Y).astype(np.float32); o=cv2.remap(a,(w/2+(X-w/2)*k).astype(np.float32),Y,cv2.INTER_LINEAR); H1=round(32.4*30*.9135); y0=(h-H1)//2; return Image.fromarray(o[y0:y0+H1])
def rail(c,z,y0,n):
    b=straight(); b=b.resize((round(b.width*z),round(b.height*z)),Image.LANCZOS)
    for j in range(n+1): l=Image.new('RGBA',c.size); l.paste(b,(round(180*K-b.width/2),round(y0*K-b.height/2)+j*b.height)); c.alpha_composite(l)
def train():
    c=tile('canyon',120); z=.62; rail(c,z,20,4); lay=Image.new('RGBA',c.size); y=60; prev=None
    for n,ln,off in (('wengine',30,8),('wbig',30,0),('wtailA',24,-6)):
        L=ln*z*10*.9135; y=y if prev is None else y+prev/2+L/2+5; prev=L; put(lay,pc(n,z),180,y+off*z*0)
    shadow(c,lay,26,34,5,.5); c.alpha_composite(lay)
    for s in (-1,1):
        for r in range(3):
            for i in range(4): spr(c,f'smokeD{1+i}',180+s*(17+i*7),36+r*24+i*13,17+i*9,.93-.16*i)
    fire(c,180,281,46); spr(c,'boomS2',180,292,30)
    for x in (166,175.5,184.5,194): fire(c,x,441,18)
    for x in (132,228): fire(c,x,436,14)
    shells(c,[(180,330,0),(150,492,16),(210,498,-14),(108,470,34),(252,474,-34),(180,530,0)]); craft(c,196,592,'bomber-clean',92); return c
def gat():
    c=tile('gloom',60); s=pc('gatorShut',.84); l=Image.new('RGBA',c.size); l.paste(s,(round(180*K-s.width/2),round(262*K-s.height/2))); return c,l
def sub():
    c,l=gat(); foam(c,l,40,10,(74,66,104),.55); foam(c,l,100,4,(176,170,205),.85); g=Image.new('RGBA',c.size); d=ImageDraw.Draw(g); a=np.asarray(l); m=(a[...,0]>205)&(a[...,2]>235)&(a[...,3]>200)&(a[...,1]<200); o=(a[...,0]>235)&(a[...,1]>120)&(a[...,1]<235)&(a[...,2]<140)&(a[...,3]>200)
    c.alpha_composite(l)
    for mk,col,st in ((m,(190,140,255),1.25),(o,(255,150,40),1.35)):
        k=Image.fromarray((mk*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26)).point(lambda v:min(255,int(v*st*3))); c.paste(Image.new('RGBA',c.size,col+(255,)),(0,0),k.point(lambda v:int(v*.55)))
        k=Image.fromarray((mk*255).astype(np.uint8)); c.paste(l,(0,0),k)
    shells(c,[(180,520,0),(132,516,16),(230,516,-16)]); craft(c,262,592); return c
def line():   # the whole of WARPATH, lying on its side
    global W,H; W,H=360*K,1000*K; c=tile('canyon',60); z=.72; rail(c,z,20,6); lay=Image.new('RGBA',c.size); y=150; prev=None
    for n,ln in (('wengine',30),('wfuel',20),('wbig',30),('wgun',19),('wtailA',24)):
        L=ln*z*10*.9135; y=y if prev is None else y+prev/2+L/2+6; prev=L; put(lay,pc(n,z),180,y)
    shadow(c,lay,26,34,5,.5); c.alpha_composite(lay); return c.convert('RGB')
P=[flag().convert('RGB'),train().convert('RGB'),sub().convert('RGB')]; o=Image.new('RGB',(W*3+40,H),'#17181c')
for i,p in enumerate(P): o.paste(p,(i*(W+20),0)); p.save(f'/tmp/bs/scene{i}.png')
o=o.resize((o.width*2//3,o.height*2//3),Image.LANCZOS); o.save(sys.argv[1],quality=92); print(o.size); line().save('/tmp/bs/line.png')
