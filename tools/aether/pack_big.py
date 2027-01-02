# TONITRUS at 115 m (GEAUX, Jan 1, 10:04 pm): PU=60 aethershoot.py /tmp/aebig tcore thot tarm tbrk tbl tcr tgate tgun tbig -> art/aether. Sizes in the game are still given for 9 px a unit; TNZ makes it big. D = picture px per such px
import json,os,sys; sys.argv=['x']; src=open('/home/claude/cockpit-commander/tools/aether/pack.py').read(); i=src.index("sheet('atw'"); exec(src[:i].replace('/tmp/ae/','/tmp/aebig/'))
K=9/60
def put(n,N,cols,d,out,wl,hl,q=82):
    w,h=round(wl*d),round(hl*d); o=Image.new('RGBA',(w*cols,h*-(-N//cols)))
    for i in range(N):
        a=L(n,i); cw,ch=round(wl/K),round(hl/K); x,y=(a.width-cw)//2,(a.height-ch)//2; o.paste(rz(a.crop((x,y,x+cw,y+ch)),1,w,h),(i%cols*w,i//cols*h))
    save(o,out,q)
put('tcore',1,1,4.3,'t',270,324); put('thot',1,1,4.3,'th',270,324); put('tgun',24,6,3.7,'tg',100,100,80); put('tbig',24,6,3.7,'tb',90,90,80); put('tcr',6,3,4.0,'tc',108,144); put('tbl',1,1,4.3,'tr',144,144)
# the gate's gun was packed at .82 of the rest and keeps that size: 148 px = 20 units
import types; K=9/60*.82; put('tgate',9,3,3.9,'tq',148,148); K=9/60; off={}
for n,o in (('tarm','ta'),('tbrk','tk')):
    for i in range(4):
        a=L(n,i); b=a.getbbox(); m=rz(a.crop(b),1,round((b[2]-b[0])*K*4.3),round((b[3]-b[1])*K*4.3)); save(m,f'{o}{i}'); off[f'{o}{i}']=[round((b[0]-a.width/2)*K,1),round((b[1]-a.height/2)*K,1),round((b[2]-b[0])*K,1),round((b[3]-b[1])*K,1)]
json.dump(off,open('/home/claude/cockpit-commander/tools/aether/big_arms.json','w')); print(off)
