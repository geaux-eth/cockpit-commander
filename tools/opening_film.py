import cv2, numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
W,H,FPS=720,1280,30; A='/home/claude/cockpit-commander/art/'; rng=np.random.default_rng(2)
FT='/home/claude/work/fonts/node_modules/@fontsource/zilla-slab/files/zilla-slab-latin-700-normal.woff'
subprocess.run(['python3','-c',f"from fontTools.ttLib import TTFont;f=TTFont('{FT}');f.flavor=None;f.save('/home/claude/work/film/z.ttf')"],check=True)
g3=lambda im:cv2.cvtColor(im,cv2.COLOR_GRAY2BGR) if im.ndim==2 else im
rd=lambda f,m=1:cv2.imread(A+f,m)
G=[cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),.8) for _ in range(6)]; G=[(np.clip(g/g.std()*5+128,0,255)).astype(np.uint8) for g in G]
def grain(f,n,k=1.): return cv2.addWeighted(f,1,cv2.cvtColor(G[n%6],cv2.COLOR_GRAY2BGR),k,-128*k)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
def view(im,cx,cy,h):   # a portrait window h px tall on a picture, centred at cx,cy
    s=H/h; M=np.float32([[s,0,W/2-cx*s],[0,s,H/2-cy*s]]); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if s>1 else cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE)
def over(f,sp,x,y):
    c,a=sp; h,w=a.shape[:2]; x,y=int(round(x-w/2)),int(round(y-h/2)); X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0: return
    a=a[Y0-y:Y1-y,X0-x:X1-x]; f[Y0:Y1,X0:X1]=(f[Y0:Y1,X0:X1]*(1-a)+c[Y0-y:Y1-y,X0-x:X1-x]*a).astype(np.uint8)
def spr(f,w=None,h=None,gray=True,fade=0,sky=175):
    s=cv2.imread(A+f,-1).astype(np.float32); k=(w/s.shape[1]) if w else h/s.shape[0]; a=s[...,3:]/255; p=s[...,:3]*a
    sz=(round(s.shape[1]*k),round(s.shape[0]*k)); ip=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC; p=cv2.resize(p,sz,interpolation=ip); a=np.clip(cv2.resize(a,sz,interpolation=ip),0,1); c=p/np.maximum(a[...,None],1e-3)
    if gray: l=c@np.float32([.114,.587,.299]); c=np.repeat(np.clip(32+l*.74,30,225)[...,None],3,2)
    return c*(1-fade)+sky*fade,a[...,None]
def cap(lines,size=50,bot=1060):   # bot = where the last line ends. Higher since Dec 28 (GEAUX: "a little low")
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/claude/work/film/z.ttf',size); y=bot-len(lines)*size*1.18
    for i,l in enumerate(lines): w=d.textlength(l,font=f); assert w<=660,(l,w); d.text(((W-w)/2,y+i*size*1.18),l,font=f,fill=(251,241,220,255))
    n=np.array(im).astype(np.float32); Y=np.arange(H); q=np.clip((Y-(y-190))/220,0,1); q=q*q*(3-2*q); z=np.clip((Y-(bot+10))/230,0,1) if bot<1160 else 0*Y; z=z*z*(3-2*z); gr=(q*(1-.62*z))[:,None,None]*.70   # a soft shade behind the words only; the ground below comes back
    return n[...,[2,1,0]],n[...,3:]/255,gr.astype(np.float32)
def text(f,c,k):
    if k<=0: return f
    t,a,gr=c; y0=int(np.argmax(gr[:,0,0]>0)); r=f[y0:].astype(np.float32)*(1-gr[y0:]*k); a=a[y0:]*k; f[y0:]=(r*(1-a)+t[y0:]*a).astype(np.uint8); return f
