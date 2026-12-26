import sys,re,json,subprocess,io,os,collections,concurrent.futures as F
sys.path.insert(0,'/home/claude/nt3d/behind'); os.chdir('/home/claude/nt3d/behind'); import lib; from lib import *; from PIL import Image
src=open('../site/heads.js').read(); js="import('/tmp/heads.mjs').then(h=>console.log(JSON.stringify(h.SHAPES)))"; subprocess.run(['cp','../site/heads.js','/tmp/heads.mjs']); SH=json.loads(subprocess.run(['node','-e',js],capture_output=True,text=True).stdout)
def g(n):
    f=f'img2/{n}.png'
    if os.path.exists(f'img/{n}.png') or os.path.exists(f): return
    for _ in range(3):
        d=subprocess.run(['curl','-s','-m','40','-f',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{n}.png'],capture_output=True).stdout
        try: Image.open(io.BytesIO(d)).convert('RGB').resize((1024,1024),Image.LANCZOS).save(f,compress_level=1); return
        except Exception: pass
def pic(n): return cv2.imread(f'img/{n}.png' if os.path.exists(f'img/{n}.png') else f'img2/{n}.png')[...,::-1].copy()
def cutof(n):
    p=lib.load; lib.load=lambda m:pic(m)
    try: al,c=cut0(n)
    finally: lib.load=p
    return np.dstack([c,al*255]).round().clip(0,255).astype(np.int16)
def vary(L,k):  # spread over skins, eyes and outfits
    out=[]; c=collections.Counter()
    L=list(L)
    while L and len(out)<k:
        b=min(L,key=lambda r:c[r['Skin']]*2+c[r['Eyes']]*2+c[r['Mouth']]+c[r['Outfit']]+c[r['Background']]); L.remove(b); out.append(b['id'])
        for q in('Skin','Eyes','Mouth','Outfit','Background'): c[b[q]]+=1
    return out
def poly(p,d=0):
    m=np.zeros((N,N),np.uint8); cv2.fillPoly(m,[(np.array(p)*10.24).round().astype(np.int32)],1)
    return cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*d+1,2*d+1)))>0 if d else m>0
sheet=[]
for ch,L in SH.items():
    for s in L:
        if 'p' not in s or s['on']=='Metal': continue
        key=re.sub(r'[^A-Za-z]','',s['on']); laser=s['on']=='Laser'
        A=[r for r in R.values() if r['Character']==ch and any(re.search(s['on'],r[k]) for k in(('Eyes',) if laser else ('Accessory',))) and r['Skin'] not in('Dissection','Metal')]
        if not A: print('none',ch,s['on']); continue
        vals=sorted({r['Accessory'] for r in A}) if not laser else ['x']; A=[r for r in A if laser or r['Accessory']==vals[0]]
        ids=vary(A,12); B=vary([r for r in R.values() if r['Character']==ch and not any(re.search(s['on'],r[k]) for k in('Eyes','Accessory')) and re.search('^$|No Acc|Halo|Kisses|Comb|Horns|Lump|Bald',r['Accessory'])],12)
        with F.ThreadPoolExecutor(8) as e: list(e.map(g,ids+B))
        C=np.array([cutof(d) for d in ids]); Y=np.array([cutof(d) for d in B])
        if laser:
            col={'Red':(255,51,95),'Purple':(150,60,255),'Yellow':(255,220,50),'Blue':(50,200,255)}; v=np.zeros((N,N))
            for d,c in zip(ids,C):
                w=np.array(next(x for k,x in col.items() if k in R[d]['Eyes']))-255.; q=c[...,:3]-np.array([255,253,250.]); t=((q*w).sum(2)/(w*w).sum()).clip(0,1); v+=(np.sqrt(((q-t[...,None]*w)**2).sum(2))<70)&(c[...,3]>100)
            m=(v/len(ids)>.7)&poly(s['p'],3 if ch=='Ghost' else 22); m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_OPEN,np.ones((5,5))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=(l==1+np.argmax(st[1:,4])).astype('uint8'); m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9))),np.ones((3,3)))>0
            # both beams: keep any other piece of size too
            big=[k for k in range(1,n) if st[k][4]>1500]; m|=cv2.dilate(np.isin(l,big).astype('uint8'),np.ones((3,3)))>0
        else:
            med=np.median(C,0); hat=((np.abs(C-med).sum(3)<36).mean(0)>.75)&(med[...,3]>120); base=(np.abs(Y-med).sum(3)<60).mean(0)>.55; hat&=~base
            hat=cv2.morphologyEx(hat.astype('uint8'),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); hat=cv2.morphologyEx(hat,cv2.MORPH_OPEN,np.ones((5,5)))>0
            P=poly(s['p']); dark=(med[...,:3].max(2)<30)&hat; shp=(hat&~dark).astype('uint8'); n,l,st,_=cv2.connectedComponentsWithStats(shp,connectivity=4); bill=np.zeros((N,N),bool); other=np.zeros((N,N),bool)
            rimw=(med[...,:3].min(2)>236) if ch=='Ghost' else np.zeros((N,N),bool)
            for k in range(1,n):
                r_=l==k; f=P[r_].mean(); (bill if f>(.25 if (ch,key)==('Raccoon','Bowler') else .55) else other)[r_&~rimw]=1
            db=cv2.distanceTransform((~bill).astype('uint8'),cv2.DIST_L2,5); do=cv2.distanceTransform((~other).astype('uint8'),cv2.DIST_L2,5)
            m=bill|(dark&((db<13)|((db<do)&poly(s['p'],16)))&((db<=do)|(db<12))); 
            if ch=='Ghost': dm=cv2.distanceTransform((~m).astype('uint8'),cv2.DIST_L2,5); m|=rimw&hat&(dm<22)&(db<do)
            m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_CLOSE,np.ones((5,5))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15) if key in('McNibblesHat','PilotHat','Captain') else (7,7))); n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[k for k in range(1,n) if st[k][4]>2500]).astype('uint8'); c_,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); (key not in('Visor','HardCap')) and cv2.drawContours(m,c_,-1,1,-1); m=m>0
            if ch=='Ghost': m&=(poly(s['p'],3)|(rimw&poly(s['p'],26))); m=cv2.morphologyEx(m.astype('uint8'),cv2.MORPH_OPEN,np.ones((7,7)))>0
            if key=='HardCap': m&=poly(s['p'],8)
            if key=='WolfGlasses': m=poly(s['p'])
        Image.fromarray((m*255).astype(np.uint8)).convert('1').save(f'../site/cut/{ch}-{key}.png',optimize=True)
        a=pic(ids[0]).astype(float); v=np.where(m[...,None],a,a*.35+150); x=[c*10.24 for c in np.array(s['p']).T]; X0,Y0=int(max(0,min(x[0])-60)),int(max(0,min(x[1])-60)); S_=int(max(max(x[0])-X0,max(x[1])-Y0)+60); t=np.full((S_,S_,3),255.); cr=v[Y0:Y0+S_,X0:X0+S_]; t[:cr.shape[0],:cr.shape[1]]=cr; t=cv2.resize(t.astype(np.uint8),(420,420)); cv2.putText(t,f'{ch} {key} {len(A)}',(6,16),0,.5,(200,0,0),1); sheet.append(t); print(ch,key,len(A),int(m.sum()),flush=True)
while len(sheet)%6: sheet.append(np.full((420,420,3),255,np.uint8))
cv2.imwrite('../q.png',np.vstack([np.hstack(sheet[i:i+6]) for i in range(0,len(sheet),6)])[...,::-1])
