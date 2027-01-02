# Prodesta's opening, GEAUX's words (prompts/mage_script_geaux.md). film.py look t,t,t | film.py make
import cv2,numpy as np,sys,subprocess,json
from PIL import Image,ImageDraw,ImageFont
import puppet as U
import os; BOX=os.environ.get('BOX','1')!='0'   # BOX=0: no words on it, the game types them itself (any squadron's name)
W,H=1080,1920; TH=62; SQ='Vault Aces'; G=1.5*720/390   # G = one of the game's own pixels
ss=U.ss; ease=lambda u:1-(1-np.clip(u,0,1))**3
# ---- his words. each: text, pose, seconds held after the last letter
CPS=30
LINES=[("So this is the famous "+SQ+".",1,.95),("I am…",1,1.25),("Unimpressed.",2,1.35),("Every clan I sent for Franky's apples came back empty-handed because of you.",1,1.0),("No matter.|I'm done sending clans.",2,1.0),("Time to deal with you myself!",3,1.0),("Send out The Secret Weapon!",4,1.35)]
A0=3.4; T=1.25; ev=[]; TL=[]   # TL: start, text, pose, end (seconds inside shot B)
for i,(x,p,h) in enumerate(LINES):
    if i==6: T+=.75   # he gets the radio out first
    n=len(x.replace('|','')); cps=14 if i==1 else 11 if i==2 else CPS; TL.append(dict(t=T,x=x,p=p,cps=cps,e=T+n/cps+(.45 if '|' in x else 0)+h)); T=TL[-1]['e']
BL=T; C0=A0+BL; CUT=[0,2.7,5.75,9.6,13.5,17]; TAPE=15.5; END=C0+CUT[-1]   # CUT, TAPE: DT in tools/worlds/roofscene.js
def typed(l,t):
    n=0; u=t-l['t']; out=''
    a=l['x'].split('|'); 
    for j,q in enumerate(a):
        k=int(max(0,u)*l['cps']); out+=('\n' if j else '')+q[:k]; 
        if k<len(q): return out,k>0 and q[min(k,len(q)-1)]!=' '
        u-=len(q)/l['cps']+.45
    return out,False
F=lambda f,s:ImageFont.truetype(f'/tmp/{f}.ttf',int(round(s)))
paper=Image.open('/tmp/n_orders.webp').convert('RGBA'); strip=Image.open('/tmp/n_strip.webp').convert('RGBA')
def nine(w,h,b):
    o=Image.new('RGBA',(w,h)); sw,sh=paper.size; s=60; X=[(0,s,0,b),(s,sw-s,b,w-b),(sw-s,sw,w-b,w)]; Y=[(0,s,0,b),(s,sh-s,b,h-b),(sh-s,sh,h-b,h)]
    for a,c,e,f in X:
        for p,q,r,t in Y: o.paste(paper.crop((a,p,c,q)).resize((f-e,t-r),Image.LANCZOS),(e,r))
    return o
# the name strip: the same one Orpington has, in the purple of his own hat
q=np.array(strip).astype(np.float32); lum=q[...,:3].mean(2); k=(lum/np.median(lum[q[...,3]>200]))[...,None]; edge=(lum<70)[...,None]; q[...,:3]=np.where(edge,q[...,:3],np.float32([86,58,104])*k); strip=Image.fromarray(q.clip(0,255).astype(np.uint8))
BW,BH=int(W-2*9*G),int(136*G); bx=(W-BW)//2; by=H-BH-int(20*G)
box0=nine(BW,BH,int(21*G)); d=ImageDraw.Draw(box0); pad=int(21*G); sw=BW-2*pad+int(6*G); sh=int(25*G); box0.alpha_composite(strip.resize((sw,sh),Image.LANCZOS),(pad-int(3*G),pad-int(2*G))); f=F('panel',15*G); t='THE DARK MAGE'; d.text((BW/2,pad-int(2*G)+sh/2),t,font=f,fill='#fdf0d3',anchor='mm')
TF=F('body',17*G); TW=BW-2*pad
def wrap(x):
    L=[]
    for par in x.split('|'):
        c=''
        for w in par.split(' '):
            if c and TF.getlength(c+' '+w)>TW: L.append(c); c=w
            else: c=(c+' '+w) if c else w
        L.append(c)
    return L