tk=lambda t,a,b:min(ez((t-a)/.35),1-ez((t-b)/.3))
# pictures
P1=g3(rd('intro/photo1_final.png',0)); P2=g3(rd('intro/photo2_final_v2.png',0)); P3=rd('intro/photo3_v2_armada.png',0)
bot=cv2.resize(P3[624:941,596:1046],(W,round(317*1.6)),interpolation=cv2.INTER_CUBIC); by=H-bot.shape[0]; top=float(bot[:6].mean()); col=np.linspace(128,top,by)[:,None]*np.ones((1,W)); SKY=g3(np.vstack([col+0*rng.normal(0,4,col.shape),bot]).clip(0,255).astype(np.uint8))
SKY[by-30:by+30]=cv2.GaussianBlur(SKY,(0,0),6)[by-30:by+30]
C=lambda n,w,fd=0:spr(f'clans/{n}_side.png',w=w,fade=fd)
FL=[]  # sprite, x at t=0, y, speed px/s, bob
for i,(n,x,y) in enumerate([('mushroom',60,640),('forest',150,690),('light',250,650),('dark',360,700),('steam',480,655),('mushroom',600,700),('viking',-90,700),('forest',-10,640),('light',-190,650),('dark',-290,700)]): FL.append((C(n,86 if n!='viking' else 120,.42),x,y,34,2))
for n,x,y in [('forest',-60,470),('light',-260,540),('dark',-480,450),('mushroom',-360,560),('viking',-760,500),('forest',-640,570),('mushroom',120,540)]: FL.append((C(n,190 if n!='viking' else 270,.16),x,y,125,4))
FL+= [(C('steam',620),-420,300,290,5),(C('mushroom',280),-560,560,305,7),(C('viking',700),-1330,330,330,4),(C('light',280),-250,112,300,6)]
hb=rd('hangar3/bayA.png'); hs=H/hb.shape[0]; hb=cv2.resize(hb,None,fx=hs,fy=hs,interpolation=cv2.INTER_CUBIC); x0=(hb.shape[1]-W)//2; hb=hb[:,x0:x0+W]
def hangar(pose,gray):
    f=hb.copy(); f=g3(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)) if gray else f
    if gray: f=cv2.convertScaleAbs(f,alpha=.86,beta=10)
    over(f,spr('parked/fighter.png',w=600,gray=gray),500,690); o=spr(f'brief/orp_full/{pose}.png',h=640,gray=gray); over(f,o,205 if pose=='pose1' else 195,800); return f
HB,HB2,HC=hangar('pose1',1),hangar('pose2',1),hangar('pose2',0); RM=rd('brief/room_v10.png')
T1,T2,T3,T4,T5,T6=[cap(x) for x in (['2026 was a good year','for Franky.'],['Gnomes came from every','corner of the land.'],['\u201cBring back','every last apple.\u201d'],['Eastway has the planes.'],['But what it needs','is pilots.'],['And someone','to lead them.'])]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); D=np.hypot(xx-205,yy-560)
T1b,TM,TE=cap(['He had never collected','so many apples.']),cap(['Word of his amazing exploits','spread far and wide.'],46),cap(['By morning,','the orders were out.'])
# WORDS ON SCREEN, in order
WORDS=[['It was a good year','for Franky.'],['Never before had he collected','so many apples.'],
 ['Word of it traveled','far beyond The Pond.'],['Past Maple Meadow'],['and The Piney Woods,'],['past the mushroom kingdom','of Agarica'],['and the scorched walls','of Crying Sun Canyon,'],['beyond Gloomwater'],['and The Frozen Daggers,'],['until the legend of',"Franky's apples was known",'throughout the land.'],
 ['To a frog,','apples are currency.'],['To a gnome,','they are power.'],['Apples make','gnome magic possible.'],['No apples,'],['no magic.'],
 ['Then, driven by','a mysterious force,'],['gnomes from all across','the land began to gather.'],['United, they descended','on The Pond to take','the one thing they needed:'],["Franky's apples."]]
L=[cap(x,50) for x in WORDS[:-1]]+[cap(WORDS[-1],50,1160)]   # he likes "Franky's apples." where it is, under the apple tree
def lines(f,t,*ls):
    for i,a,b in ls: f=text(f,L[i],min(ez((t-a)/.55),1-ez((t-b)/.4)))
    return f
def s1(t,n):
    z=ez(t/6.2); return grain(lines(view(P1,556,560-20*z,1070-190*z),t,(0,.5,2.6),(1,3.0,5.7)),n)
