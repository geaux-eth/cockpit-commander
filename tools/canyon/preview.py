# Crying Sun Canyon, before any of it is built: the Steam Clan's ground forces, and bombing WARPATH -> one picture for GEAUX   (pieces: bossshoot.py /tmp/cs cs* p*, and /tmp/bs w*)
import sys,cv2; src=open('/home/claude/cockpit-commander/tools/worlds/boss_scenes.py').read(); exec(src[:src.index('def flag')]+src[src.index('def straight'):src.index('def train')])
from PIL import ImageFont
def spr(c,f,x,y,z,a=1):
    import os; q=[g for g in (R+f'fx2/{f}.png',R+f'{f}.webp') if os.path.exists(g)][0]; i=Image.open(q).convert('RGBA'); i=i.resize((round(z*K),round(z*K*i.height/i.width)),Image.LANCZOS); i.putalpha(i.split()[3].point(lambda v:int(v*a))); put(c,i,x,y)
CS=lambda n,s=1:(lambda i:i.resize((round(i.width*s),round(i.height*s)),Image.LANCZOS))(Image.open(f'/tmp/cs/{n}_0.png').convert('RGBA'))
F=ImageFont.truetype('/home/claude/fonts/saira.ttf',44)
def ns(h,w,sc,r): return cv2.resize(r.rand(int(h/sc[0])+3,int(w/sc[1])+3).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def ink(c,d,cols,line=3):   # a field cut into flat colours with one ink line round it
    a=np.zeros(d.shape+(4,),np.float32); e=cv2.dilate((d>0).astype(np.uint8),cv2.getStructuringElement(2,(line*2+1,)*2)); a[e>0]=(30,24,20,255)
    for t,col in cols: a[d>t]=col+(255,)
    a=cv2.GaussianBlur(a,(0,0),.8); c.alpha_composite(Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA'))
def jet(c,x,y,L,s=1,seed=3):
    r=np.random.RandomState(seed); Y,X=np.mgrid[0:H,0:W].astype(np.float32); u=(X-x*K)*s/(L*K); v=Y-y*K-10*K*np.sin(np.clip(u,0,1)*2.2)*.25; w=(7+30*np.clip(u,0,1)**.75)*K
    n=ns(H,W,(34,90),r)*.6+ns(H,W,(15,38),r)*.3+ns(H,W,(7,14),r)*.12-.5; d=1-np.abs(v)/w+n*(.5+1.3*np.clip(u,0,1)); d=np.where((u>0),d,-1)-np.clip((u-.8)/.24,0,2)**2
    ink(c,d,((0,(190,200,204)),(.24,(222,229,228)),(.5,(247,249,245))))
def puff(c,x,y,r,a=1): spr(c,'smokeL1',x,y,r,a)
def under(c,l,dx,dy,a=.42): shadow(c,l,dx,dy,4,a); c.alpha_composite(l)
def lay(c,i,x,y,dx=10,dy=14,a=.42): l=Image.new('RGBA',c.size); l.paste(i,(round(x*K-i.width/2),round(y*K-i.height/2))); under(c,l,dx,dy,a); return l
def plane(c,f,x,y,w,rot=180):
    i=Image.open(R+f'duel/{f}.webp').convert('RGBA'); i=i.resize((round(w*K),round(w*K*i.height/i.width)),1).rotate(rot,expand=True,resample=Image.BICUBIC); lay(c,i,x,y,54,66,.38)
def A():
    c=tile('canyon',330); t=CS('cstrack',.56); a=np.asarray(t); xs=np.flatnonzero(a[t.height//2-20:t.height//2+20,:,3].max(0)>200); P0=round(11*30*.56); X0=int(xs[0])+12; seg=t.crop((X0,0,X0+P0*4,t.height)); tr=Image.new('RGBA',(P0*8,t.height)); tr.paste(seg,(0,0)); tr.alpha_composite(seg,(P0*4,0)); lay(c,tr,180,196,6,26,.3); lay(c,CS('cstrain',.56),150,184,6,14,.45)
    for i in range(6): spr(c,f'smokeD{1+min(4,i)}',258-i*16,160-i*7,18+i*7,.95-.13*i)
    lay(c,CS('csroll',.5),50,326,8,12); lay(c,CS('csroll',.5),300,300,8,12)
    for x,y in ((50,298),(300,272)): puff(c,x,y-34,22,.9); puff(c,x+8,y-52,28,.6)
    tw=CS('cstower',.5); lay(c,tw,40,452,8,12); jet(c,76,449,270)
    plane(c,'top3',96,84,58); plane(c,'top3',172,54,58); plane(c,'topB3',296,96,92)
    [fire(c,x,y,15) for x,y in ((28,211),(35,213),(139,213),(146,211))]; shells(c,[(38,262,6),(152,262,-8),(170,316,-10),(50,392,0),(302,366,4),(98,128,0),(176,100,-6)]); craft(c,216,574); return c.convert('RGB')
def B():
    c=tile('canyon',60); z=.62; rail(c,z,20,4); la=Image.new('RGBA',c.size); y=48; prev=None
    for n,ln in (('wengine',30),('wbig',30),('wtailA',24)):
        L=ln*z*10*.9135; y=y if prev is None else y+prev/2+L/2+5; prev=L; put(la,pc(n,z),180,y)
    under(c,la,26,34,.5)
    for s in (-1,1):
        for i in range(4): spr(c,f'smokeD{1+i}',180+s*(17+i*7),30+i*13,17+i*9,.93-.16*i)
    # one tap with the rack: five bombs walk up the train; the car the fire bomb hit is still burning
    for i,(x,yy,w) in enumerate(((180,372,34),(178,322,58),(182,262,74))): spr(c,('boomB4','boomB3','boomB2')[i],x,yy,w)
    for x,yy,w in ((166,178,40),(196,186,46),(178,154,48),(186,208,36)): spr(c,f'fire{1+int(x)%6}',x,yy,w)
    for x,yy,w in ((160,140,44),(204,150,50),(182,112,60)): spr(c,'smokeD3',x,yy,w,.85)
    for yy,s in ((432,.17),(486,.24)): i=CS('pbomb',s*1.7); lay(c,i,180,yy,8,14,.35)
    lay(c,CS('pstick',.17*1.6),292,330,12,16,.4)
    fire(c,132,436,14); fire(c,228,436,14); shells(c,[(108,470,34),(252,474,-34),(92,520,20),(270,536,-16)]); craft(c,180,570,'bomber-clean',92); return c.convert('RGB')
if __name__=='__main__':
    H0=600; o=Image.new('RGB',(1820,1600+20+H0),'#17181c'); o.paste(A().resize((900,1600),1),(0,0)); o.paste(B().resize((900,1600),1),(920,0))
    b=Image.new('RGBA',(1820,H0),'#4a5a5e'); b.putalpha(255); d=ImageDraw.Draw(b)
    for n,t,x,s in (('csroll','Steamroller',140,.5),('cstower','Boiler tower',410,.55),('cstrain','Gun train',810,.27),('pbig','Big bomb',1210,.45),('pstick','Rack of five',1450,.45),('pfire','Fire bomb',1690,.45)):
        i=CS(n,1); i=i.crop(i.getbbox()); s=min(s*1.15,(470 if n=='cstrain' else 205 if n[0]=='p' else 270)/i.width,430/i.height); i=i.resize((round(i.width*s),round(i.height*s)),1); b.alpha_composite(i,(x-i.width//2,275-i.height//2)); d.text((x,H0-50),t,font=F.font_variant(size=36),fill='#fff3d6',stroke_width=5,stroke_fill='#1b1510',anchor='mm')
    d.line((1078,60,1078,H0-60),fill='#e9d9b4',width=3); o.paste(b.convert('RGB'),(0,1620)); o.save(sys.argv[1],quality=92)
