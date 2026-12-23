"""Recut the explosion, smoke and dust frames from GEAUX's original sheets (Dec 18), piece by piece instead of by grid cell (Dec 23: grid cuts chopped
frames and let the next frame's art in, and four chips that never moved marked out a square round every explosion). Fire and smoke only; loose parts are separate
sprites that fly off. Writes art/fx2/*.png and puts them into master.html. Usage: fx_recut.py"""
import cv2, numpy as np, glob, os, re, base64, sys
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); O=f'{R}/art/fx2'; os.makedirs(O,exist_ok=True); U='/mnt/user-data/uploads/'
def load(n):
    a=cv2.imread(glob.glob(U+n+'*')[0]).astype(np.float32); b,g,r=a[...,0],a[...,1],a[...,2]; key=np.minimum(r,b)-g
    al=np.clip((225-key)/170,0,1); al[key>200]=0; al[key<45]=1; k=np.array([250,5,250],np.float32); c=np.clip((a-k*(1-al[...,None]))/np.maximum(al[...,None],.05),0,255)
    pk=(np.minimum(c[...,0],c[...,2])-c[...,1]>18)&(al<1); c[pk]=c[pk]*0+np.array([12,12,12])   # edge pixels are black outline, never pink
    n_,l,st,_=cv2.connectedComponentsWithStats((al>.35).astype(np.uint8)); return c,al,l,st
def take(S,boxes,cx,cy,W,H,sc=1.,cut=None):
    c,al,l,st=S; m=np.zeros(al.shape,np.uint8)
    for x,y in boxes:
        i=min((i for i in range(1,len(st)) if st[i][4]>60),key=lambda i:abs(st[i][0]-x)+abs(st[i][1]-y)); assert abs(st[i][0]-x)+abs(st[i][1]-y)<14,(x,y,st[i]); m|=(l==i).astype(np.uint8)
    m=cv2.dilate(m,np.ones((3,3),np.uint8)); a=al*m; col=c.copy()
    if cut is not None:   # a chip overlaps the cloud here: use the mirrored curve from the other side of the same cloud instead
        ax,poly=cut; k=np.zeros_like(m); cv2.fillPoly(k,[np.array(poly,np.int32)],1); w=al.shape[1]; X=np.arange(w); src=np.clip(2*ax-X,0,w-1); k=k>0
        a=np.where(k,a[:,src],a); col=np.where(k[...,None],col[:,src],col)
        body=(a>.5).astype(np.uint8); ring=(body>0)&(cv2.erode(body,np.ones((8,8),np.uint8))==0)&(cv2.dilate(k.astype(np.uint8),np.ones((15,15),np.uint8))>0); ring[:,ax-30:]=False; col=np.where(ring[...,None],10,col)   # close the outline where the two meet
    M=np.float32([[sc,0,W/2-cx*sc],[0,sc,H/2-cy*sc]]); f=cv2.INTER_LANCZOS4 if sc>1 else cv2.INTER_AREA; p=cv2.warpAffine((col*a[...,None]).astype(np.float32),M,(W,H),flags=f); q=np.clip(cv2.warpAffine(a.astype(np.float32),M,(W,H),flags=f),0,1); q[q<.02]=0
    e=max(q[0].max(),q[-1].max(),q[:,0].max(),q[:,-1].max()); assert e==0,('touches the edge',boxes,e)
    return np.dstack([np.clip(p/np.maximum(q[...,None],.02),0,255),q*255]).round().astype(np.uint8)
out={}
B=load('0daffb52'); C3=(762,[(650,190),(700,190),(728,212),(736,252),(650,252)]); C4=(1078,[(955,196),(1000,196),(1014,214),(1018,250),(955,250)])
SM=[([(113,124)],167,175,None),([(393,109)],458,170,None),([(666,82)],763,164,C3),([(976,70)],1078,161,C4),([(1309,75)],1401,161,None),([(1625,83),(1747,137)],1710,161,None),([(1956,190),(1959,106)],2010,166,None)]
for i,(bx,x,y,cut) in enumerate(SM): out[f'boomS{i+1}']=take(B,bx,x,y,310,310,1.,cut)
for i,(bx,x,y,cut) in enumerate(SM):
    if i in (2,3,4,5): out[f'boomB{i+1}']=take(B,bx,x,y,310,310,1.42,cut)
