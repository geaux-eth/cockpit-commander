# /tmp/ae (aethershoot.py) -> art/aether/*.webp for the game, already at the size they're shown (the one scale): 3 px a game pixel; islands 2 px. Prints the cell sizes for game.js
import json,os,sys,math,numpy as np,cv2; from PIL import Image
sys.path.insert(0,'/home/claude/cockpit-commander/tools/aether'); from preview import fade
R='/home/claude/cockpit-commander/'; D=R+'art/aether/'; ZT,ZP,ZM,ZF=.495,.51,.5,.9; C={}
L=lambda n,i=0:Image.open(f'/tmp/ae/{n}_{i}.png').convert('RGBA')
def rz(im,z,w=0,h=0):
    a=np.asarray(im).astype(np.float32)/255; a=a.copy(); a[...,:3]*=a[...,3:]; w=w or round(im.width*z/6)*6; h=h or round(im.height*z/6)*6; a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); a[...,:3]/=np.maximum(a[...,3:],.01); return Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8))
def save(o,n,q=82): o.save(D+n+'.webp',quality=q,method=6); print(n,o.size,os.path.getsize(D+n+'.webp')//1000,'kB')
def sheet(n,N,cols,z,out,q=82,crop=None):
    A=[L(n,i) for i in range(N)]
    if crop: W,H=A[0].size; x0,y0=(W-crop*30)//2,(H-crop*30)//2; A=[a.crop((x0,y0,W-x0,H-y0)) for a in A]
    a=[rz(m,z) for m in A]; w,h=a[0].size; o=Image.new('RGBA',(w*cols,h*-(-N//cols))); [o.paste(m,(i%cols*w,i//cols*h)) for i,m in enumerate(a)]; C[out]=(w//3,h//3); save(o,out,q)
sheet('atw',6,3,ZT,'tow'); sheet('apl',1,1,ZP,'pl'); sheet('aplF',8,4,ZP,'plF'); sheet('aplB',8,4,ZP,'plB'); sheet('aplg',24,6,ZP,'pg',80,14); sheet('abl',1,1,ZP,'pb'); sheet('ams',3,3,ZM,'ms'); sheet('amr',24,6,ZM,'mr',80,12)
sheet('tcore',1,1,ZF,'t'); sheet('thot',1,1,ZF,'th'); sheet('tgun',24,6,ZF,'tg',78,11); sheet('tbig',24,6,ZF,'tb',78,10); sheet('tcr',6,3,ZF,'tc'); sheet('tgate',9,3,ZF*.82,'tq',80,20); sheet('tbl',1,1,ZF,'tr')
# arms and what's left of them, cropped to what's there; offsets are from the middle of the fortress picture
off={}
for n,o in (('tarm','ta'),('tbrk','tk')):
    for i in range(4):
        im=rz(L(n,i),ZF); b=im.getbbox(); b=(b[0]//3*3,b[1]//3*3,-(-b[2]//3)*3,-(-b[3]//3)*3); m=im.crop(b); save(m,f'{o}{i}'); off[f'{o}{i}']=[round((b[0]-im.width/2)/3,1),round((b[1]-im.height/2)/3,1),m.width//3,m.height//3]
for n in 'i0 i1 i2 i3 i4 i5 i6'.split(): im=fade(L(n),n); w,h=round(im.width*2/3/2)*2,round(im.height*2/3/2)*2; m=rz(im,1,w,h); C[n]=(w//2,h//2); save(m,n,80)
# the beam: burning light with a ragged edge and one ink line, four drawings, each 256 long and seamless
w,h=768,132; r=np.random.RandomState(8); O=Image.new('RGBA',(w,h*4))
def ns(cy,cx): q=r.rand(int(h/cy)+3,int(w/cx)).astype(np.float32); q=np.hstack([q,q,q]); g=cv2.resize(q,(w*3,h),interpolation=cv2.INTER_CUBIC); return g[:,w:2*w]
Y=np.abs(np.arange(h)-h/2)[:,None]
for f in range(4):
    n=ns(30,64)*.5+ns(16,24)*.34+ns(9,12)*.2-.5; d=1-Y/33+n*.62; o=np.zeros((h,w,4),np.float32); gl=np.clip(1-Y/62,0,1)**1.6*np.ones((1,w)); o[...,:3]=(255,74,30); o[...,3]=gl*120
    e=cv2.dilate((np.hstack([d,d,d])>0).astype(np.uint8),cv2.getStructuringElement(2,(7,7)))[:,w:2*w]; o[e>0]=(70,16,8,255)
    for t,c in ((0,(214,44,16)),(.3,(255,96,26)),(.52,(255,186,84)),(.72,(255,247,222))): o[d>t]=c+(255,)
    o=cv2.GaussianBlur(np.hstack([o]*3),(0,0),.8)[:,w:2*w]; O.paste(Image.fromarray(np.clip(o,0,255).astype(np.uint8),'RGBA'),(0,h*f))
save(O,'beam',82)
print(json.dumps(C)); print(json.dumps(off))
