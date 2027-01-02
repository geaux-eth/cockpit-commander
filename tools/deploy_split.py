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
LATER=re.compile(r"^(c(E|G|BE|BG|RE)\d|office|officeIn|wallMap|wallFame|map\w+|corkClose|pegsClose|frameClose|park\w+|turR\d|j_\w+|d_\w+)$")
TEMPLATE=set(re.findall(r"\$\{UIK\.(\w+)\}",src))|{'gArmor','gEngine','gGuns'}
# the 3D takeoff is its own file, loaded in the Hangar
fm=re.search(r'<script type="text/plain" id="fly3dsrc">(.*?)</script>\n',src,re.S); FLY=fm.group(1); src=src[:fm.start()]+src[fm.end():]; FV=hashlib.sha1(FLY.encode()).hexdigest()[:8]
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
    key,uri=m.group(2),m.group(4); head=m.group(1)+m.group(3) if m.group(1).startswith('UIK.') else m.group(1)+key+m.group(3)   # the object form keeps its key outside group 1
    return head+(later(uri) if LATER.match(key) and key not in TEMPLATE else recode(uri))+m.group(5)
src=re.sub(r"(UIK\.(\w+) = )(')(data:image/webp;base64,[A-Za-z0-9+/=]+)(')",uik,src)
ua=src.index('const UIK = {'); ub=src.index('\n',ua)
line=re.sub(r'(")(\w+)(": ")(data:image/webp;base64,[A-Za-z0-9+/=]+)(")',uik,src[ua:ub])
src=src[:ua]+line+src[ub:]
# music: every track becomes its own file
def aud(m):
    b=base64.b64decode(m.group(1)); n[0]+=1; k='@'+str(n[0]); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.mp3'; files[name]=b; art[k]=name; return '"'+k+'"'
src=re.sub(r'"data:audio/mpeg;base64,([A-Za-z0-9+/=]+)"',aud,src)
# the Briefing Room's flying videos: plain files, fetched only when the room asks for them
def vid(m):
    b=base64.b64decode(m.group(1)); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.mp4'; files[name]=b; return '"'+name+'"'
src=re.sub(r'"data:video/mp4;base64,([A-Za-z0-9+/=]+)"',vid,src)
def ani(m):
    b=base64.b64decode(m.group(1)); name='a/'+hashlib.sha1(b).hexdigest()[:12]+'.webp'; files[name]=b; return '"'+name+'"'
src=re.sub(r'"data:image/webp;anim=1;base64,([A-Za-z0-9+/=]+)"',ani,src)
# everything else still inline: re-encode too
src=re.sub(r"data:image/webp;base64,[A-Za-z0-9+/=]{2000,}",lambda m:recode(m.group(0)),src)
v=hashlib.sha1(json.dumps(art,sort_keys=True).encode()).hexdigest()[:8]
# the movie as the page plays it: a third smaller, the same picture. Made again whenever the movie changes
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'); FM=os.path.join(R,'art/film/opening.mp4'); FW=os.path.join(R,'art/film/opening_web.mp4'); FH=os.path.join(R,'art/film/opening_web.from'); fh=hashlib.sha1(open(FM,'rb').read()).hexdigest()
if not os.path.exists(FH) or open(FH).read()!=fh:
    import subprocess; subprocess.run(['ffmpeg','-v','error','-y','-i',FM,'-c:v','libx264','-preset','slow','-crf','26','-maxrate','1700k','-bufsize','2600k','-pix_fmt','yuv420p','-g','60','-c:a','copy','-movflags','+faststart',FW],check=True); open(FH,'w').write(fh)
