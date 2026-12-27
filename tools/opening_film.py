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
def cap(lines,size=50):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/home/claude/work/film/z.ttf',size); y=1160-len(lines)*size*1.18
    for i,l in enumerate(lines): w=d.textlength(l,font=f); assert w<=660,(l,w); d.text(((W-w)/2,y+i*size*1.18),l,font=f,fill=(251,241,220,255))
    n=np.array(im).astype(np.float32); gr=np.clip((np.arange(H)-(y-170))/200,0,1)[:,None,None]*.72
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
L=[cap(x,50) for x in (['It was a good year','for Franky.'],['Never before had he collected','so many apples.'],
 ['Word of it traveled','far beyond The Pond.'],['Past Maple Meadow','and The Piney Woods,'],['past the mushroom kingdom','of Agarica'],['and the scorched walls','of Crying Sun Canyon,'],['beyond Gloomwater','and The Frozen Daggers,'],['until the legend of',"Franky's apples was known",'throughout the land.'],
 ['To a frog,','apples are currency.'],['To a gnome,','they are power.'],['No apples, no magic.'],
 ['Then, driven by','an unseen force,'],['gnomes from all across','the land began to gather.'],['United, they descended','on The Pond to take','the one thing they needed:'],["Franky's apples."],['Apples make','gnome magic possible.'])]
def lines(f,t,*ls):
    for i,a,b in ls: f=text(f,L[i],min(ez((t-a)/.55),1-ez((t-b)/.4)))
    return f
def s1(t,n):
    z=ez(t/6.2); return grain(lines(view(P1,556,560-20*z,1070-190*z),t,(0,.5,2.6),(1,3.0,5.7)),n)
# word travels: one camera crosses the real campaign map in the order of the script, carrying the light with it (never the Vortex)
MP=g3(cv2.convertScaleAbs(rd('map/map6_labels.png',0),alpha=1.12,beta=8)); BOOT=(1190,690)
KEY=[(0,1190,668,400),(1.5,1186,664,420),(3.2,1140,628,500),(4.0,1138,622,505),(5.7,745,468,540),(6.3,742,470,530),(7.4,800,572,440),(8.6,802,576,425),(10.0,556,742,540),(11.2,552,746,520),(12.6,230,792,460),(13.3,226,796,450)]
KEY2=[(0,1258,332,470),(1.6,1254,326,482),(3.2,880,512,1000),(5.4,850,512,1000)]
def cam(K,t):
    for (a,*p),(b,*q) in zip(K,K[1:]):
        if t<=b: e=ez((t-a)/(b-a)); return [u+(v-u)*e for u,v in zip(p,q)]
    return K[-1][1:]
def mapv(c,rad):
    cx,cy,h=c; f=view(MP,cx,cy,h); s_=H/h; bx,by_=W/2+(BOOT[0]-cx)*s_,H/2+(BOOT[1]-cy)*s_
    r=rad*s_; d=np.hypot(xx-bx,yy-by_)-r+14*np.sin(np.arctan2(yy-by_,xx-bx)*7); lit=np.clip(-d/(70*s_),0,1); edge=np.exp(-(d/(26*s_))**2)*.34
    return np.clip(f*(.26+.74*lit+edge)[...,None],0,255).astype(np.uint8)
def sm(t,n):
    f=mapv(cam(KEY,t),70+130*ez((t-.2)/2.2)+520*ez((t-3.6)/2.6)+180*ez((t-8.4)/1.8)+400*ez((t-11)/1.8)); k=ez((t-12.95)/.7)
    if k>0: f=cv2.addWeighted(f,1-k,mapv(cam(KEY2,t-12.95),1600),k,0)
    return grain(lines(f,t,(2,.4,2.6),(3,3.2,5.9),(4,6.5,8.6),(5,9.2,11.3),(6,11.9,14.4),(7,15.0,18.2)),n)
def ap(t,n): return grain(lines(view(P1,700,392-6*t,500-22*t),t,(8,.35,2.4)),n)
TV=cap(['Far enough to reach','the wrong ears.'])
# the far corner of the map: the light arrives, and something swallows it. No name, no plate, no Mage: only a nod
ML=cv2.convertScaleAbs(rd('map/map6_labels.png',0),alpha=1.1,beta=0).astype(np.float32)
def vx(t,n):
    cx,cy,h=207-4*t,182,296-9*t; s_=h/H; X=(xx-W/2)*s_+cx; Y=(yy-H/2)*s_+cy; dx,dy=X-203,(Y-176)/.52; r=np.hypot(dx,dy); a=np.arctan2(dy,dx)-(.25+.5*t)*np.exp(-(r/112)**2)
    f=cv2.remap(ML,(203+r*np.cos(a)).astype(np.float32),(176+r*np.sin(a)*.52).astype(np.float32),cv2.INTER_CUBIC)
    P=(203-cx)/s_+W/2,(176-cy)/s_+H/2; d=np.hypot(xx-P[0],(yy-P[1])*1.25); q=ez((t-.0)/.8); arrive=np.clip((xx-(W+200)+q*(W+500))/260,0,1); R_=1500-1390*ez((t-1.1)/2.1); keep=np.clip((R_-d)/(60+R_*.35),0,1)
    return grain(lines(g3(np.clip(f*(.17+.75*arrive*keep),0,255).astype(np.uint8)),t,(11,.5,3.0)),n)