def textbox(l,t):
    im=box0.copy(); d=ImageDraw.Draw(im); s,_=typed(l,t); full=wrap(l['x']); n=len(s.replace('\n','')); y=pad+int(33*G)
    for q in full:
        r=q[:n]; n-=len(q)+(0 if '|' in l['x'] else 1); 
        if r: d.text((pad,y),r,font=TF,fill='#2b1a10')
        y+=int(23*G)
        if n<=0: break
    return np.array(im).astype(np.float32)
CACHE={}
def box(l,t):
    k=(l['t'],len(typed(l,t)[0])); 
    if k not in CACHE: CACHE.clear(); CACHE[k]=textbox(l,t)
    return CACHE[k]
def over(a,im,x,y):
    h,w=im.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(a.shape[1],x+w),min(a.shape[0],y+h)
    if x1<=x0 or y1<=y0: return
    q=im[y0-y:y1-y,x0-x:x1-x]; al=q[...,3:]/255; s=a[y0:y1,x0:x1]; s[:]=s*(1-al)+q[...,:3]*al
def proj(t,p):
    c=np.array([-1.1+np.sin(t*.21)*.5,TH+4.2+np.sin(t*.33)*.15,26-t*.045]); l=np.array([.5,TH+5.2,0]); f=l-c; f/=np.linalg.norm(f); r=np.cross(f,[0,1,0]); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.array(p)-c; z=d@f; k=(H/2)/np.tan(np.radians(22))/z; return W/2+d@r*k,H/2-d@u*k,k
S_=.80
# torn licks of the same red thrown out by the burst: pointed, each its own shape
def shards(a,x,y,R,t):
    rs=np.random.RandomState(4); im=np.zeros((H,W),np.uint8)
    for i in range(16):
        an=i*.393+rs.uniform(-.15,.15); v=rs.uniform(700,1250); L=rs.uniform(60,130); w=rs.uniform(9,19); b=rs.uniform(-.5,.5); d=R*.9+v*max(0,t-.06)*(1-.45*t); k=1-ss(.35,.8,t); 
        if k<=.05: continue
        c=np.array([x+np.cos(an)*d,y+np.sin(an)*d]); f=np.array([np.cos(an+t*b*2),np.sin(an+t*b*2)]); n=np.array([-f[1],f[0]]); P=[c+f*L*k, c+f*L*.3*k+n*w*k, c-f*L*.35*k+n*w*.55*k+n*b*14, c-f*L*.9*k+n*b*30, c-f*L*.25*k-n*w*.8*k]
        cv2.fillPoly(im,[np.int32(np.array(P)*8)],255,cv2.LINE_AA,3)
    m=im[...,None]/255.; a[:]=a*(1-m)+U.RED*m
