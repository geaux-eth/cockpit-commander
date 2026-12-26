import sys,json,numpy as np
from PIL import Image,ImageDraw
V=json.load(open('views.json')); A=json.load(open('align.json')); B=json.load(open('bare.json')); R='/home/claude/cockpit-commander/art/refs/turnarounds/'
A['Ghost'].update(s=8.0,ox=-176,oy=146-4); A['Beaver'].update(s=10.0,ox=-84,oy=-20)
def axis(k):   # x (sheet) of the body's middle in the front, side and back views: the feet / torso middle
    o=[]
    for j in(0,2,4): x,y,w,h=V[k][j]; o.append(x+w/2)
    return o
def ruler(k,views=(0,2,4),f=.5,W=1000,ax=None):
    a=Image.open(R+k+'.png').convert('RGB'); q=A[k]; s=q['s']; ax=ax or axis(k); S=Image.new('RGB',(int(W*f)*len(views)+512,int(1024*f)),'white')
    for n,j in enumerate(views):
        y=V[k][1][1]-3; X0=ax[n]-W/2/s; Y0=y-q['oy']/s; c=a.transform((int(W*f),int(1024*f)),Image.AFFINE,(1/f/s,0,X0,0,1/f/s,Y0),Image.BICUBIC); d=ImageDraw.Draw(c)
        for t in range(-W//2,W//2,50): X=(t+W/2)*f; d.line([(X,0),(X,1024*f)],fill=(255,0,0) if t%250==0 else ((90,150,90) if t%100==0 else (190,215,190)))
        for t in range(0,1024,50): d.line([(0,t*f),(W*f,t*f)],fill=(255,0,0) if t%250==0 else ((90,150,90) if t%100==0 else (190,215,190)))
        for t in range(-W//2,W//2,100): d.text(((t+W/2)*f+1,1),str(t),fill=(0,0,200))
        for t in range(0,1024,100): d.text((1,t*f),str(t),fill=(0,0,200))
        S.paste(c,(int(W*f)*n,0))
    p=Image.open(f'p/{B[k]}.png').convert('RGB').resize((512,512),Image.LANCZOS); d=ImageDraw.Draw(p)
    for t in range(0,1024,50): c=(255,0,0) if t%250==0 else ((60,130,60) if t%100==0 else (170,205,170)); d.line([(t/2,0),(t/2,512)],fill=c); d.line([(0,t/2),(512,t/2)],fill=c)
    for t in range(0,1024,100): d.text((t/2+1,1),str(t),fill=(0,0,200)); d.text((1,t/2),str(t),fill=(0,0,200))
    S.paste(p,(int(W*f)*len(views),0)); return S
if __name__=='__main__':
    json.dump(A,open('align.json','w'))
    I=[ruler(k) for k in sys.argv[1:]]; S=Image.new('RGB',(I[0].width,sum(i.height for i in I))); y=0
    for i in I: S.paste(i,(0,y)); y+=i.height
    S.save('v.png'); print(S.size,{k:axis(k) for k in sys.argv[1:]})