fw=open(FW,'rb').read()
MV,MS=(open(os.path.join(R,'art/film',n),'rb').read() for n in ('mage.mp4','mage.mp3'))   # Prodesta's opening: silent picture, and its sound
BOSSF={n+e:open(os.path.join(R,'art/film',n+e),'rb').read() for n in ('drakken','warpath','tonitrus') for e in ('.mp4','.mp3')}   # the bosses' arrival videos and their sound
src=src.replace('<script>','<script>window.BOSS_SRC='+json.dumps({k:k+'?v='+hashlib.sha1(b).hexdigest()[:8] for k,b in BOSSF.items()})+';window.ART_V="'+v+'";window.FLY_SRC="fly3d.js?v='+FV+'";window.FILM_SRC="opening.mp4?v='+hashlib.sha1(fw).hexdigest()[:8]+'";window.FILM_SZ='+str(len(fw))+';window.MAGE_SRC="mage.mp4?v='+hashlib.sha1(MV).hexdigest()[:8]+'";window.MAGE_SND="mage.mp3?v='+hashlib.sha1(MS).hexdigest()[:8]+'";',1)
# the title's sky and an empty meter, up while the page itself is still coming down
b0='<body>\n<canvas id="c"'; assert src.count(b0)==1; src=src.replace(b0,'<body>\n'+open(os.path.join(R,'tools/boot/boot.html')).read().strip()+'\n<canvas id="c"')
os.makedirs(out,exist_ok=True)
# link preview for the live page (GEAUX, Dec 22): the cartridge picture at its own size, 1600 x 1000
OG = """<title>SQUAD LEADER</title>
<meta name="description" content="A WWII Nibbles flying shooter. Choose your pilot, lead your squadron and hold off the Gnome air force.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="SQUAD LEADER">
<meta property="og:title" content="SQUAD LEADER">
<meta property="og:description" content="A WWII Nibbles flying shooter. Choose your pilot, lead your squadron and hold off the Gnome air force.">
<meta property="og:url" content="https://geaux-eth.github.io/cockpit-commander/">
<meta property="og:image" content="https://geaux-eth.github.io/cockpit-commander/link-squad-leader.jpg">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="1000">
<meta property="og:image:alt" content="SQUAD LEADER logo with Commander Orpington saluting over the sea">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="SQUAD LEADER">
<meta name="twitter:description" content="A WWII Nibbles flying shooter. Choose your pilot, lead your squadron and hold off the Gnome air force.">
<meta name="twitter:image" content="https://geaux-eth.github.io/cockpit-commander/link-squad-leader.jpg">"""
assert src.count('<title>Squad Leader prototype</title>') == 1
src = src.replace('<title>Squad Leader prototype</title>', OG)
from PIL import Image as _I
_I.open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), 'art', 'cartridge-1600.png')).convert('RGB').save(os.path.join(out, 'link-squad-leader.jpg'), quality=88, optimize=True)
# every named picture in the master must still have its name in the build (Dec 23: names were lost and the live page had no button art)
names=lambda t:set(re.findall(r'"?(\w+)"?\s*[:=]\s*["\'](?:data:image/|@\d|a/)',t)); lost=names(open(sys.argv[1]).read())-names(src)
assert not lost, ('pictures that lost their name in the build', sorted(lost)[:20])
assert '"": "' not in src, 'a picture with an empty name'
open(os.path.join(out,'index.html'),'w').write(src)
import shutil
if os.path.isdir(os.path.join(out,'a')): shutil.rmtree(os.path.join(out,'a'))
os.makedirs(os.path.join(out,'a'),exist_ok=True)
for name,b in files.items(): open(os.path.join(out,name),'wb').write(b)
open(os.path.join(out,'fly3d.js'),'w').write(FLY)
sizes={k:len(b) for k,b in files.items()}; sizes['fly3d.js?v='+FV]=len(FLY.encode())
open(os.path.join(out,'art.js'),'w').write('window.__artFill('+json.dumps(art)+','+json.dumps(sizes)+');')
open(os.path.join(out,'opening.mp4'),'wb').write(fw)
[open(os.path.join(out,k),'wb').write(b) for k,b in BOSSF.items()]; open(os.path.join(out,'mage.mp4'),'wb').write(MV); open(os.path.join(out,'mage.mp3'),'wb').write(MS)
print('art files',len(files),round(sum(len(b) for b in files.values())/1e6,2),'MB')
print('index.html',round(len(src)/1e6,2),'MB  art.js',round(os.path.getsize(os.path.join(out,'art.js'))/1e6,2),'MB  deferred',len(art))
