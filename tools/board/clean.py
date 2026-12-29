# takes the blank notes and loose pins off the cork: the grain comes from the clean middle, the light from what's round each spot, so no patch shows
import numpy as np; from PIL import Image,ImageDraw,ImageFilter; from scipy.ndimage import gaussian_filter as gf
def clean(f0,f1,box,holes,src,sig,fe):
    a=np.asarray(Image.open(f0).convert('RGB'),float).copy(); x0,y0,x1,y1=box; c=a[y0:y1,x0:x1]; h,w=c.shape[:2]; M=Image.new('L',(w,h),0); d=ImageDraw.Draw(M)
    for q in holes: d.rounded_rectangle([q[0]-x0,q[1]-y0,q[2]-x0,q[3]-y0],fe*2,fill=255)
    m=np.asarray(M,float)/255; k=1-m; bl=lambda z:np.stack([gf(z[...,i],sig) for i in range(3)],-1); L=np.zeros_like(c); W=np.zeros((h,w,1))
    for q in (sig,sig*2.2,sig*5,sig*12):   # light from close by where there is some, from further off where there isn't
        g1=gf(k,q)[...,None]; b1=np.stack([gf(c[...,i]*k,q) for i in range(3)],-1)/(g1+1e-9); u=np.clip((g1-.12)/.3,0,1)*(1-W); L+=b1*u; W+=u
    low=L/(W+1e-9); low=np.stack([gf(low[...,i],sig*.5) for i in range(3)],-1)
    sx0,sy0,sx1,sy1=src; g=a[sy0:sy1,sx0:sx1]; g=g-np.stack([gf(g[...,i],sig*.6) for i in range(3)],-1); gh,gw=g.shape[:2]; T=np.block([[[g],[g[:,::-1]]],[[g[::-1]],[g[::-1,::-1]]]]) if 0 else np.concatenate([np.concatenate([g,g[:,::-1]],1),np.concatenate([g[::-1],g[::-1,::-1]],1)],0); T=np.tile(T,(h//T.shape[0]+2,w//T.shape[1]+2,1))[:h,:w]
    s=gf(m,fe*.5)[...,None]; s=np.maximum(s,m[...,None]*(gf(m,fe*.5)[...,None]>.5)); a[y0:y1,x0:x1]=c*(1-s)+(low+T)*s; Image.fromarray(a.clip(0,255).astype('uint8')).save(f1)
B='/home/claude/bd/'; R=lambda x0,y0,x1,y1:(round(130+x0/4),round(380+y0/4),round(130+x1/4),round(380+y1/4))
clean(B+'room0.png',B+'room1.png',R(290,118,1294,925),[R(*q) for q in((300,140,445,360),(315,618,372,678),(298,740,438,882),(500,800,605,888),(895,138,1055,238),(1045,122,1182,252),(1150,222,1294,350),(1195,355,1294,520),(980,775,1100,890),(1100,688,1294,906))],R(520,300,880,740),7,3)
clean(B+'cork0.png',B+'cork1.png',(254,196,948,664),[(780,196,874,296),(858,254,948,356),(818,520,948,664),(254,540,326,650),(320,540,358,622)],(400,250,760,560),14,5)
a=Image.open(B+'room1.png').crop((130,380,500,640)).resize((1480,1040)); b=Image.open(B+'cork1.png').crop((180,140,1020,760)); S=Image.new('RGB',(1480,1680)); S.paste(a,(0,0)); S.paste(b,(0,1050)); S.save('/tmp/rm.jpg')
