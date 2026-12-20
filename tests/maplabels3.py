import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont
FONT='/home/claude/fonts/graduate.ttf'; INK=(72,48,28,235)
PL=Image.open('/home/claude/art/map3/plateS_c.png').rotate(-6.0,resample=Image.BICUBIC,expand=True)
PL=PL.crop(PL.getbbox())
SC=1.25; S=24   # one plate scale and one letter size for every name (map pixels on the 1536 x 1024 map)
LBL={'THE VORTEX':(431,123,-2),'AETHERIS':(675,269,2),'THE FROZEN DAGGERS':(1287,370,-3),'TIMBERWATCH':(739,434,3),'PRODESTA':(234,483,-2),'AGARICA':(803,548,-3),'MAPLE MEADOW':(1152,576,2),'EASTWAY AIRFIELD':(955,778,-2),'CRYING SUN CANYON':(560,745,3),'GLOOMWATER':(228,877,-3)}
def area(p):
    q=np.array(p).astype(int); c=(q[...,0]>190)&(q[...,1]>145)&(q[...,2]>85)&(q[...,0]-q[...,2]>45)&(q[...,3]>200)
    rows=np.nonzero(c.sum(1)>c.shape[1]*.6)[0]; cols=np.nonzero(c.sum(0)>c.shape[0]*.4)[0]
    return cols.min(),rows.min(),cols.max(),rows.max()
def lines_for(name):
    w=name.split(' ')
    if len(w)==1: return [name]
    if len(w)==2: return w
    if name.startswith('THE '): return ['THE '+w[1],' '.join(w[2:])]
    return [' '.join(w[:-1]),w[-1]]
def widen(p,W2):
    W,H=p.size
    if W2<=W: return p
    a,b=int(W*.27),int(W*.36); strip=p.crop((a,0,b,H)); add=W2-W; half=add//2
    out=Image.new('RGBA',(W2,H),(0,0,0,0))
    l=p.crop((0,0,int(W*.36),H)); m=p.crop((int(W*.36),0,int(W*.64),H)); r=p.crop((int(W*.64),0,W,H))
    x=0; out.alpha_composite(l,(x,0)); x+=l.width
    f1=strip.resize((half,H)); out.alpha_composite(f1,(x,0)); x+=half
    out.alpha_composite(m,(x,0)); x+=m.width
    f2=strip.resize((add-half,H)); out.alpha_composite(f2,(x,0)); x+=add-half
    out.alpha_composite(r,(x,0)); return out
def plate(name,tilt):
    p=PL.resize((round(PL.width*SC),round(PL.height*SC)),Image.LANCZOS)
    ls=lines_for(name); f=ImageFont.truetype(FONT,S if len(ls)==1 else round(S*.86)); tw=max(f.getbbox(l)[2]-f.getbbox(l)[0] for l in ls)
    if len(ls)==2: p=p.resize((p.width,round(p.height*1.22)),Image.LANCZOS)   # a two-line plate is a little taller, so both lines sit under the pin
    x0,y0,x1,y1=area(p); pad=p.width*.07; need=tw+2*pad-(x1-x0)
    if need>0: p=widen(p,p.width+int(need)+1); x0,y0,x1,y1=area(p)
    lh=f.getbbox('AG')[3]-f.getbbox('AG')[1]; tot=lh*len(ls)+(len(ls)-1)*lh*.45
    clear=(y1-y0)*.16; cy=y0+clear+(y1-y0-clear)/2; d=ImageDraw.Draw(p)
    for j,l in enumerate(ls):
        b=f.getbbox(l); d.text(((x0+x1)/2-(b[2]+b[0])/2, cy-tot/2+j*lh*1.45-b[1]),l,font=f,fill=INK)
    return p.rotate(tilt,resample=Image.BICUBIC,expand=True)
def build(src,out,scale=1.0,off=(0,0)):
    m=Image.open(src).convert('RGBA')
    for name,(x,y,t) in LBL.items():
        p=plate(name,t)
        if scale!=1: p=p.resize((max(1,round(p.width*scale)),max(1,round(p.height*scale))),Image.LANCZOS)
        X=x*scale+off[0]; Y=y*scale+off[1]
        sh=Image.new('RGBA',p.size,(30,20,10,0)); sh.putalpha(p.getchannel('A').point(lambda v:int(v*.28)))
        m.alpha_composite(sh,(int(X-p.width/2+2*scale),int(Y-p.height/2+3*scale)))
        m.alpha_composite(p,(int(X-p.width/2),int(Y-p.height/2)))
    m.convert('RGB').save(out,quality=95)
if __name__=='__main__': build(sys.argv[1],sys.argv[2])