# word travels: nine places built in 3D (tools/worlds), each its own world; the camera never stops moving forward
WF='/home/claude/worlds/f/'; WD=dict(pond=3.3,meadow=3.0,pines=3.2,agarica=3.4,canyon=3.7,gloom=3.2,daggers=3.3,land=4.6,force=3.8); LV={}
def wframe(n,t):
    im=cv2.imread(f'{WF}{n}/{min(int(t*FPS+.5),round(WD[n]*FPS)-1):04d}.jpg').astype(np.float32); g=im@np.float32([.13,.52,.35])
    if n not in LV:   # one print for the whole film: same blacks, same whites (night stays night)
        q=[cv2.imread(f'{WF}{n}/{int(k*WD[n]*FPS):04d}.jpg').astype(np.float32)@np.float32([.13,.52,.35]) for k in(.15,.5,.85)]; lo,hi=np.percentile(np.stack(q)[:,::4,::4],[1.0,98.5]); top={'gloom':214,'force':206}.get(n,240); LV[n]=(lo,min(1.75,(top-16)/(hi-lo)))
    lo,k=LV[n]; x=np.clip((g-lo)*k+16,0,255); return np.clip(255*(x/255)**1.08,0,255).astype(np.uint8)
def cframe(n,t): return cv2.imread(f'{WF}{n}/{min(int(t*FPS+.5),round(WD[n]*FPS)-1):04d}.jpg')
def world(n,i,a=.3,b=None):   # the lands are in COLOR (GEAUX, Dec 28); the first one fills with color as the word leaves Franky's photo. The mysterious force stays black and white
    def fn(t,k):
        if n=='force': f=g3(wframe(n,t))
        else:
            f=cframe(n,t); q=ez(t/.7) if n=='pond' else 1
            if q<1: f=cv2.addWeighted(g3(wframe(n,t)),1-q,f,q,0)
        return grain(lines(f,t,(i,a,(b or WD[n]-.45))),k)
    return fn