def shotB(bg,t):
    a=bg.astype(np.float32); i=max([0]+[j for j,l in enumerate(TL) if t>=l['t']-(.55 if j==6 else .06)]); l=TL[i]; p=l['p']; t0=l['t']-(.55 if i==6 else .06) if i and TL[i-1]['p']!=p else -9; u=t-t0
    s,sp=typed(l,t); talking=sp and t>=l['t']; rs=np.random.RandomState(int(t*11)); talk=None
    if talking: talk=float(rs.choice([.25,.6,1.]))
    elif p>2: talk=1. if p==3 else (None if t>l['t'] else .0)
    if p==4 and not talking: talk=.12 if t<l['t'] or t>l['e']-.35 else 1.
    heat={0:.25,1:.45,2:.1,3:.75+.25*np.sin(t*9),4:.2,5:1.,6:.6}[i]; mag=1+(.16*ss(0,1.1,t-l['t']) if i==1 else 0)+(.10*ss(0,1.5,t-l['t']) if i==3 else 0)+.035*np.sin(t*7); brow={2:3*ss(.3,.6,t-l['t']),4:2,3:2.5}.get(i,0)
    fx,fy,k=proj(t,(-.55,TH-1.3,1.5)); kk=k/ (proj(0,(-.55,TH-1.3,1.5))[2])
    # his shadow on the planks, flat, away from the light
    born=ss(.34,.62,t)
    if born>0:
        pts=np.array([[fx-150,fy-8],[fx-40,fy-34],[fx+150,fy-50],[fx+330,fy-60],[fx+372,fy-44],[fx+300,fy-22],[fx+150,fy+10],[fx-60,fy+14]],np.int32); m=np.zeros(a.shape[:2],np.float32); cv2.fillPoly(m,[pts],1.); m=cv2.GaussianBlur(m,(5,5),0)[...,None]*.42*born; a=a*(1-m)+np.float32([34,24,34])*m
        im,al=U.pose(p,t,talk=talk,heat=heat,mag=mag,brow=brow); sq=1+np.sin(min(u,.36)/.36*np.pi*2)*-.05*np.exp(-u*5) if u>0 else 1; sx=S_*kk*(2-sq); sy=S_*kk*sq; hh,ww=int(U.S0*sy),int(U.S0*sx); q=np.dstack([im,al*255*min(1,born*1.6)]); q[...,:3]*=(al[...,None]); q=cv2.resize(q,(ww,hh),interpolation=cv2.INTER_AREA); z=np.maximum(q[...,3:]/255,1e-3); q[...,:3]=np.minimum(255,q[...,:3]/np.maximum(z/min(1,born*1.6),1e-3)); ffx,ffy=U.D[p]['L'](U.P[p]['foot']); over(a,q,int(fx-ffx*sx),int(fy-ffy*sy)); hx,hy=fx+(28*S_*kk),fy-430*S_*kk
    else: hx,hy=fx+20,fy-340
    # he arrives: the magic opens, and he is what's left when it closes
    if t<.85: R=(150+ss(0,.2,t)*410)*(1-ss(.34,.85,t)); al2=np.zeros(a.shape[:2],np.float32); U.ball(a,al2,hx,hy-60*ss(0,.3,t),max(4,R),t*1.6); shards(a,hx,hy,R,t)
    if i==2 and u<.3: U.ball(a,np.zeros(a.shape[:2],np.float32),hx,hy+20,max(4,84*2*S_*(1-u/.3)),t)
    if i==3 and u<.25: U.ball(a,np.zeros(a.shape[:2],np.float32),hx,hy+20,84*2*S_*(1+.5*np.sin(u/.25*3.14)),t)
    # the camera: it leans in for his name, and lets go when he doesn't give one
    l1,l2,l5=TL[1],TL[2],TL[5]; z=1+.15*ss(0,l1['e']-l1['t'],t-l1['t'])*(1-ease((t-l2['t']+.06)/.16)); v=t-l5['t']+.06; z+= .17*ease(v/.14)*(1-ease((t-TL[6]['t']+.6)/.3)); z+=.03*ss(0,8,t); sk=(np.exp(-v*5)*16 if v>0 else 0)+(np.exp(-max(0,t-.2)*6)*14 if t>.2 else 0); cx,cy=fx+10,fy-720*S_; cx=W/2+(cx-W/2)*.8
    M=np.float32([[z,0,W/2-z*W/2+(W/2-cx)*(z-1)+np.sin(t*71)*sk],[0,z,H/2-z*H/2+(H/2-cy)*(z-1)+np.cos(t*83)*sk]]); a=cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if BOX and t>TL[0]['t']-.25: q=box(l,t); over(a,q,bx,by+int((1-ease((t-TL[0]['t']+.25)/.22)+ss(BL-.75,BL-.5,t))*BH*1.3))
    return a
