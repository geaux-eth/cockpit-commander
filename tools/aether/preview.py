# Aetheris before it's built: every enemy and TONITRUS at the game's one scale, over the real sky -> one picture for GEAUX
import sys,math,numpy as np; sys.path.insert(0,'/tmp'); from PIL import Image,ImageDraw,ImageFont,ImageFilter; from fortc import fort,L
R='/home/claude/cockpit-commander/art/'; K=3; W,H=360,640
def fade(im,n):   # the water breaks up into mist before it reaches the clouds
    a=np.asarray(im).astype(np.float32).copy(); b=(a[...,2]>a[...,0]+14)&(a[...,2]>150); h=a.shape[0]; ys=np.where(b.any(1))[0]
    if n in('i1','i2','i3') and len(ys): y0,y1=ys.min(),ys.max(); f=np.clip((y1-np.arange(h))/((y1-y0)*.75),0,1)[:,None]; a[...,3]=np.where(b,a[...,3]*f,a[...,3])
    return Image.fromarray(a.astype(np.uint8))
def rz(im,z): return im.resize((max(1,round(im.width*z)),max(1,round(im.height*z))),Image.LANCZOS)
def put(c,i,x,y,sh=None):
    X,Y=round(x*K-i.width/2),round(y*K-i.height/2)
    if sh: dx,dy,bl,al=sh; l=Image.new('RGBA',c.size); m=Image.new('RGBA',i.size,(30,42,60,255)); m.putalpha(i.split()[3].point(lambda v:int(v*al))); l.paste(m,(X+dx*K,Y+dy*K)); c.alpha_composite(l.filter(ImageFilter.GaussianBlur(bl*K)))
    l=Image.new('RGBA',c.size); l.paste(i,(X,Y)); c.alpha_composite(l)
def sky(n,off): g=Image.open(R+f'grounds/ae{n}.webp').convert('RGBA').resize((1200,3360),1); c=Image.new('RGBA',(W*K,H*K)); c.paste(g,(-60,-off*K)); return c
isl=lambda n:fade(L(n),n)
ZT,ZP,ZM,ZF=.495,.51,.5,.9
def tower(c,x,y,h): put(c,rz(L('atw',h),ZT),x,y-0)
def plat(c,x,y,g,ph=0,z=ZP):
    b=rz(L('apl'),z); put(c,b,x,y,(34,46,5,.3)); put(c,rz(L('aplg',g),z),x,y-6*z)
    for i in range(4): a=i*1.5708+.785; put(c,rz(L('abl').rotate(ph+i*31),z),x+math.sin(a)*63*z,y+math.cos(a)*63*z*.913-7*z)
def mir(c,x,y,g,z=ZM): put(c,rz(L('ams'),z),x,y,(34,46,5,.3)); put(c,rz(L('amr',g),z),x-0,y-4*z)
def beam(c,P,w=1.):
    for ww,cc,bl in ((17,(255,70,30,90),5),(9,(255,84,34,255),1.2),(4.6,(255,214,150,255),.6),(2,(255,255,240,255),.3)):
        l=Image.new('RGBA',c.size); d=ImageDraw.Draw(l); d.line([(x*K,y*K) for x,y in P],fill=cc,width=round(ww*w*K),joint='curve'); c.alpha_composite(l.filter(ImageFilter.GaussianBlur(bl*K/3)))
def plane(c,f,x,y,w,rot=180): i=Image.open(R+f).convert('RGBA'); i=rz(i,w*K/i.width).rotate(rot,expand=True,resample=Image.BICUBIC); put(c,i,x,y,(40,54,5,.3))
def fire(c,P):
    e=Image.open(R+'eShell.webp').convert('RGBA'); [put(c,rz(e,12*K/e.width),x,y) for x,y in P]
if __name__=='__main__':
    a=sky(0,260); 
    for n,x,y in (('i3',62,150),('i5',186,270),('i0',300,330),('i4',150,520),('i1',36,420)): put(a,isl(n),x,y+20,(26,60,9,.28))
    tower(a,300,284,3); tower(a,36,352,0); beam(a,[(300,264),(148,352)],.8); mir(a,148,356,21); beam(a,[(148,352),(120,640)],.8)
    plat(a,226,150,1,20); plat(a,96,70,2,50)
    for x,y in ((306,44),(334,80),(278,80)): plane(a,'duel/top4.webp',x,y,58)
    f=Image.open(R+'prop2/e1.png').convert('RGBA') if 0 else None
    fire(a,[(230,200),(222,220),(236,182),(112,112),(118,134)]); plane(a,'fighter-clean.webp',210,560,63,0)
    b=sky(1,40); put(b,isl('i6'),330,600,(26,60,9,.28)); put(b,isl('i4'),30,560,(26,60,9,.28)); t=rz(fort(),ZF); put(b,t,180,206,(44,90,10,.36)); fire(b,[(150,352),(166,372),(204,366),(228,340),(120,330),(262,372),(180,410)]); plane(b,'fighter-clean.webp',206,540,63,0)
    F=ImageFont.truetype('/home/claude/fonts/saira.ttf',44); o=Image.new('RGB',(W*K*2+30,H*K+90),'#efe4c8'); d=ImageDraw.Draw(o)
    for i,(c,s) in enumerate(((a,'THE WAY UP'),(b,'TONITRUS'))): o.paste(c.convert('RGB'),(i*(W*K+30),90)); d.text((i*(W*K+30)+24,18),s,font=F,fill='#3a2a1c')
    o.save('/tmp/ae_prev.jpg',quality=88)
