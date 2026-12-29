# THE MEMOS ON THE BULLETIN BOARD (GEAUX, Dec 29, 10:00 am: "they just need to be memos, but memos in a specific style per thing"). Drawn the way the notes on his board are drawn: thick dark outline, a light inner edge, stained corners, a curl, and his own pins.
# paper = the game's own orders paper; plane = his clan aircraft sheet; photo = his campaign map; the gun's line drawing = the Ground Crew gun (gun.py). 4 px here = 1 px of the close-up's 1200. -> art/board/m_*.webp
import numpy as np,math,random,os; from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops,ImageOps
B='/home/claude/bd/'; A='/home/claude/cockpit-commander/art/'; O=A+'board/'; os.makedirs(O,exist_ok=True); INK=(38,28,22)
G=lambda r:ImageFilter.GaussianBlur(r); font=lambda n,z:ImageFont.truetype(B+n+'.ttf',z)
src=Image.open(B+'ui_UIK_n_orders.png').convert('RGB').crop((60,60,460,590))
def noise(w,h,cell,rs): n=rs.rand(max(2,h//cell+2),max(2,w//cell+2)); return np.asarray(Image.fromarray((n*255).astype('uint8')).resize((w,h),Image.BICUBIC),float)/255
def sheet(W,H,seed,col,torn=0,bow=.012,curl=.2,folds=(),stain=.13,pad=40):
    rs=np.random.RandomState(seed); w,h=W+2*pad,H+2*pad; c=[(0,0),(W,0),(W,H),(0,H)]; c=[(x+pad+rs.uniform(-8,8),y+pad+rs.uniform(-8,8)) for x,y in c]; P=[]
    for i in range(4):
        (x0,y0),(x1,y1)=c[i],c[(i+1)%4]; L=math.hypot(x1-x0,y1-y0); nx,ny=(y1-y0)/L,-(x1-x0)/L; b=rs.uniform(-1,1)*bow*L; n=int(L/9); wob=np.convolve(rs.randn(n+12),np.ones(9)/9,'same')[6:6+n]; j=rs.randn(n)
        for k in range(n):
            t=k/n; o=b*4*t*(1-t)+(wob[k]*2.2 if not torn else wob[k]*torn*2.3+j[k]*torn*.16)*min(1,8*t,8*(1-t)); P.append((x0+(x1-x0)*t+nx*o,y0+(y1-y0)*t+ny*o))
    if torn:   # a couple of real nicks
        for q in rs.choice(len(P),4,replace=False): cx,cy=w/2,h/2; x,y=P[q]; d=math.hypot(cx-x,cy-y); P[q]=(x+(cx-x)/d*torn*3.6,y+(cy-y)/d*torn*3.6)
    m=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in P],fill=255); m=m.resize((w,h),Image.LANCZOS)
    t=src.resize((w,h),Image.LANCZOS) if W<H else src.rotate(90,expand=1).resize((w,h),Image.LANCZOS); t=np.asarray(t,float); t=t/t.mean((0,1)); p=t**1.25*np.array(col,float)
    y,x=np.mgrid[0:h,0:w]; d=np.minimum(np.minimum(x-pad,W+pad-x)/W,np.minimum(y-pad,H+pad-y)/H); N=noise(w,h,90,rs)*.6+noise(w,h,34,rs)*.4
    cor=np.maximum.reduce([1-np.hypot((x-a)/W,(y-b)/H)/.42 for a,b in((pad,pad),(w-pad,pad),(pad,h-pad),(w-pad,h-pad))]).clip(0,1); v=cor*1.15+(N-.5)*.75-.52; st=(v*7).clip(0,1)*.45+np.exp(-((v-.045)/.022)**2)*.45+cor**2*.35; p*=1-stain*st[...,None]*np.array([.7,1,1.35]); p*=(1.035-.1*((x/w*.4+y/h*.6)))[...,None]
    for ax,f in folds:
        q=(x-pad)/W if ax=='x' else (y-pad)/H; q=(q-f)*(W if ax=='x' else H)+noise(w,h,60,rs)*5-2.5; p*=(1-.2*np.exp(-(q/2.6)**2)-.075*np.exp(-((q-16)/16)**2))[...,None]; p+=(26*np.exp(-((q+6)/3)**2))[...,None]
    im=Image.fromarray(p.clip(0,255).astype('uint8')); return im,m,pad,P,curl