# the hazard tape that opens every boss's arrival, as in the game
BEAT=1.089
def tape(a,t):
    if t<0: return
    o=float(ease(t/.14)); im=Image.new('RGBA',(W,int(110*G))); d=ImageDraw.Draw(im); c=55*G; h=33*G*o; d.rectangle((0,c-h,W,c+h),fill=(34,13,1,230))
    for s in (-1,1):
        y=c-h-5*G if s<0 else c+h-6*G; st=Image.new('RGBA',(W,max(1,int(11*G*o))),'#f0b42a'); e=ImageDraw.Draw(st); off=(t*46)%26
        for x in np.arange(-80,470,26): x0=(x+off*(1 if s<0 else -1)); e.polygon([((x0)*G,11*G),((x0+12)*G,0),((x0+25)*G,0),((x0+13)*G,11*G)],fill='#220d01')
        im.paste(st,(0,int(y)))
    bt=t%BEAT; z=(1+.09*np.exp(-bt*7))*max(.01,o); f=F('panel',46*G*z); tx='WARNING'; w=sum(f.getlength(q)+7*G*z for q in tx)-7*G*z; x=W/2-w/2; col='#f3e2b4' if bt<.68 else '#c9883a'
    for q in tx: d.text((x,c+1*G),q,font=f,fill=col,anchor='lm'); x+=f.getlength(q)+7*G*z
    over(a,np.array(im).astype(np.float32),0,int(H*.43-c))
class V:
    def __init__(s,f): s.c=cv2.VideoCapture(f); s.i=-1; s.f=None
    def at(s,n):
        if n<s.i or n>s.i+40: s.c.set(cv2.CAP_PROP_POS_FRAMES,n); s.i=n-1
        while s.i<n:
            ok,f=s.c.read(); s.i+=1
            if not ok: break
            s.f=f
        return s.f[...,::-1]
A,B=V(os.environ.get('AF','A.mp4')),V('B.mp4'); DS=[V(f'ds{q}.mp4') for q in 'ABCDE']
def frame(T):
    if T<A0: a=A.at(int(T*30+.5)).astype(np.float32); u=T-(A0-.5); (u>0) and U.ball(a,np.zeros(a.shape[:2],np.float32),*MARK,max(4,ss(0,.3,u)*150),T) ; return a
    if T<C0: return shotB(B.at(int((T-A0)*30+.5)),T-A0)
    u=T-C0; i=max(j for j in range(5) if u>=CUT[j]-1e-6); a=DS[i].at(int((u-CUT[i])*30+.5)).astype(np.float32); tape(a,u-TAPE); return a
MARK=(540,820)
if __name__=='__main__':
    print('lines',[(round(A0+l['t'],2),l['x']) for l in TL],'C at',round(C0,2),'end',round(END,2)); json.dump(dict(A0=A0,C0=C0,END=END,TL=TL),open('tl.json','w'))
    if sys.argv[1]=='look':
        R=[cv2.resize(frame(float(x)).clip(0,255).astype(np.uint8),(405,720),interpolation=cv2.INTER_AREA) for x in sys.argv[2].split(',')]; n=8; R+= [R[0]*0]*((-len(R))%n); cv2.imwrite('look.jpg',np.vstack([np.hstack(R[i:i+n]) for i in range(0,len(R),n)])[...,::-1])
    else:
        a,b=(0,int(END*30)) if len(sys.argv)<4 else map(int,sys.argv[2:4]); f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-framerate','30','-i','-','-c:v','libx264','-crf','16','-preset','fast','-pix_fmt','yuv420p',os.environ.get('OUT') or f'tmp_{a}{"" if BOX else "g"}.mp4'],stdin=subprocess.PIPE)
        for n in range(a,min(b,int(END*30))): f.stdin.write(cv2.resize(frame(n/30).clip(0,255).astype(np.uint8),(720,1280),interpolation=cv2.INTER_AREA).tobytes())
        f.stdin.close(); print(f.wait(),a,b)
