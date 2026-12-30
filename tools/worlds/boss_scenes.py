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
    s=Image.open(R+f+'.webp').convert('RGBA'); s=s.resize((w*K,round(s.height*w*K/s.width)),Image.LANCZOS); l=Image.new('RGBA',c.size); l.paste(s,(round(x*K-s.width/2),round(y*K-s.height/2))); shadow(c,l,60,75,4,.4); c.alpha_composite(l); p=Image.open(R+'prop-s1.webp').convert('RGBA').resize((32*K,32*K),Image.LANCZOS); put(c,p,x,y-s.height/K/2+4)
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
    c=sea(); s=pc('flagship',.83); l=Image.new('RGBA',c.size); l.paste(s,(round(180*K-s.width/2),round(262*K-s.height/2))); hull=l.copy(); foam(c,hull,58,7,(214,236,238),.5); foam(c,hull,104,4); c.alpha_composite(l)
    for i in range(5): spr(c,f'smokeD{1+i}',180+i*3,214-i*30,26+i*9,.95-.12*i)
    fire(c,170,434,34); fire(c,192,434,34); fire(c,168,382,30); shells(c,[(150,500,20),(214,520,-16),(120,456,50),(262,470,-40)]); craft(c,232,585); return c
def train():
    c=tile('canyon',120); t=pc('track',.74); b=pc('bridge',.74); y=-20
    hB=b.height/K*.905
    for j in range(6): l=Image.new('RGBA',c.size); l.paste(b,(round(180*K-b.width/2),round((j*hB-40)*K))); shadow(c,l,46,60,6,.16) if j==0 else None; c.alpha_composite(l)
    zs=[('engine',98,21),('fuelcar',0,13),('bigcar',0,18),('guncar',0,14),('flakcar',0,13)]; y=None
    lay=Image.new('RGBA',c.size); pos=[]; cur=None
    for n,_,L in zs: ln=L*.74*10*.9135; cur=(122 if cur is None else cur+prev/2+ln/2+8*.74); prev=ln; pos.append((n,cur))
    for n,q in pos: put(lay,pc(n,.74),180,q+ (0 if n!='engine' else 0))
    shadow(c,lay,26,34,5,.5); c.alpha_composite(lay)
    for i in range(6): spr(c,f'smokeD{1+i}',182+i*9,56+i*17,30+i*11,.96-.1*i)
    for i in range(5): spr(c,f'smokeL{1+i}',176-i*7,96+i*15,22+i*8,.9-.12*i)
    fire(c,180,408,30); shells(c,[(204,470,-14),(150,500,16),(232,440,-40),(110,455,42)]); spr(c,'boomB4',168,452,66); craft(c,196,590,'bomber-clean',92); return c
def gat():
    c=tile('gloom',60); s=pc('gator',.92); l=Image.new('RGBA',c.size); l.paste(s,(round(180*K-s.width/2),round(262*K-s.height/2))); return c,l
def sub():
    c,l=gat(); foam(c,l,40,10,(74,66,104),.55); foam(c,l,100,4,(176,170,205),.85); g=Image.new('RGBA',c.size); d=ImageDraw.Draw(g); a=np.asarray(l); m=(a[...,0]>205)&(a[...,2]>235)&(a[...,3]>200)&(a[...,1]<200); o=(a[...,0]>235)&(a[...,1]>120)&(a[...,1]<235)&(a[...,2]<140)&(a[...,3]>200)
    c.alpha_composite(l)
    for mk,col,st in ((m,(190,140,255),1.25),(o,(255,150,40),1.35)):
        k=Image.fromarray((mk*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(26)).point(lambda v:min(255,int(v*st*3))); c.paste(Image.new('RGBA',c.size,col+(255,)),(0,0),k.point(lambda v:int(v*.55)))
        k=Image.fromarray((mk*255).astype(np.uint8)); c.paste(l,(0,0),k)
    shells(c,[(180,500,0),(140,512,14),(222,512,-14)]); craft(c,248,590); return c
P=[flag().convert('RGB'),train().convert('RGB'),sub().convert('RGB')]; o=Image.new('RGB',(W*3+40,H),'#17181c')
for i,p in enumerate(P): o.paste(p,(i*(W+20),0)); p.save(f'/tmp/bs/scene{i}.png')
o=o.resize((o.width*2//3,o.height*2//3),Image.LANCZOS); o.save(sys.argv[1],quality=92); print(o.size)