def printed(im,layer,rs,wear=.25):   # ink on paper: soaks in (multiply) and is worn in places
    a=np.asarray(layer.getchannel('A'),float)/255; w,h=im.size; g=noise(w,h,3,rs)*.55+noise(w,h,9,rs)*.45; a*=1-wear*.8*((g-.62)*9).clip(0,1); p=np.asarray(im,float); c=np.asarray(layer.convert('RGB'),float); return Image.fromarray((p*(1-a[...,None])+p*c/255*a[...,None]).clip(0,255).astype('uint8'))
def finish(im,m,pad,P,curl,name,pins,line=10,cc=(92,58,36)):
    w,h=im.size; er=m.filter(ImageFilter.MinFilter(9)).filter(G(1)); rim=ImageChops.subtract(m.filter(ImageFilter.MinFilter(15)),m.filter(ImageFilter.MinFilter(27))).filter(G(4)); im=Image.composite(Image.blend(im,Image.new('RGB',im.size,(255,244,208)),.5),im,rim)
    d=ImageDraw.Draw(im)
    if curl:   # the lifted corner, bottom right, as on his notes
        W,H=w-2*pad,h-2*pad; z=curl*min(W,H); a=(w-pad-z*1.25,h-pad-8); b=(w-pad-8,h-pad-z); c=(w-pad-z*.28,h-pad-z*.3); q=[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in np.linspace(0,1,60)]
        cm=Image.new('L',im.size,0); ImageDraw.Draw(cm).polygon(q+[(w,h-pad-z),(w,h),(a[0],h)],fill=255); sh=ImageChops.subtract(cm.filter(G(16)),cm); im=Image.composite(Image.eval(im,lambda v:int(v*.72)),im,sh); im=Image.composite(Image.blend(im,Image.new('RGB',im.size,(255,240,200)),.2),im,cm); d=ImageDraw.Draw(im)
        for i in range(59): r=1.2+4.2*math.sin(math.pi*i/59); x,y=q[i]; d.ellipse((x-r,y-r,x+r,y+r),fill=cc)
    ol=ImageChops.subtract(m.filter(G(1)),m.filter(ImageFilter.MinFilter((line+6)|1)).filter(G(1.2))); im=Image.composite(Image.new('RGB',im.size,INK),im,ol.point(lambda v:min(255,int(v*1.25)))); out=im.convert('RGBA'); out.putalpha(m); 
    for k,x,y,z in pins:   # his pins
        px,py=PIN[k]; r=48; q=PS.crop((px-r,py-r,px+r,py+r)).convert('RGBA'); a=Image.new('L',(384,384),0); ImageDraw.Draw(a).ellipse((8,8,376,376),fill=255); q.putalpha(a.resize((96,96),Image.LANCZOS)); q=q.resize((round(96*z),)*2,Image.LANCZOS); X,Y=round(pad+x*(w-2*pad)-q.width/2),round(pad+y*(h-2*pad)-q.height/2)
        s=Image.new('L',out.size,0); ImageDraw.Draw(s).ellipse((X+2,Y+16,X+q.width+2,Y+q.height+16),fill=95); al=out.getchannel('A'); dk=Image.new('RGBA',out.size,(60,36,20,255)); dk.putalpha(ImageChops.multiply(s.filter(G(3)),al)); out.alpha_composite(dk); out.alpha_composite(q,(X,Y))
    out=out.crop(out.getbbox()); out.save(B+name+'.png'); k=.5; sm=out.convert('RGBa').resize((round(out.width*k),round(out.height*k)),Image.LANCZOS).convert('RGBA'); sm.save(O+name+'.webp',quality=90,method=6); print(name,out.size,os.path.getsize(O+name+'.webp')); return out
PS=Image.open(B+'pins4.png').convert('RGB'); PIN={'red':(105,113),'yellow':(391,141),'blue':(230,253),'green':(101,651)}
def text(d,xy,s,f,c,anchor='mm',sp=0,W=None):
    if W: # stretch letterspacing so the word fills W
        ws=[f.getlength(q) for q in s]; sp=(W-sum(ws))/max(1,len(s)-1)
    ws=[f.getlength(q)+sp for q in s]; x=xy[0]-(sum(ws)-sp)/2 if anchor[0]=='m' else xy[0]
    for q,v in zip(s,ws): d.text((x,xy[1]),q,font=f,fill=c,anchor='l'+anchor[1]); x+=v
