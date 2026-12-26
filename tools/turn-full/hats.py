# Exact cut-out of every accessory: the pixels that never change among all the Nibbles wearing it, and do change without it.
import csv,random,subprocess,os,sys,json,collections,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
T=list(csv.DictReader(open('/home/claude/tokens.csv'))); BY={}
for t in T:
    if t['Accessory'] and t['Accessory'] not in('Anatomy','Robot'): BY.setdefault((t['Character'],t['Accessory']),[]).append(t)
def get(n):
    f=f'img/{n}.jpg'
    if not os.path.exists(f):
        r=subprocess.run(['curl','-s','-m','60','--retry','2',f'https://d24r2edyfve7yo.cloudfront.net/nibbles/images/{n}.png'],capture_output=True).stdout
        a=cv2.imdecode(np.frombuffer(r,np.uint8),1)
        if a is None: return None
        cv2.imwrite(f,cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,96])
    return cv2.imread(f)
def spread(L,n):   # as unlike each other as possible
    random.seed(1); L=L[:]; random.shuffle(L); o=[L[0]]
    while len(o)<min(n,len(L)): o.append(max([t for t in L if t not in o],key=lambda t:min(sum(t[k]!=q[k] for k in('Background','Skin','Eyes','Outfit','Mouth')) for q in o)))
    return o
def do(key):
    k,a=key; f='hat/'+a.replace(' ','_').replace('/','_')+'.png'
    if os.path.exists(f): return
    W=spread(BY[key],9); I=[x for x in map(lambda t:get(t['id']),W) if x is not None]
    if len(I)<3: return (key,len(I))
    Z=np.stack(I).astype(np.int16); med=np.median(Z,0); dev=np.sort(np.abs(Z-med).max(3),0); same=dev[int(len(I)*.8)-1 if len(I)>4 else -1]<16
    # without it: other hats of the kind
    O=[x for x in map(lambda t:get(t['id']),spread([t for t in T if t['Character']==k and t['Accessory']!=a],9)) if x is not None]
    Y=np.stack(O).astype(np.int16); far=(np.abs(Y-med).max(3)>30).mean(0)
    ink=(med.max(2)<60)
    # and fur is not hat: compare with bare or differently-hatted ones that share the wearers' skin
    sk=collections.Counter(t['Skin'] for t in W).most_common(3); fur=np.zeros(same.shape,bool)
    for s0,_ in sk:
        Q=[x for x in map(lambda t:get(t['id']),spread([t for t in T if t['Character']==k and t['Skin']==s0 and t['Accessory']!=a and t['Accessory'].split(' ')[1:2]!=a.split(' ')[1:2]] or [W[0]],8)) if x is not None]
        if len(Q)>2: fur|=(np.abs(np.stack(Q).astype(np.int16)-med).max(3)<18).mean(0)>=.36
    m=(same&(far>.55)&~(fur&~ink)&~(fur&ink&(far<.8))).astype(np.uint8)
    if not any(q in a for q in('Pilot','Cloak','Bonnet','Hood','Hive','Kisses','Jewelry','Steam','Magic')): m[600:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    m|=(cv2.dilate(m,np.ones((13,13),np.uint8))&(ink&same).astype(np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m)
    sat=any(q in a for q in('Lump','Hive','Steam','Kisses','Jewelry','Flower','Glasses','Pilot','Arrow','Moons','Stars')); big=max([s[i,4] for i in range(1,n)] or [1])
    for i in range(1,n):
        q=l==i; col=(med.max(2)[q]>24).mean()
        if s[i,4]<260 or col<.3 or (not sat and s[i,4]<big*.12) or (sat and s[i,4]<600): m[q]=0
    cv2.imwrite(f,np.dstack([med.clip(0,255).astype(np.uint8),m*255]))
if __name__=='__main__':
    L=[k for k in BY if len(sys.argv)<2 or sys.argv[1] in k[1]]; L.sort(key=lambda k:-len(BY[k])); print(len(L))
    with ThreadPoolExecutor(3) as ex:
        for r in ex.map(do,L):
            if r: print('few',r,flush=True)
