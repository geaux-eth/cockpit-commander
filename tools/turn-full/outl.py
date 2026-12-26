# Drawn outline of each part, from a plain Nibble of the kind: centre + radius in 96 directions (picture pixels) -> outl.json
import cv2,json,numpy as np,sys
import os,subprocess
NB=96
def get(n):
    f=f'p/{n}.png'
    if not os.path.exists(f): open(f,'wb').write(subprocess.run(['curl','-s','-m','40',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{n}.png'],capture_output=True).stdout)
# kind: picture, {part: (seeds, [directions to skip, degrees: 0 right, 90 down])}
S=json.load(open('seeds.json'))
def region(im,seeds,extra=0):
    ink=(im.max(2)<TH).astype(np.uint8); free=(1-ink).astype(np.uint8); n,l=cv2.connectedComponents(free,connectivity=4); m=np.zeros(ink.shape,np.uint8)
    for x,y in seeds:
        yy,xx=np.nonzero(l[max(0,y-14):y+15,max(0,x-14):x+15]); 
        if not len(yy): print('NO FREE',x,y); continue
        i=np.argmin((yy-min(y,14))**2+(xx-min(x,14))**2); y=max(0,y-14)+yy[i]; x=max(0,x-14)+xx[i]; m|=(l==l[y,x]).astype(np.uint8)
    m=cv2.copyMakeBorder(m,60,60,60,60,cv2.BORDER_CONSTANT); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(19,19))); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); m[:]=0; cv2.drawContours(m,c,-1,1,-1); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); return m[60:-60,60:-60]
def radii(m,skip,ctr=None):
    M=cv2.moments(m,True); cx,cy=ctr or (M['m10']/M['m00'],M['m01']/M['m00']); H,W=m.shape; r=[]
    for i in range(NB):
        a=i/NB*2*np.pi; t=np.arange(0,1200,1.0); x=cx+np.cos(a)*t; y=cy+np.sin(a)*t; ok=(x>=0)&(x<W-1)&(y>=0)&(y<H-1); v=np.zeros(len(t),bool); v[ok]=m[y[ok].astype(int),x[ok].astype(int)]>0; k=np.nonzero(v)[0]; e=k.max() if len(k) else 0
        d=i/NB*360; out=not ok[min(e+4,len(t)-1)] or any((a0<=d<=a1) or (a0<=d-360<=a1) for a0,a1 in skip); r.append(None if out else round(float(e),1))
    return dict(c=[round(cx,1),round(cy,1)],r=r)
def cols(m):
    xs=np.nonzero(m.any(0))[0]; x0,x1=int(xs[0]),int(xs[-1]); t=[];b=[]
    for i in range(NB):
        c=int(round(x0+(x1-x0)*i/(NB-1))); c=int(xs[np.argmin(np.abs(xs-c))]); y=np.nonzero(m[:,c])[0]; t.append(int(y[0])); b.append(int(y[-1]))
    return dict(x=[x0,x1],t=t,b=b,c=[0,0],r=[])
if __name__=='__main__':
    O={}
    for k,v in S.items():
        get(v['id']); im=cv2.imread(f"p/{v['id']}.png")[:,:,:3]; TH=v.get('ink',75); im=cv2.resize(im,(1024,1024),interpolation=cv2.INTER_AREA); O[k]={}; vis=im.copy()
        for n,p in v['parts'].items():
            J=im if 'id' not in p else cv2.resize((get(p['id']),cv2.imread(f"p/{p['id']}.png")[:,:,:3])[1],(1024,1024),interpolation=cv2.INTER_AREA)
            if 's' in p: m=region(J,p['s'])
            elif 'e' in p: m=cv2.ellipse(np.zeros((1024,1024),np.uint8),(p['e'][0],p['e'][1]),(p['e'][2],p['e'][3]),p['e'][4] if len(p['e'])>4 else 0,0,360,1,-1)
            else:
                m=cv2.fillPoly(np.zeros((1800,1800),np.uint8),[np.array(p['p'],np.int32)+350],1); O[k][n]=radii(m,p.get('skip',[]),[q+350 for q in p['c']] if 'c' in p else None); O[k][n]['c']=[round(q-350,1) for q in O[k][n]['c']]
            if 'p' not in p: O[k][n]=cols(m) if p.get('col') else radii(m,p.get('skip',[]),p.get('c')); q=O[k][n]; col=[(255,0,255),(0,140,0),(255,0,0),(0,0,255),(0,200,255)][len(O[k])%5]
            for i,r in enumerate(q['r']):
                if r: cv2.circle(vis,(int(q['c'][0]+r*np.cos(i/NB*2*np.pi)),int(q['c'][1]+r*np.sin(i/NB*2*np.pi))),5,col,-1)
        if len(sys.argv)>1 and k in sys.argv[1:]: cv2.imwrite(f'o_{k}.png',cv2.resize(vis,(640,640),interpolation=cv2.INTER_AREA))
    json.dump(O,open('outl.json','w')); open('outl.js','w').write('export const OUTL='+json.dumps(O,separators=(',',':'))+';')
