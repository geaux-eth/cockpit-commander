# rnd.py seed [n]: random Nibbles at front / picture / side / back beside the original
import random,re; from hatlook import *
H=open('/home/claude/nt3d/site/heads.js').read(); BALLS=json.loads(re.search(r'BALLS = (\{.*?\});',H).group(1)); BUB=json.loads(re.search(r'BUBBLED = (\[.*?\])',H).group(1))
os.system('ln -sfn /home/claude/nt3d/site/behind behind')
def MORE(t):
    k=t['Character']; i=int(t['id'])
    return dict(more=dict(clean=f'behind/{i}.webp',balls=[dict(pic=f'behind/{k}{n}.webp',x=x,y=y,r=r,mouth=n==0) for n,(x,y,r) in enumerate(BALLS[k])])) if i in BUB else {}
T=list(csv.DictReader(open('/home/claude/tokens.csv'))); random.seed(int(sys.argv[1])); n=int(sys.argv[2]) if len(sys.argv)>2 else 42
L=random.sample([t for t in T],n) if len(sys.argv)<4 else [t for t in T if t['id'] in sys.argv[3].split(',')]; w=170
R=asyncio.run(run([dict(k=t['Character'],art=get(t['id']),bare=get(donor(t)) if donor(t) else None,extra=json.dumps(t['Accessory']) if t['Accessory'] else '',tr={**t,**MORE(t)},yaws=[0,45,90,180]) for t in L],w)); per=3; S=Image.new('RGB',(per*(w*5+10),((len(L)-1)//per+1)*(w+12)),'white'); d=ImageDraw.Draw(S)
for i,(t,im) in enumerate(zip(L,R)):
    x,y=i%per*(w*5+10),i//per*(w+12); d.text((x+2,y),' | '.join([t['id'],t['Skin'],t['Eyes'],t['Mouth'],t['Outfit'],t['Accessory']]),fill=(0,0,0)); S.paste(Image.open(get(t['id'])).convert('RGB').resize((w,w)),(x,y+12))
    for j,q in enumerate(im): S.paste(q,(x+(j+1)*w,y+12))
S.save('v2.png')