out['boomB1']=take(B,[(57,429)],159,525,310,310); out['boomB2']=take(B,[(325,419)],432,520,310,310); out['boomB7']=take(B,[(1903,473),(2004,559),(2080,508),(1971,408)],2015,508,310,310)
out['part1']=take(B,[(2063,394)],2106,443,140,140); D=load('1a993c32')
K=load('6db82ad5'); DU=load('eb839536')
def near(S,x0,y0,x1,y1): return [(int(q[0]),int(q[1])) for q in S[3][1:] if q[4]>60 and x0<=q[0]+q[2]/2<x1 and y0<=q[1]+q[3]/2<y1]
def center(S,bx): q=[min(S[3][1:],key=lambda r:abs(r[0]-x)+abs(r[1]-y)) for x,y in bx]; return (min(r[0] for r in q)+max(r[0]+r[2] for r in q))/2,(min(r[1] for r in q)+max(r[1]+r[3] for r in q))/2
for i,(x,y) in enumerate([(370,394),(610,353),(882,325),(1210,338)]): out[f'smokeD{i+2}']=take(K,near(K,x-5,300,x+280 if i==3 else x+290 if i==2 else x+225 if i==1 else x+160,600),*center(K,near(K,x-5,300,x+280 if i==3 else x+290 if i==2 else x+225 if i==1 else x+160,600)),296,296)
for i,(x0,x1) in enumerate([(190,360),(495,795),(870,1235),(1300,1650),(1725,2010)]): bx=near(DU,x0,390,x1,724); cx,cy=[(272,551),(653,551),(1063,544),(1452,551),(1874,549)][i]; out[f'dust{i+1}']=take(DU,bx,cx,cy,434,362)
if '--list' in sys.argv:
    for n,S in (('K',K),('Dust',load('eb839536')),('D',D)): print(n,sorted([tuple(int(v) for v in s) for s in S[3][1:] if s[4]>60],key=lambda q:(q[1]//200,q[0])))
for k,im in out.items(): cv2.imwrite(f'{O}/{k}.png',im)
def sheet(p):
    ks=[f'boom{t}{i}' for t in 'SB' for i in range(1,8)]; S=np.zeros((640,7*318,3),np.uint8); S[:]=(160,150,16)
    for j,k in enumerate(ks): im=out[k]; a=im[...,3:]/255.; y,x=(j//7)*318+4,(j%7)*318+4; S[y:y+310,x:x+310]=(im[...,:3]*a+S[y:y+310,x:x+310]*(1-a)).astype(np.uint8)
    cv2.imwrite(p,S)
    ks=[f'smokeD{i}' for i in range(2,6)]+[f'dust{i}' for i in range(1,6)]; S=np.zeros((380,sum(out[k].shape[1] for k in ks),3),np.uint8); S[:]=(90,140,90); x=0
    for k in ks: im=out[k]; a=im[...,3:]/255.; h,w=im.shape[:2]; S[:h,x:x+w]=(im[...,:3]*a+S[:h,x:x+w]*(1-a)).astype(np.uint8); x+=w
    cv2.imwrite(p.replace('.png','2.png'),cv2.resize(S,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
sheet('/home/claude/shots/boom_new.png')

# into the game: same names, same scale (a frame's width is still one sheet cell)
import io; from PIL import Image
M=f'{R}/master.html'; t=open(M).read(); i=t.index('const SPR_SRC'); j=t.index('const ART_Q'); mid=t[i:j]
for k,im in out.items():
    o=io.BytesIO(); Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGRA2RGBA)).save(o,'WEBP',quality=90,method=6); u='data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
    q=re.compile(r'("%s": ")data:image/webp;base64,[A-Za-z0-9+/=]+(")'%k); n=len(q.findall(mid))
    if n==1: mid=q.sub(lambda m:m.group(1)+u+m.group(2),mid)
    else: assert n==0 and k=='part1',(k,n); z=re.compile(r'("debris5": "data:image/webp;base64,[A-Za-z0-9+/=]+")'); assert len(z.findall(mid))==1; mid=z.sub(lambda m:m.group(1)+', "part1": "'+u+'"',mid)
open(M,'w').write(t[:i]+mid+t[j:]); print('put',len(out),'pictures in the game')
