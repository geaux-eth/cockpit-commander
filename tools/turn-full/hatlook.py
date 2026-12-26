# hatlook.py [filter] : one Nibble per hat at front / picture / side / back beside the original -> v2.png pages
import csv,re,sys,json; from look import *
import numpy as np
from PIL import ImageDraw
D=json.JSONDecoder().raw_decode((lambda d:d[d.index('{'):])(open('/home/claude/nt3d/site/donors.js').read()))[0]
def donor(t):
    k=t['Character']; d=D.get(k,{}).get(t['Skin']) or {}; e=t['Eyes'].replace(k+' ','').strip(); return d.get(e) or d.get('*')
if __name__=='__main__':
    T=list(csv.DictReader(open('/home/claude/tokens.csv'))); HT=json.loads(open('hatout.js').read()[18:-1]); f=sys.argv[1] if len(sys.argv)>1 else ''; pick={}
    for t in T:
        h=t['Accessory'].replace(' ','_').replace('/','_')
        if h in HT and re.search(f,h) and h not in pick and t['Outfit'] not in('Anatomy','Robot') and t['Skin'] not in('Dissection',): pick[h]=t
    L=list(pick.items()); print(len(L)); w=int(sys.argv[2]) if len(sys.argv)>2 else 170; J=[dict(k=t['Character'],art=get(t['id']),bare=get(donor(t)) if donor(t) else None,extra=json.dumps(t['Accessory']),tr=t,yaws=[0,45,90,180]) for h,t in L]
    R=asyncio.run(run(J,w)); per=int(sys.argv[3]) if len(sys.argv)>3 else 3; S=Image.new('RGB',(per*(w*5+10),((len(L)-1)//per+1)*(w+12)),'white'); d=ImageDraw.Draw(S)
    for i,((h,t),im) in enumerate(zip(L,R)):
        x,y=i%per*(w*5+10),i//per*(w+12); d.text((x+2,y),h+' '+t['id'],fill=(0,0,0)); S.paste(Image.open(get(t['id'])).convert('RGB').resize((w,w)),(x,y+12))
        for j,q in enumerate(im): S.paste(q,(x+(j+1)*w,y+12))
    S.save('v2.png'); print(S.size)