def rough(l,rs,am=1.6):   # hand-set edges: nudge the drawing a hair
    a=np.asarray(l); h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w]; dx=(noise(w,h,14,rs)-.5)*2*am; dy=(noise(w,h,14,rs)-.5)*2*am; return Image.fromarray(a[(y+dy).round().astype(int).clip(0,h-1),(x+dx).round().astype(int).clip(0,w-1)])
def squig(d,x,y,w,rs,c=(120,96,72),t=6):   # the pencilled lines on his notes
    n=40; a=rs.uniform(-3,3); 
    for i in range(n): r=t/2*(math.sin(math.pi*min(1,(i+4)/n*1.1))**.5 if i<n-3 else .4); X=x+w*i/n; Y=y+a*math.sin(i/n*3.1)+rs.uniform(-.5,.5); d.ellipse((X-w/n,Y-r,X+w/n,Y+r),fill=c)
def bounties():
    W,H=960,1320; rs=np.random.RandomState(3); im,m,p,P,c=sheet(W,H,5,(226,190,130),torn=9,curl=0,stain=.24,folds=(('y',.5),)); l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l); K=(52,32,20,255); cx=p+W/2
    text(d,(cx,p+165),'WANTED',font('ultra',158),K,W=W-190); d.rectangle((p+80,p+272,p+W-80,p+284),fill=K); d.rectangle((p+80,p+294,p+W-80,p+298),fill=K)
    x0,y0,x1,y1=p+100,p+335,p+W-100,p+980; d.rectangle((x0,y0,x1,y1),outline=K,width=9); d.rectangle((x0+18,y0+18,x1-18,y1-18),outline=K,width=3)
    text(d,(cx,p+1130),'BOUNTIES',font('ultra',120),K,W=W-190); d.rectangle((p+80,p+1030,p+W-80,p+1034),fill=K); d.rectangle((p+80,p+1044,p+W-80,p+1056),fill=K); d.rectangle((p+80,p+1218,p+W-80,p+1226),fill=K)
    im=printed(im,rough(l,rs),rs,.3)
    # the plane from his sheet, printed in brown and red
    s=Image.open(A+'clans/clan_aircraft_v1.png').convert('RGB'); q=np.asarray(s.crop((25,150,430,460)),float); key=(q[...,0]>150)&(q[...,2]>150)&(q[...,1]<120); al=Image.fromarray((~key*255).astype('uint8')).filter(ImageFilter.MinFilter(3)); k=1.62; sz=(round(405*k),round(310*k)); al=al.resize(sz,Image.LANCZOS); q=Image.fromarray(q.astype('uint8')).resize(sz,Image.LANCZOS); g=np.asarray(ImageOps.autocontrast(q.convert('L'),1),float)/255; r=np.asarray(q,float); red=((r[...,0]-r[...,1]-55)/60).clip(0,1)
    C=(np.array([58,36,22])*(1-g[...,None])+np.array([255,246,220])*g[...,None]); C=C*(1-red[...,None]*.8)+np.array([196,72,48])*(.55+.45*g[...,None])*red[...,None]*.8+0; z=Image.fromarray(C.clip(0,255).astype('uint8')).convert('RGBA'); z.putalpha(al)
    L=Image.new('RGBA',im.size,(0,0,0,0)); D2=ImageDraw.Draw(L)
    for i in range(24):  # engraved sky behind it
        y=y0+42+i*25; a=rs.uniform(0,60); D2.line((x0+34+a,y,x1-34-rs.uniform(0,60),y),fill=(120,84,52,120),width=3)
    im=printed(im,L,rs,.3); L=Image.new('RGBA',im.size,(0,0,0,0)); L.alpha_composite(z,(round(cx-z.width/2),round((y0+y1)/2-z.height/2))); hl=Image.new('RGBA',im.size,(228,196,140,255)); hl.putalpha(L.getchannel('A').filter(ImageFilter.MaxFilter(17))); b=im.convert('RGBA'); b.alpha_composite(hl); im=printed(b.convert('RGB'),L,rs,.18); return finish(im,m,p,P,c,'m_bounties',[('red',.5,.03,1.15)],9)