def ap(t,n): return grain(lines(view(P1,700,392-6*t,500-22*t),t,(10,.35,2.4)),n)
OF=rd('intro/photo2_officers_final.png').astype(np.float32); k_=np.minimum(OF[...,2],OF[...,0])-OF[...,1]; oa=np.clip((200-k_)/130,0,1)[...,None]; _y,_x=np.mgrid[0:oa.shape[0],0:oa.shape[1]]; oa[(_x>=868)&(_y<479+(_x-868)*.86)]=0; _n,_l=cv2.connectedComponents((oa[...,0]>.4).astype(np.uint8)); oa[cv2.dilate((_l==_l[350,740]).astype(np.uint8),np.ones((3,3)))==0]=0; OF=OF*oa+0*(1-oa); ol=OF@np.float32([.114,.587,.299]); gb=np.linspace(96,150,OF.shape[0])[:,None]
OFF=g3(np.clip((32+ol*.76)*oa[...,0]+gb*(1-oa[...,0]),0,255).astype(np.uint8))
# power comes on across his face and grows with the magic; then it is cut. "No apples," over nothing but his eyes. The eyes go. Black. "no magic."
CUT,EYES,NOM,END=5.75,7.55,8.15,10.6
def big(words,size=66):   # one line, under his eyes; the second half is already in its place
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/claude/work/film/z.ttf',size); w=d.textlength('No apples, no magic.',font=f); assert w<=690,w; x=(W-w)/2+(d.textlength('No apples, ',font=f) if words=='no magic.' else 0); d.text((x,905),words,font=f,fill=(251,241,220,255)); n=np.array(im).astype(np.float32); return n[...,[2,1,0]],n[...,3:]/255
NA,NM=big('No apples,'),big('no magic.')
def put(f,sp,k): return (f*(1-sp[1]*k)+sp[0]*sp[1]*k).astype(np.uint8) if k>0 else f
rs=np.random.default_rng(8); SP=[(rs.uniform(40,680),rs.uniform(0,1),rs.uniform(.5,1),rs.uniform(2.,5.),rs.uniform(0,6.3)) for _ in range(46)]
EY=np.exp(-(((xx-372)/250)**4+((yy-742)/118)**4))
def se(t,n):
    z=min(t,CUT); f=view(OFF,734,352-6*z,672-30*z).astype(np.float32)
    if t<CUT:
        q=ez(t/.8); m=np.clip((xx-(W+260)+q*(W+620))/240,0,1); g=ez((t-2.7)/2.6); br=1+.07*g*np.sin(t*9)+.05*g*np.sin(t*23); up=np.clip((yy-250)/900,0,1); f*=((.16+.84*m)*(1+.34*g*up)*br)[...,None]
        if g>0:   # what the apples do: light coming up off them
            s_=np.zeros((H//2,W//2),np.float32)
            for x,p,v,r,a in SP:
                u=(p+t*.16*v)%1; X=x+26*np.sin(t*1.7+a); Y=1300-u*1330; cv2.circle(s_,(int(X/2*16),int(Y/2*16)),int(r*(1-.55*u)*16*.62),float(g*np.sin(np.pi*min(1,u*1.05))*(.6+.4*np.sin(t*11+a))),-1,cv2.LINE_AA,4)
            s_=np.maximum(s_,0); gl=cv2.GaussianBlur(s_,(0,0),7)*3.2+cv2.GaussianBlur(s_,(0,0),22)*5+s_; f+=cv2.resize(gl,(W,H),interpolation=cv2.INTER_LINEAR)[...,None]*215
        f=np.clip(f,0,255).astype(np.uint8); return grain(lines(f,t,(11,.4,2.35),(12,2.8,CUT-.62)),n)
    u=t-CUT; k=.62 if u<.07 else (.1 if u<.13 else 1.); lid=1-ez((t-EYES)/.16)   # it does not fade: it is cut
    y=np.clip(1-np.abs(yy-742)/(118*max(lid,.001)),0,1)**.35 if lid<1 else 1.; f=f*(EY*y*lid*(.72 if u>=.13 else k))[...,None]; f=np.clip(f,0,255).astype(np.uint8)
    out=1-ez((t-(END-.45))/.35); f=put(f,NA,(1. if u>=.10 else 0.)*out); f=put(f,NM,(1. if t>=NOM else 0.)*out); return grain(f,n,.8)
def army(t,n): p=ez(t/4.6); return grain(lines(view(P2,1395-410*p,474,934),t,(16,.4,3.4)),n)
def s2(t,n):
    f=SKY.copy()
    for sp,x,y,v,b in FL: over(f,sp,x+v*(t+.35),y+b*np.sin(t*2.1+x))
    return grain(lines(f,t,(17,.4,4.5)),n)
def fa(t,n):
    q=ez((t-.1)/1.9); f=view(P2,430+75*q,500+235*q,880-(450+14*t)*q); f=grain(lines(f,t,(18,.9,3.3)),n); k=ez((t-3.35)/.35); return cv2.convertScaleAbs(f,alpha=1-k,beta=0) if k>0 else f
ROOM=cv2.imread('/home/claude/work/film/room_shot.png')
def rm(t,n):   # colour arrives with the Briefing Room, exactly as the game shows it
    if ROOM is None: return np.zeros((H,W,3),np.uint8)
    k=ez((t-.15)/.8); g=g3(cv2.cvtColor(ROOM,cv2.COLOR_BGR2GRAY)); c=ez((t-.7)/.9); f=cv2.addWeighted(g,1-c,ROOM,c,0); return cv2.convertScaleAbs(f,alpha=k,beta=0)
S=[(s1,6.0)]+[(world(n,i),WD[n]) for n,i in (('pond',2),('meadow',3),('pines',4),('agarica',5),('canyon',6),('gloom',7),('daggers',8),('land',9))]+[(ap,2.7),(se,END),(world('force',15,.5,3.2),WD['force']),(army,3.7),(s2,4.9),(fa,3.8)]
STARTS=np.cumsum([0]+[d for _,d in S])
if len(sys.argv)>1 and sys.argv[1]=='look':   # look scene:t scene:t ...
    q=[(int(a.split(':')[0]),float(a.split(':')[1])) for a in sys.argv[2:]]; R=[cv2.resize(S[i][0](t,2),(288,512),interpolation=cv2.INTER_AREA) for i,t in q]; R+=[R[0]*0]*(-len(R)%8); cv2.imwrite('/tmp/s.png',np.vstack([np.hstack(R[k:k+8]) for k in range(0,len(R),8)])); sys.exit()
ONLY=[int(x) for x in sys.argv[1:]]
for i,(fn,d) in enumerate(S):
    if ONLY and i not in ONLY: continue
    o=f'/home/claude/work/film/s{i}.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(round(d*FPS)): p.stdin.write(fn(n/FPS,n).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o); print(i,'ok',flush=True)
