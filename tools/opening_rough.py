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
    for i,l in enumerate(lines): w=d.textlength(l,font=f); d.text(((W-w)/2,y+i*size*1.18),l,font=f,fill=(251,241,220,255))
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
def s1(t,n):
    z=ez(t/7.4); f=text(view(P1,556,560-20*z,1070-190*z),T1,tk(t,.4,3.3)); return grain(text(f,T1b,tk(t,3.7,7.05)),n)
# word travels: light spreads over the campaign map from Franky's boot house to the Gnome lands (never show the Vortex)
MP=g3(cv2.convertScaleAbs(rd('map/map6_labels.png',0),alpha=1.12,beta=8)); BOOT=(1190,690)
def sm(t,n):
    k=ez((t-.7)/3.6); cx,cy,h=1185+(785-1185)*k,665+(420-665)*k,430+(700-430)*k; f=view(MP,cx,cy,h); s_=H/h; bx,by_=W/2+(BOOT[0]-cx)*s_,H/2+(BOOT[1]-cy)*s_
    r=(70+760*ez((t-.2)/3.9))*s_; d=np.hypot(xx-bx,yy-by_)-r+14*np.sin(np.arctan2(yy-by_,xx-bx)*7); lit=np.clip(-d/(60*s_),0,1); edge=np.exp(-(d/(26*s_))**2)*.38*(1-ez((t-3.9)/.6))
    return grain(text(np.clip(f*(.30+.70*lit+edge)[...,None],0,255).astype(np.uint8),TM,tk(t,.5,4.9)),n)
TV=cap(['Far enough to reach','the wrong ears.'])
# the far corner of the map: the light arrives, and something swallows it. No name, no plate, no Mage: only a nod
ML=cv2.convertScaleAbs(rd('map/map6_labels.png',0),alpha=1.1,beta=0).astype(np.float32)
def vx(t,n):
    cx,cy,h=207-4*t,182,296-13*t; s_=h/H; X=(xx-W/2)*s_+cx; Y=(yy-H/2)*s_+cy; dx,dy=X-203,(Y-176)/.52; r=np.hypot(dx,dy); a=np.arctan2(dy,dx)-(.25+.42*t)*np.exp(-(r/112)**2)
    f=cv2.remap(ML,(203+r*np.cos(a)).astype(np.float32),(176+r*np.sin(a)*.52).astype(np.float32),cv2.INTER_CUBIC)
    P=(203-cx)/s_+W/2,(176-cy)/s_+H/2; d=np.hypot(xx-P[0],(yy-P[1])*1.25); q=ez((t-.1)/1.0); arrive=np.clip((xx-(W+200)+q*(W+500))/260,0,1); R_=1500-1390*ez((t-1.2)/1.5); keep=np.clip((R_-d)/(60+R_*.35),0,1)
    return grain(text(g3(np.clip(f*(.17+.75*arrive*keep),0,255).astype(np.uint8)),TV,tk(t,.9,3.5)),n)
OF=rd('intro/photo2_officers_final.png').astype(np.float32); k_=np.minimum(OF[...,2],OF[...,0])-OF[...,1]; oa=np.clip((200-k_)/130,0,1)[...,None]; _y,_x=np.mgrid[0:oa.shape[0],0:oa.shape[1]]; oa[(_x>=868)&(_y<479+(_x-868)*.86)]=0; _n,_l=cv2.connectedComponents((oa[...,0]>.4).astype(np.uint8)); oa[cv2.dilate((_l==_l[350,740]).astype(np.uint8),np.ones((3,3)))==0]=0; OF=OF*oa+0*(1-oa); ol=OF@np.float32([.114,.587,.299]); gb=np.linspace(96,150,OF.shape[0])[:,None]
OFF=g3(np.clip((32+ol*.76)*oa[...,0]+gb*(1-oa[...,0]),0,255).astype(np.uint8))
def se(t,n):
    f=view(OFF,734,352-10*t,672-55*t); q=ez((t-.05)/.9)   # the light reaches him from the right, where the news came from
    m=np.clip((xx-(W+260)+q*(W+620))/240,0,1); return grain(text((f*(.16+.84*m)[...,None]).astype(np.uint8),TE,tk(t,.9,2.6)),n)
def s2(t,n):
    f=SKY.copy()
    for sp,x,y,v,b in FL: over(f,sp,x+v*t,y+b*np.sin(t*2.1+x))
    return grain(text(f,T2,tk(t,.7,4.6)),n)
def s3(t,n):
    p=ez(t/3.0); q=ez((t-2.7)/1.7); cx=1330+(400-1330)*p; cx=cx+(505-cx)*q; cy=470+(735-470)*q; h=938+(430-938)*q
    return grain(text(view(P2,cx,cy,h),T3,tk(t,2.5,5.2)),n)
def s4(t,n):
    k=ez((t-1.0)/2.2); return grain(text(view(HB,505+(360-505)*k,690+(640-690)*k,730+(1230-730)*k),T4,tk(t,.3,3.2)),n)
def s5(t,n): return grain(text(view(HB,222,600,560-40*t/3),T5,tk(t,.35,2.7)),n)
def s6(t,n):
    if t<.35: return grain(view(HB,360,640,1190),n)
    a,b=view(HB2,360,640,1190+30*ez(t/3)),view(HC,360,640,1190+30*ez(t/3)); R=ez((t-.75)/1.1)*1500; m=np.clip((R-D)/70,0,1)[...,None]; f=(a*(1-m)+b*m).astype(np.uint8); f=grain(f,n,1-.75*ez((t-.75)/1.1))
    k=ez((t-3.5)/.7)
    if k<1: f=text(f,T6,tk(t,.7,3.4))
    if k>0: f=cv2.addWeighted(f,1-k,view(RM,640,627,1254-120*ez((t-3.5)/2)),k,0)
    return f
S=[(s1,7.4),(sm,5.2),(vx,3.8),(se,2.9),(s2,5.4),(s3,5.6),(s4,3.6),(s5,3.0),(s6,5.4)]
if len(sys.argv)>1 and sys.argv[1]=='new':
    cv2.imwrite('eye.png',cv2.resize(np.hstack([vx(.5,1),vx(1.2,1),vx(2.0,2),vx(3.2,3),se(2.3,1),s2(3,1),s3(5,1)]),(1890,480),interpolation=cv2.INTER_AREA)); sys.exit()
if len(sys.argv)>1 and sys.argv[1]=='eye':
    cv2.imwrite('eye.png',np.hstack([se(1.0,1),se(2.7,1)])); sys.exit()
if len(sys.argv)>1 and sys.argv[1]=='still':
    ts=[(0,2.),(0,5.5),(1,.4),(1,1.6),(1,2.6),(1,4.4),(2,.4),(2,.7),(2,2.),(3,2.5),(4,5),(7,2.)]; R=[cv2.resize(S[i][0](t,3),(300,533)) for i,t in ts]; cv2.imwrite('/home/claude/work/film/st.png',np.vstack([np.hstack(R[:6]),np.hstack(R[6:])])); sys.exit()
ONLY=[int(x) for x in sys.argv[1:]]
for i,(fn,d) in enumerate(S):
    if ONLY and i not in ONLY: continue
    o=f'/home/claude/work/film/s{i}.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p',o+'.tmp.mp4'],stdin=subprocess.PIPE)
    for n in range(round(d*FPS)): p.stdin.write(fn(n/FPS,n).tobytes())
    p.stdin.close(); assert p.wait()==0; os.rename(o+'.tmp.mp4',o); print(i,'ok',flush=True)
