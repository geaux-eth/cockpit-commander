# /tmp/dg, /tmp/dg2 (bossshoot.py) -> art/daggers/*.webp. Every cell is 3 px a game pixel at the size it's shown (Z), anchor in the middle
import glob,os,numpy as np,cv2; from PIL import Image
D='/home/claude/cockpit-commander/art/daggers/'; ZS=.72; ZR=.56; ZT=.58; ZC=.6
def L(n,i=0):
    for d in ('/tmp/dg/','/tmp/dg2/'):
        if os.path.exists(f'{d}{n}_{i}.png'): return Image.open(f'{d}{n}_{i}.png').convert('RGBA')
def rz(im,z):
    a=np.asarray(im).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; w,h=round(im.width*z/6)*6,round(im.height*z/6)*6; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],.01); return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def save(o,n,q=84): o.save(D+n+'.webp',quality=q,method=6); print(n,o.size,os.path.getsize(D+n+'.webp')//1000,'kB')
def sheet(n,N,cols,z,out,cr=0,q=84):
    a=[rz(L(n,i),z) for i in range(N)]; a=[i.crop(((i.width-cr*3)//2,(i.height-cr*3)//2,(i.width+cr*3)//2,(i.height+cr*3)//2)) if cr else i for i in a]; w,h=a[0].size; o=Image.new('RGBA',(w*cols,h*-(-N//cols)))
    for i,m in enumerate(a): o.paste(m,(i%cols*w,i//cols*h))
    print('cell',w/3,h/3,end=' '); save(o,out,q)
sheet('dkgun',24,6,ZS,'gun'); sheet('dktur',24,6,ZS,'tur'); sheet('dgcg',24,6,ZC,'cg'); sheet('dgraid',28,7,ZR,'raid',116,76); sheet('dgshl',5,5,ZT,'shl')
for n,z,o in (('dkA',ZS,'hullA'),('dkB',ZS,'hullB'),('dkpit',ZS,'pit'),('dksail',ZS,'sail'),('dktub',ZS,'tub'),('dkring',ZS,'ring'),('dghull',ZT,'ship'),('dgrock',ZC,'rock')): im=rz(L(n),z); print('cell',im.width/3,im.height/3,end=' '); save(im,o)
# the wreck of a deck: soot round every crater
im=rz(L('dkC'),ZS); a=np.asarray(im).astype(np.float32); h,w=a.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; r=np.random.RandomState(4); nz=sum(cv2.resize(r.rand(int(h/c)+2,int(w/c)+2).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*k for c,k in((60,.55),(24,.3),(10,.15)))
s=np.zeros((h,w),np.float32); P=lambda x,z:(w/2+x*30*ZS,h/2+(z+1)*30*ZS*.9135-1.7*30*ZS*.4067)
for x,z,q in((0,12.9,7),(0,-1,7),(3.4,4.9,4.4),(-3.9,-4.4,4.2),(.6,-19.6,5)): cx,cy=P(x,z); s=np.maximum(s,1-np.hypot(xx-cx,(yy-cy)/.9)/(q*30*ZS))
s=np.clip((s+(nz-.5)*.9)*3.2,0,1); s=np.round(s*3)/3; bone=(a[...,0]>205)&(a[...,1]>190)&(a[...,2]>150); s=s*(1-bone); s=cv2.GaussianBlur(s,(0,0),1.1); a[...,:3]*=(1-.62*s[...,None])*np.array([1,1,1.]); a[...,:3]*=.93; save(Image.fromarray(np.clip(a,0,255).astype(np.uint8)),'hullC')
# water breaking round a hull: three drawings that take turns
def foam(al,n,out,sc=.5,wake=0,pad=.0):
    al=cv2.resize(al,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA); p=26; al=np.pad(al,p); h,w=al.shape
    d1,d2=cv2.GaussianBlur(al,(0,0),4.2),cv2.GaussianBlur(al,(0,0),9); o=Image.new('RGBA',(w*n,h)); Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    ys=np.where(al.max(1)>.5)[0]; y0,y1=ys[0],ys[-1]; cx=w/2
    for i in range(n):
        r=np.random.RandomState(20+i); z=cv2.resize(r.rand(h//9+2,w//9+2).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC); m=np.maximum(np.clip((d1+(z-.5)*.3-.34)*12,0,1)*.9,np.clip((d2+(z-.5)*.24-.19)*9,0,1)*.42)
        m=cv2.GaussianBlur(m,(0,0),.6); g=(np.dstack([m*0+236,m*0+246,m*0+248,m*255])).astype(np.uint8); o.paste(Image.fromarray(g),(w*i,0))
    print('foam cell (game px)',w/3/sc,h/3/sc,end=' '); save(o,out,78)
A=lambda im:np.asarray(im)[...,3].astype(np.float32)/255
K=A(rz(L('dkC'),ZS)); K[int(P(0,24)[1]):]=0; K=K*(1-np.clip((np.hypot(xx-w/2,(yy-P(0,14)[1])*.72)-7.2*30*ZS)/3,0,1)*(yy>P(0,14)[1])); foam(K,3,'foamK',.4); foam(A(rz(L('dgraid',12),ZR)),3,'foamR',.6); foam(A(rz(L('dghull'),ZT)),3,'foamT',.6)

for n,o in (('mbombU','bombU'),('mbombD','bombD')): im=Image.open(f'/tmp/bs/{n}_0.png').convert('RGBA'); im=im.crop(im.getbbox()); a=np.asarray(im).astype(np.float32); a[...,:3]=np.clip(a[...,:3]*1.22,0,255); save(Image.fromarray(a.astype(np.uint8)),o)
