"""Build the deployed site from the one-file master: index.html (code + the art the Hangar needs first) and art.js
(flight sprites, Workshop close-ups, parked planes, office walls), loaded in the background. Images are re-encoded at
quality Q; the master keeps its originals. Usage: deploy_split.py master.html out_dir"""
import re, sys, base64, io, json, os, hashlib
from PIL import Image
Q=80
src=open(sys.argv[1]).read(); out=sys.argv[2]
cache_dir='/home/claude/.deploycache'; os.makedirs(cache_dir,exist_ok=True)
def recode(uri):
    b=base64.b64decode(uri.split(',',1)[1]); h=hashlib.sha1(b).hexdigest(); cp=os.path.join(cache_dir,h+'.webp')
    if os.path.exists(cp): nb=open(cp,'rb').read()
    else:
        im=Image.open(io.BytesIO(b)); im.load(); o=io.BytesIO(); im.save(o,'WEBP',quality=Q,method=4); nb=o.getvalue()
        if len(nb)>=len(b): nb=b
        open(cp,'wb').write(nb)
    return 'data:image/webp;base64,'+base64.b64encode(nb).decode()
LATER=re.compile(r"^(c(E|G|BE|BG|RE)\d|office|officeIn|wallMap|wallFame|mapClose|corkClose|pegsClose|frameClose|park\w+|turR\d)$")
TEMPLATE=set(re.findall(r"\$\{UIK\.(\w+)\}",src))|{'gArmor','gEngine','gGuns'}
art={}; n=[0]
files={}
def later(uri):
    n[0]+=1; k='@'+str(n[0]); r=recode(uri); b=base64.b64decode(r.split(',',1)[1]); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.webp'
    files[name]=b; art[k]=name; return k
# SPR_SRC: every image between "const SPR_SRC" and the SPR builder line
a=src.index('const SPR_SRC'); b=src.index('const ART_Q')
mid=re.sub(r"data:image/webp;base64,[A-Za-z0-9+/=]+",lambda m:later(m.group(0)),src[a:b])
src=src[:a]+mid+src[b:]
# UIK entries, both "key": "data" inside the object and UIK.key = 'data' lines
def uik(m):
    key,uri=m.group(2),m.group(4)
    if LATER.match(key) and key not in TEMPLATE: return m.group(1)+m.group(3)+later(uri)+m.group(5)
    return m.group(1)+m.group(3)+recode(uri)+m.group(5)
src=re.sub(r"(UIK\.(\w+) = )(')(data:image/webp;base64,[A-Za-z0-9+/=]+)(')",uik,src)
ua=src.index('const UIK = {'); ub=src.index('\n',ua)
line=re.sub(r'(")(\w+)(": ")(data:image/webp;base64,[A-Za-z0-9+/=]+)(")',uik,src[ua:ub])
src=src[:ua]+line+src[ub:]
# music: every track becomes its own file
def aud(m):
    b=base64.b64decode(m.group(1)); n[0]+=1; k='@'+str(n[0]); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.mp3'; files[name]=b; art[k]=name; return '"'+k+'"'
src=re.sub(r'"data:audio/mpeg;base64,([A-Za-z0-9+/=]+)"',aud,src)
# everything else still inline: re-encode too
src=re.sub(r"data:image/webp;base64,[A-Za-z0-9+/=]{2000,}",lambda m:recode(m.group(0)),src)
v=hashlib.sha1(json.dumps(art,sort_keys=True).encode()).hexdigest()[:8]
src=src.replace('<script>','<script>window.ART_V="'+v+'";',1)
os.makedirs(out,exist_ok=True)
open(os.path.join(out,'index.html'),'w').write(src)
import shutil
if os.path.isdir(os.path.join(out,'a')): shutil.rmtree(os.path.join(out,'a'))
os.makedirs(os.path.join(out,'a'),exist_ok=True)
for name,b in files.items(): open(os.path.join(out,name),'wb').write(b)
open(os.path.join(out,'art.js'),'w').write('window.__artFill('+json.dumps(art)+');')
print('art files',len(files),round(sum(len(b) for b in files.values())/1e6,2),'MB')
print('index.html',round(len(src)/1e6,2),'MB  art.js',round(os.path.getsize(os.path.join(out,'art.js'))/1e6,2),'MB  deferred',len(art))
