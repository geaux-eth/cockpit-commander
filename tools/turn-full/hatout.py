# every hat: pieces, outlines and a small label picture (0 none, 1 main, 2.. loose pieces, 250 hidden by an ear)
import json,cv2,numpy as np,glob,os,re
from outl import cols,radii
S=json.load(open('seeds.json')); K=json.load(open('outl.json')); KN=['Bear','Beaver','Cock','Gecko','Ghost','Gnome','Raccoon','Wolf']; O={}
os.makedirs('hats',exist_ok=True)
def poly(c): return cv2.fillPoly(np.zeros((1024,1024),np.uint8),[np.array([[c['c'][0]+(r or 0)*np.cos(i/96*2*np.pi),c['c'][1]+(r or 0)*np.sin(i/96*2*np.pi)] for i,r in enumerate(c['r'])],np.int32)],1)
def colm(c): return cv2.fillPoly(np.zeros((1024,1024),np.uint8),[np.array([[c['x'][0]+(c['x'][1]-c['x'][0])*i/95,t] for i,t in enumerate(c['t'])]+[[c['x'][0]+(c['x'][1]-c['x'][0])*i/95,t] for i,t in list(enumerate(c['b']))[::-1]],np.int32)],1)
def cls(n):
    for a,b in [('Pilot','pilot'),('Beanie','beanie'),('Backwards','bcap'),('Maaa','mohawk'),('Horns','horns'),('Halo','halo'),('Cowboy','cowboy'),('Bowler','bowler'),('Flower','flower'),('Crown','crown'),('Lump','lump'),('Glasses','face'),('Goggles','face'),('Opera','face'),('Bandages','band'),('McNibbles','mcn'),('Visor','visorhat'),('Newsboy','news'),('Chef','chef'),('Pirate','pirate'),('Propeller','prop'),('Captain','captain'),('Hard','hard'),('Bald','bald'),('Ice_Cream','ice'),('Sailor','sailor'),('Bee','hive'),('Cloak','hood'),('Bonnet','hood'),('Hood','hood')]:
        if a in n: return b
    if any(n.startswith(k+'_') for k in KN) or n=='No_Accessory': return 'steam' if 'Steam' in n else None
    return 'gsteam' if n=='Steam' else 'mush' if 'Mushroom' in n else 'gcap'
for f in sorted(glob.glob('hat/*.png')):
    n=os.path.basename(f)[:-4]; k=next((q for q in KN if n.startswith(q+'_')),'Gnome'); c=cls(n)
    if not c or c=='pilot': continue
    a=cv2.imread(f,-1); m=(a[:,:,3]>127).astype(np.uint8)
    if k=='Cock' and c in('horns','halo','mcn'): m[cv2.dilate(colm(K['Cock']['comb']),np.ones((9,9),np.uint8))>0]=0
    if n=='Dark_Magic': m[430:]=0
    if n=='Light_Magic': q=np.zeros_like(m); q[135:430,215:760]=1; m&=q
    if c=='lump':   # the bump is pink, the stars are yellow, the swirl is only motion lines
        rgb=a[:,:,2::-1].astype(int); ye=((rgb[:,:,0]>200)&(rgb[:,:,1]>150)&(rgb[:,:,2]<120)&(m>0)).astype(np.uint8); pk=((rgb[:,:,0]>190)&(rgb[:,:,1]<175)&(rgb[:,:,2]>90)&(m>0)).astype(np.uint8); E=lambda z,r:cv2.dilate(z,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(r,r))); pk=E(cv2.morphologyEx(pk,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),13); ye=E(cv2.morphologyEx(ye,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)),19)&(m|E(pk*0,3)); m=np.where(pk>0,1,ye).astype(np.uint8); PK=pk
    m=cv2.morphologyEx(cv2.copyMakeBorder(m,40,40,40,40,cv2.BORDER_CONSTANT),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)))[40:-40,40:-40]
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    if k=='Ghost':   # the white sticker edge belongs to the Ghost, not the hat
        wh=(a[:,:,:3].min(2)>236).astype(np.uint8); z=1-m
        for _ in range(22): z=np.maximum(z,cv2.dilate(z,np.ones((3,3),np.uint8))&wh)
        m=cv2.morphologyEx((m&(1-z)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
    if c not in('halo',):   # small holes are misses, not holes
        q,l,s,_=cv2.connectedComponentsWithStats(1-m)
        for i in range(1,q):
            if s[i,4]<(40000 if c in('visorhat','face') else 9000) and s[i,0]>0 and s[i,1]>0 and s[i,0]+s[i,2]<1024 and s[i,1]+s[i,3]<1024: m[l==i]=1
    q,l,s,_=cv2.connectedComponentsWithStats(m); I=sorted([i for i in range(1,q) if s[i,4]>500],key=lambda i:-s[i,4])
    if not I: print('empty',n); continue
    L=np.zeros((1024,1024),np.uint8); P=[]
    if c=='lump': I=sorted(I,key=lambda i:-int(PK[l==i].astype(int).sum()))
    if c=='horns': I=sorted(I[:2],key=lambda i:s[i,0])
    if c=='steam': I=sorted(I,key=lambda i:-s[i,4])[:6]
    keep=I if c in('horns','lump','hive','steam','gsteam') or n in('Light_Magic','Dark_Magic') else I[:1]+[i for i in I[1:3] if s[i,4]>.05*s[I[0],4]]
    one=c not in('horns','lump','hive','steam','gsteam')
    for j,i in enumerate(keep):
        z=1 if one else j+1; L[l==i]=z
        if not one or j==0: P.append(dict(b=[int(v) for v in s[i,:4]]))
    if one: mm=(L==1).astype(np.uint8); y,x=np.nonzero(mm); P[0]['b']=[int(x.min()),int(y.min()),int(x.max()-x.min()+1),int(y.max()-y.min()+1)]
    for j,p in enumerate(P): p['o']=cols((L==j+1).astype(np.uint8)); 
    if c in('hood','face','band'): 
        hd=poly(K[k]['head']); P[0]['r']=radii(((hd>0)|(L==1)).astype(np.uint8),[],K[k]['head']['c']) if c!='face' else K[k]['head']
    for e in ('ear','earR'):
        if e in K[k] and c not in('hood',): em=poly(K[k][e]); L[(em>0)&(L==0)]=250
    d=cv2.dilate((L>0).astype(np.uint8),np.ones((3,3),np.uint8)); L[(d>0)&(L==0)]=cv2.dilate(L,np.ones((3,3),np.uint8))[(d>0)&(L==0)]
    cv2.imwrite(f'hats/{n}_l.png',L,[cv2.IMWRITE_PNG_COMPRESSION,9]); O[n]=dict(k=k,c=c,p=P)
open('hatout.js','w').write('export const HATS='+json.dumps(O,separators=(',',':'))+';')
print(len(O),sum(os.path.getsize(f) for f in glob.glob('hats/*_l.png'))//1024,'KB',os.path.getsize('hatout.js')//1024,'KB'); import collections; print(collections.Counter(v['c'] for v in O.values()))
