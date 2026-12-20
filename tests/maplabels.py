import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
NAMES={'swamp':'GLOOMWATER','castle':'AETHERIS','vortex':'THE VORTEX','factory':'PRODESTA','fjord':'THE FROZEN DAGGERS','canyon':'CRYING SUN CANYON','forest':'TIMBERWATCH','meadow':'MAPLE MEADOW','mushroom':'AGARICA','home':'EASTWAY AIRFIELD'}
RECT={'swamp':(68,176,106,49),'castle':(428,188,119,50),'vortex':(1035,131,117,54),'factory':(907,239,110,50),'fjord':(62,360,115,51),'canyon':(715,375,116,48),'forest':(1042,452,112,51),'meadow':(54,512,112,51),'mushroom':(470,521,115,51),'home':(327,705,143,53)}
# plates the edge finder misreads (clouds, road): centre, width, height, tilt in close-up pixels
FIX={'vortex':(1094,161,112,46,-6.0),'home':(399,733,138,46,-3.5)}
FONT='/home/claude/fonts/graduate.ttf'; INK=(72,48,28,235)
def geom(a,x,y,w,h):
    pad=max(3,int(h*.15)); sub=a[y-pad:y+h+pad, x:x+w].astype(int)
    r,g,b=sub[...,0],sub[...,1],sub[...,2]
    m=(r>200)&(g>155)&(b>95)&(b<175)&(r-b>55)&(r-b<135)
    xs=[];tops=[];bots=[]
    for j in range(int(w*.18),int(w*.82)):
        col=np.nonzero(m[:,j])[0]
        if len(col)>h*.4: xs.append(j); tops.append(col.min()); bots.append(col.max())
    kt=np.polyfit(xs,tops,1); kb=np.polyfit(xs,bots,1)
    yt=np.polyval(kt,w/2)+y-pad; yb=np.polyval(kb,w/2)+y-pad
    return x+w/2,(yt+yb)/2,w,yb-yt,math.degrees(math.atan((kt[0]+kb[0])/2))
def fit(text,W,H):
    ws=text.split(' '); opts=[[text]]
    if len(ws)>1:
        if text.startswith('THE ') and len(ws)>=3: opts.append(['THE '+ws[1],' '.join(ws[2:])])
        opts.append([ws[0],' '.join(ws[1:])]); opts.append([' '.join(ws[:-1]),ws[-1]])
    best=None
    for lines in opts:
        for s in range(40,4,-1):
            f=ImageFont.truetype(FONT,s); wsz=[f.getbbox(l)[2]-f.getbbox(l)[0] for l in lines]; lh=f.getbbox('AG')[3]-f.getbbox('AG')[1]
            if max(wsz)<=W and lh*len(lines)+(len(lines)-1)*lh*.4<=H:
                if not best or s>best[0]: best=(s,lines)
                break
    return best
def label(src,out,scale,off):
    im=Image.open(src).convert('RGBA'); a=np.asarray(im.convert('RGB'))
    for k,(x,y,w,h) in RECT.items():
        if k in FIX: cx,cy,rw,rh,ang=FIX[k]; cx=cx*scale+off[0]; cy=cy*scale+off[1]; rw*=scale; rh*=scale
        else: cx,cy,rw,rh,ang=geom(a,round(x*scale+off[0]),round(y*scale+off[1]),round(w*scale),round(h*scale))
        s,lines=fit(NAMES[k],rw*0.80,rh*0.60)
        f=ImageFont.truetype(FONT,s); lh=f.getbbox('AG')[3]-f.getbbox('AG')[1]
        L=Image.new('RGBA',(int(rw*1.5),int(rh*2)),(0,0,0,0)); d=ImageDraw.Draw(L)
        tot=lh*len(lines)+(len(lines)-1)*lh*.4; y0=L.height/2-tot/2
        for j,l in enumerate(lines):
            bb=f.getbbox(l); d.text((L.width/2-(bb[2]+bb[0])/2, y0+j*lh*1.4-bb[1]),l,font=f,fill=INK)
        L=L.rotate(-ang,resample=Image.BICUBIC,expand=True)
        im.alpha_composite(L,(int(round(cx-L.width/2)),int(round(cy-L.height/2+rh*.05))))
    im.convert('RGB').save(out,quality=95)
label('/home/claude/art/_mapClose.png','/home/claude/art/mapClose_labels.png',1,(0,0))
label('/home/claude/art/_wallMap.png','/home/claude/art/wallMap_labels.png',0.492,(159.6,313.9))