def crew():
    W,H=1200,840; rs=np.random.RandomState(8); im,m,p,P,c=sheet(W,H,11,(84,112,122),curl=.2,stain=.1,folds=(('x',.5),('y',.5))); b=np.asarray(im,float); w,h=im.size; wn=(noise(w,h,40,rs)*.5+noise(w,h,9,rs)*.5-.5)*16; im=Image.fromarray((b+wn[...,None]).clip(0,255).astype('uint8')); T=(232,238,226)
    l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    for i in range(1,20): d.line((p+i*60,p+20,p+i*60,p+H-20),fill=T+(34,),width=2)
    for i in range(1,14): d.line((p+20,p+i*60,p+W-20,p+i*60),fill=T+(34,),width=2)
    d.rectangle((p+44,p+44,p+W-44,p+H-44),outline=T+(230,),width=5)
    g=Image.open(B+'gun.png').convert('RGBA'); k=840/g.width; lum=np.asarray(g.convert('L'),float); a=np.asarray(g.getchannel('A'),float)/255; ln=Image.fromarray(((1-lum/255).clip(0,1)*a*255).astype('uint8')).filter(ImageFilter.MaxFilter(3)).resize((840,round(g.height*k)),Image.LANCZOS).point(lambda v:min(255,int(v*1.5))); fl=Image.fromarray((a*255).astype('uint8')).resize(ln.size,Image.LANCZOS).point(lambda v:int(v*.12)); X,Y=p+218,p+60
    q=Image.new('RGBA',ln.size,T+(255,)); q.putalpha(fl); l.alpha_composite(q,(X,Y)); q.putalpha(ln); l.alpha_composite(q,(X,Y)); d=ImageDraw.Draw(l); e=T+(220,)
    yb=Y+ln.height; d.line((p+130,Y+10,p+130,yb-30),fill=e,width=4); [d.line((p+112,y,p+148,y),fill=e,width=4) for y in (Y+10,yb-30)]; [d.polygon([(p+130,y),(p+120,y+s*24),(p+140,y+s*24)],fill=e) for y,s in((Y+10,1),(yb-30,-1))]
    cxw,cyw=X+840*.541,Y+ln.height*.527; d.ellipse((cxw-120,cyw-120,cxw+120,cyw+120),outline=T+(90,),width=3); 
    d.line((p+44,p+H-178,p+W-44,p+H-178),fill=e,width=5); text(d,(p+W/2-20,p+H-108),'GROUND CREW',font('Panel',132),T+(250,),W=W-250)
    l=rough(l,rs,1.2); al=np.asarray(l.getchannel('A'),float)*(1-.3*((noise(w,h,4,rs)-.66)*6).clip(0,1)); l.putalpha(Image.fromarray(al.astype('uint8'))); o=im.convert('RGBA'); o.alpha_composite(l); return finish(o.convert('RGB'),m,p,P,c,'m_crew',[('yellow',.045,.06,1.0),('yellow',.955,.06,1.0)],cc=(34,50,58))
