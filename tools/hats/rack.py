# the hat rack with three pegs a board (GEAUX, Dec 29): takes his own drawings apart (wall, boards, pegs) and puts them back wider apart
import cv2,numpy as np
R='/home/claude/cockpit-commander/art/office/'
def cleanboard(im,x0,x1,y0,y1,pegs,L,Rr,feather):   # copy wood from beside each peg over it
    b=im[y0:y1,x0:x1].astype('float32').copy(); src=b.copy(); regs=[(p-L-x0,p+Rr-x0) for p in pegs]
    for i,(a,c) in enumerate(regs):
        w=c-a; nxt=(regs[i+1][0] if i+1<len(regs) else None)
        s0,s1=(c,nxt) if nxt else (regs[i-1][1],a)
        if i%2: s0,s1=(regs[i-1][1],a)
        g=src[:,s0:s1]; g=g[:,::-1] ; g=cv2.resize(g,(w+2*feather,b.shape[0]),interpolation=cv2.INTER_CUBIC)
        m=np.ones(w+2*feather,'float32'); r=np.linspace(0,1,feather+2)[1:-1]; m[:feather]=r; m[-feather:]=r[::-1]; m=m[None,:,None]
        q=b[:,a-feather:c+feather]; b[:,a-feather:c+feather]=q*(1-m)+g*m
    return b
def rr(h,w,r): m=np.zeros((h*4,w*4),np.uint8); r*=4; H,W=h*4,w*4; cv2.rectangle(m,(r,0),(W-r,H),255,-1); cv2.rectangle(m,(0,r),(W,H-r),255,-1); [cv2.circle(m,(x,y),r,255,-1) for x in(r,W-r) for y in(r,H-r)]; return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)/255.
def shade(c,mask,dx,dy,s,k): m=cv2.GaussianBlur(np.roll(np.roll(mask,dy,0),dx,1),(0,0),s)[...,None]; return c*(1-m*k*np.array([1.05,1.,.92],'float32'))
def put(c,p,m,x,y): h,w=m.shape; q=c[y:y+h,x:x+w]; c[y:y+h,x:x+w]=q*(1-m[...,None])+p*m[...,None]
def pegcut(im,cx,cy,k):   # knob centre, scale against the close-up's peg
    P=np.array([(-24,14),(-17,18),(16,21),(4,104),(-3,124),(-14,134),(-28,138),(-44,133),(-56,118),(-57,104),(-52,88)],float)*k
    x0,y0=int(cx-64*k),int(cy-34*k); w,h=int(100*k),int(178*k); m=np.zeros((h*4,w*4),np.uint8)
    cv2.fillPoly(m,[((P+[cx-x0,cy-y0])*4).astype(int)],255); cv2.circle(m,(int((cx-x0)*4),int((cy-y0)*4)),int(30*k*4),255,-1)
    return im[y0:y0+h,x0:x0+w].astype('float32'),cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)/255.,(cx-x0,cy-y0)
def assemble(c,boards,peg,S,sh):
    p,pm,(ox,oy)=peg
    for (b,x,y,pegs,ky) in boards:
        h,w=b.shape[:2]; m=rr(h,w,max(2,int(16*S))); F=np.zeros(c.shape[:2],'float32'); F[y:y+h,x:x+w]=m; c[:]=shade(c,F,int(8*S),int(26*S),16*S,.34*sh); put(c,b,m,x,y)
        F[:]=0
        for q in pegs: xx,yy=int(round(q-ox)),int(round(ky-oy)); F[yy:yy+pm.shape[0],xx:xx+pm.shape[1]]=np.maximum(F[yy:yy+pm.shape[0],xx:xx+pm.shape[1]],pm)
        B=np.zeros_like(F); B[y:y+h,x:x+w]=m; c[:]=shade(c,cv2.GaussianBlur(F,(0,0),1),int(24*S),int(14*S),7*S,.45)*B[...,None]+c*(1-B[...,None])
        for q in pegs: put(c,p,pm,int(round(q-ox)),int(round(ky-oy)))