OF=rd('intro/photo2_officers_final.png').astype(np.float32); k_=np.minimum(OF[...,2],OF[...,0])-OF[...,1]; oa=np.clip((200-k_)/130,0,1)[...,None]; _y,_x=np.mgrid[0:oa.shape[0],0:oa.shape[1]]; oa[(_x>=868)&(_y<479+(_x-868)*.86)]=0; _n,_l=cv2.connectedComponents((oa[...,0]>.4).astype(np.uint8)); oa[cv2.dilate((_l==_l[350,740]).astype(np.uint8),np.ones((3,3)))==0]=0; OF=OF*oa+0*(1-oa); ol=OF@np.float32([.114,.587,.299]); gb=np.linspace(96,150,OF.shape[0])[:,None]
OFF=g3(np.clip((32+ol*.76)*oa[...,0]+gb*(1-oa[...,0]),0,255).astype(np.uint8))
def se(t,n):   # power comes on across his face, and goes out with the apples
    f=view(OFF,734,352-6*t,672-30*t); q=ez((t-.0)/.8); m=np.clip((xx-(W+260)+q*(W+620))/240,0,1); o=1-ez((t-5.35)/.55); fl=1 if t<5.15 else (.55 if n%4<2 and t<5.35 else 1)
    return grain(lines((f*(.05+.11*o+.84*m*o*fl)[...,None]).astype(np.uint8),t,(9,.4,2.4),(15,2.95,5.0),(10,5.6,7.5)),n)
def army(t,n): p=ez(t/4.6); return grain(lines(view(P2,1395-410*p,474,934),t,(12,.4,3.4)),n)
def s2(t,n):
    f=SKY.copy()
    for sp,x,y,v,b in FL: over(f,sp,x+v*(t+.35),y+b*np.sin(t*2.1+x))
    return grain(lines(f,t,(13,.4,4.5)),n)
def fa(t,n):
    q=ez((t-.1)/1.9); f=view(P2,430+75*q,500+235*q,880-(450+14*t)*q); f=grain(lines(f,t,(14,.9,3.3)),n); k=ez((t-3.35)/.35); return cv2.convertScaleAbs(f,alpha=1-k,beta=0) if k>0 else f
ROOM=cv2.imread('/home/claude/work/film/room_shot.png')
def rm(t,n):   # colour arrives with the Briefing Room, exactly as the game shows it
    if ROOM is None: return np.zeros((H,W,3),np.uint8)
    k=ez((t-.15)/.8); g=g3(cv2.cvtColor(ROOM,cv2.COLOR_BGR2GRAY)); c=ez((t-.7)/.9); f=cv2.addWeighted(g,1-c,ROOM,c,0); return cv2.convertScaleAbs(f,alpha=k,beta=0)
S=[(s1,6.0),(sm,18.4),(ap,2.7),(se,7.7),(vx,3.3),(army,3.7),(s2,4.9),(fa,3.8),(rm,3.6)]
if len(sys.argv)>1 and sys.argv[1]=='new':
    q=[(0,1.6),(0,5.),(1,1.6),(1,3.8),(1,5.4),(1,7.8),(1,10.6),(1,12.5),(1,14.2),(1,17.4),(2,1.6),(3,1.6),(3,4.0),(4,1.4),(4,2.8),(5,1.4),(5,3.2),(6,2.2),(6,4.),(7,1.),(7,2.6),(8,2.8)]
    R=[cv2.resize(S[i][0](t,2),(243,432),interpolation=cv2.INTER_AREA) for i,t in q]; R+=[R[0]*0]*(-len(R)%8); cv2.imwrite('eye.png',np.vstack([np.hstack(R[k:k+8]) for k in range(0,len(R),8)])); sys.exit()
if len(sys.argv)>1 and sys.argv[1]=='eye':
    cv2.imwrite('eye.png',np.hstack([se(1.0,1),se(2.7,1)])); sys.exit()
if len(sys.argv)>1 and sys.argv[1]=='still':
    ts=[(0,2.),(0,5.5),(1,.4),(1,1.6),(1,2.6),(1,4.4),(2,.4),(2,.7),(2,2.),(3,2.5),(4,5),(7,2.)]; R=[cv2.resize(S[i][0](t,3),(300,533)) for i,t in ts]; cv2.imwrite('/home/claude/work/film/st.png',np.vstack([np.hstack(R[:6]),np.hstack(R[6:])])); sys.exit()
ONLY=[int(x) for x in sys.argv[1:]]
for i,(fn,d) in enumerate(S):
    if ONLY and i not in ONLY: continue
    o=f'/home/claude/work/film/s{i}.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','27','-preset','medium','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(round(d*FPS)): p.stdin.write(fn(n/FPS,n).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o); print(i,'ok',flush=True)