def patrol():
    W,H=820,1010; rs=np.random.RandomState(4); im,m,p,P,c=sheet(W,H,21,(240,222,178),curl=.2); l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l)
    for i in range(13): y=p+300+i*56; d.line((p+16,y,p+W-16,y),fill=(110,146,160,150),width=4)
    d.line((p+112,p+16,p+112,p+H-16),fill=(188,84,66,170),width=5); text(d,(p+W/2+44,p+196),'PATROL',font('Typed',176),(48,34,26,255),W=W-250); im=printed(im,l,rs,.15)
    f=font('Typed',176); d=ImageDraw.Draw(im)
    for i,w in enumerate((.62,.7,.5,.66,.58)): squig(d,p+146,p+746+i*56-20 if i<4 else p+950,(W-200)*w,rs)
    # a photograph from the air, clipped on, with the red pencil ring
    ph=Image.open(B+'ph4.png').convert('RGB').resize((560,448),Image.LANCZOS); ph=Image.blend(ph,Image.new('RGB',ph.size,(222,205,170)),.28); fl=Image.open(B+'ftr.png'); fl=fl.crop(fl.getbbox()); fl=fl.resize((290,round(290*fl.height/fl.width)),Image.LANCZOS); ph.paste(fl,(40,18),fl); ph=ph.crop((10,0,540,392)).convert('L'); ph=ImageOps.autocontrast(ph,1); a=np.asarray(ph,float)/255; a=a**.9; C=np.array([44,38,34])*(1-a[...,None])+np.array([236,226,200])*a[...,None]+(np.random.RandomState(1).randn(*a.shape)*5)[...,None]; ph=Image.fromarray(C.clip(0,255).astype('uint8')); F=Image.new('RGB',(ph.width+56,ph.height+56),(246,238,214)); F.paste(ph,(28,28)); D3=ImageDraw.Draw(F); D3.rectangle((28,28,F.width-28,F.height-28),outline=(60,48,40),width=3)
    E=Image.new('RGBA',(F.width+16,F.height+16),INK+(255,)); E.paste(F,(8,8)); E=E.rotate(-5,Image.BICUBIC,expand=1); X,Y=round(p+W/2-E.width/2+46),p+278; s=Image.new('L',im.size,0); s.paste(E.getchannel('A').point(lambda v:v*110//255),(X+10,Y+16)); im=Image.composite(Image.eval(im,lambda v:int(v*.55)),im,s.filter(G(5))); im.paste(E,(X,Y),E)
    for a,tx,ty in((-38,X+12,Y+46),(34,X+E.width-150,Y+4)):
        t=Image.new('RGBA',(150,46),(233,214,160,225)); q=ImageDraw.Draw(t); q.rectangle((0,0,149,45),outline=(120,92,58,255),width=4); [q.line((x,6,x+3,40),fill=(205,180,124,160),width=3) for x in(40,82,120)]; t=t.rotate(a,Image.BICUBIC,expand=1); im.paste(t,(tx-40,ty-30),t)
    return finish(im,m,p,P,c,'m_patrol',[('green',.5,.05,1.15)])
def rescue():
    W,H=1000,740; rs=np.random.RandomState(6); im,m,p,P,c=sheet(W,H,31,(232,196,116),curl=.22,folds=(('x',.34),('x',.67)),stain=.16); l=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(l); K=(62,40,22,255)
    text(d,(p+W/2,p+140),'TELEGRAM',font('alfa-slab-one',72),K,W=W-420); [d.rectangle((p+44,y,p+W-44,y+t),fill=K) for y,t in((p+196,8),(p+212,3))]; im=printed(im,rough(l,rs),rs,.25)
    for i,(s,x,a) in enumerate((('PILOT DOWN AT SEA',62,-.8),('SEND THE HELICOPTER',62,.6))):   # typed tape, pasted on in strips
        f=font('Typed',56); w=round(f.getlength(s)+44); t=Image.new('RGBA',(w,76),(250,240,212,255)); dd=ImageDraw.Draw(t); dd.rectangle((0,0,w-1,75),outline=(96,72,50,255),width=4); dd.text((22,41),s,font=f,fill=(40,28,22,255),anchor='lm'); t=t.rotate(a,Image.BICUBIC,expand=1); q=(p+x,p+244+i*90); im.paste((190,150,76),(q[0]+5,q[1]+8,q[0]+5+t.width,q[1]+8+t.height),t.getchannel('A')); im.paste(t,q,t)
    s=Image.new('RGBA',(760,220),(0,0,0,0)); d=ImageDraw.Draw(s); R=(186,44,30,255); d.rounded_rectangle((8,8,752,212),18,outline=R,width=14); text(d,(380,116),'RESCUE',font('Panel',190),R,W=640); s=rough(s,rs,2); s=s.rotate(4,Image.BICUBIC,expand=1); L=Image.new('RGBA',im.size,(0,0,0,0)); L.alpha_composite(s,(p+108,p+428)); im=printed(im,L,rs,.35)
    return finish(im,m,p,P,c,'m_rescue',[('blue',.5,.05,1.15)])
if __name__=='__main__':
    R=[f() for f in(bounties,crew,patrol,rescue)]; S=Image.new('RGB',(2500,2500),(198,140,86)); S.paste(R[0],(20,20),R[0]); S.paste(R[1],(1150,20),R[1]); S.paste(R[2],(60,1420),R[2]); S.paste(R[3],(1150,1100),R[3]); S.save('/tmp/mm.png'); S.resize((1500,1500),Image.LANCZOS).save('/tmp/mm.jpg',quality=92)
