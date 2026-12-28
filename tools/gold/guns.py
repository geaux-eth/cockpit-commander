# golden cannons: the finished cannon pictures with only the guns turned to gold -> art/gold/*.webp
import numpy as np,os
from PIL import Image,ImageDraw,ImageFilter
from look import g
from gilt import R,ss
O='/home/claude/cockpit-commander/art/gold/'; os.makedirs(O,exist_ok=True)
S=960/610
P={'cG3':[[(48,285),(120,250),(215,190),(262,190),(255,150),(330,128),(452,165),(448,235),(352,262),(352,292),(240,350),(205,372),(170,345),(172,318),(100,332),(60,328)]],
   'cBG3':[[(106,322),(150,280),(205,250),(208,192),(262,186),(360,205),(428,222),(420,288),(388,300),(320,332),(312,380),(262,398),(236,362),(200,378),(166,358),(160,335),(118,350)],[(110,0),(172,0),(222,12),(220,52),(188,52),(140,42),(112,22)]]}
def gold(a,mask):
    f=a[...,:3].astype(np.float32)/255; r,gg,b=f[...,0],f[...,1],f[...,2]; l=.3*r+.59*gg+.11*b; mx=f.max(2); sat=(mx-f.min(2))/np.maximum(mx,1e-3)
    red=ss(.18,.3,r-gg)*ss(.45,.6,sat)*(1-ss(.0,.12,gg-b)); k=ss(.11,.2,l)*np.maximum(1-ss(.30,.40,sat),ss(.07,.12,r-gg))*(1-red)*(1-ss(.0,.04,b-r))*mask; v=np.clip(l,1e-3,1)**.62
    G=np.stack([np.interp(v,[q[0] for q in R],[q[1][c] for q in R]) for c in range(3)],-1); o=a.copy(); o[...,:3]=a[...,:3]*(1-k[...,None])+G*k[...,None]; return o
def m(im,polys,s=1.):
    M=Image.new('L',im.size,0); d=ImageDraw.Draw(M); [d.polygon([(x*s,y*s) for x,y in p],fill=255) for p in polys]; return np.asarray(M.filter(ImageFilter.GaussianBlur(2)),np.float32)/255
out={}
for k in P: im=g(k); out[k.replace('3','4')]=Image.fromarray(gold(np.array(im),m(im,P[k],S)))
im=g('turR3'); out['turR4']=Image.fromarray(gold(np.array(im),np.ones((im.height,im.width),np.float32)))
for t in(1,2,3):
    im=g(f'parkB{t}g3'); print(t,im and im.size)
    if im: q=im.width/610; out[f'parkB{t}g4']=Image.fromarray(gold(np.array(im),m(im,[[(255,66),(322,78),(322,106),(300,106),(258,92)]],q)))
for k,i in out.items(): i.save(O+k+'.webp',quality=92,method=6)
w=Image.new('RGB',(1240,1240),'#998')
for n,k in enumerate(('cG4','cBG4','turR4','parkB3g4')): i=out[k].copy(); i.thumbnail((610,420)); w.paste(i,((n%2)*620,(n//2)*430),i)
w=w.crop((0,0,1240,860)); w.save('/tmp/s.jpg',quality=92)