# ---- close-up, 1536 wide
im=cv2.imread(R+'rack_close.png'); PX=[405,597,790,982,1175]; HH=1469; NP=(409,755,1101); K1,K2=235,800
A,B_,C=im[0:200],im[496:632],im[912:1020]
def norm(s,ref): lo=lambda a:cv2.GaussianBlur(a.astype('float32'),(0,0),60); return s.astype('float32')*(ref/np.maximum(lo(s).mean(0,keepdims=True),1))
ref=cv2.GaussianBlur(im.astype('float32'),(0,0),60)[90:110].mean(0,keepdims=True)
seq=[A,B_,C,C[::-1],B_[::-1],A[::-1],A,B_,C,C[::-1],B_[::-1],A[::-1]]; wall=norm(seq[0],ref); f=26
for s in seq[1:]:
    s=norm(s,ref); r=np.linspace(0,1,f,dtype='float32')[:,None,None]; wall=np.vstack([wall[:-f],wall[-f:]*(1-r)+s[:f]*r,s[f:]])
wall=wall[:HH].copy(); grad=np.linspace(1.03,.95,HH)[:,None,None]; wall*=grad
post=np.vstack([im,im[417:417+HH-1024]]).astype('float32'); wall[:,1306:]=post[:,1306:]; lf=np.vstack([im,im[::-1][:HH-1024]]).astype('float32'); wall[:,:184]=lf[:,:184]
b1=cleanboard(im,250,1260,265,434,PX,60,40,12); b2=cleanboard(im,254,1264,690,859,PX,60,40,12)
def screw(b,x,y,r,x2):
    yy,xx=np.mgrid[-r-2:r+3,-r-2:r+3]; m=np.clip(r+1-np.hypot(xx,yy),0,1).astype('float32')[...,None]; g=b[y-r-2:y+r+3,x-r-2:x+r+3].copy(); b[y-r-2:y+r+3,x2-r-22:x2+r+23]=b[y-r-2:y+r+3,x2-r-22-90:x2+r+23-90]; q=b[y-r-2:y+r+3,x2-r-2:x2+r+3]; q[:]=q*(1-m)+g*m
screw(b1,54,81,16,962); screw(b2,52,81,16,962)
peg=pegcut(im,790,241,1.); c=wall
assemble(c,[(b1,250,K1+24,NP,K1),(b2,252,K2+24,NP,K2)],peg,1.,1.)
cv2.imwrite('close.png',c.clip(0,255).astype('uint8'))
# ---- the same rack in the room picture, 864 wide
o=cv2.imread('/tmp/o/o.png'); k=315.12/1536; RX,RY=430.08,128*2.4; q=o.astype('float32'); X0,X1,Y0,Y1=484,697,408,562
top=q[396:406,X0:X1].mean(0); bot=q[563:573,X0:X1].mean(0); n=Y1-Y0; t=np.linspace(0,1,n)[:,None,None]; fill=top[None]*(1-t)+bot[None]*t
hp=q-cv2.GaussianBlur(q,(0,0),5); tex=np.vstack([hp[360:404,X0:X1],hp[360:404,X0:X1][::-1],hp[564:600,X0:X1],hp[564:600,X0:X1][::-1]])[:n]; pl=(fill-cv2.GaussianBlur(fill,(0,0),5)); fill=fill+np.clip(tex-tex.mean(0,keepdims=True),-9,9)
q[Y0:Y1,X0:X1]=fill
RP=[516,555.5,595.5,634.5,673.5]; rb1=cleanboard(o,488,689,421,457,[int(v) for v in RP],13,8,3); rb2=cleanboard(o,488,689,519,554,[int(v) for v in RP],13,8,3)
sz=(int(1010*k),35); rb1=cv2.resize(rb1,sz,interpolation=cv2.INTER_AREA); rb2=cv2.resize(rb2,sz,interpolation=cv2.INTER_AREA)
rp=pegcut(o,595.5,415,.2); np_=[RX+v*k for v in NP]
assemble(q,[(rb1,int(RX+250*k),int(RY+(K1+24)*k),np_,RY+K1*k),(rb2,int(RX+252*k),int(RY+(K2+24)*k),np_,RY+K2*k)],rp,.2,1.)
cv2.imwrite('room.png',q.clip(0,255).astype('uint8')); print('pegs room',np_,RY+K1*k,RY+K2*k)
z=cv2.resize(q[255:665,465:715].clip(0,255).astype('uint8'),None,fx=3.58,fy=3.58,interpolation=cv2.INTER_CUBIC); d=c[:, 150:1400].clip(0,255).astype('uint8'); cv2.imwrite('see.png',np.hstack([d,cv2.copyMakeBorder(z,0,max(0,HH-z.shape[0]),10,0,cv2.BORDER_CONSTANT)[:HH]]))
