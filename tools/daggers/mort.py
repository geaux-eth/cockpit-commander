# DRAKKEN's mortars: a preview clip put together from the pictures (not the game). 720x1280, 30 fps
import subprocess,numpy as np,cv2,random; from PIL import Image,ImageFilter
R='/home/claude/cockpit-commander/art/'; K=2; W,H=720,1280; N=30*11; rng=random.Random(5)
def L(p,w=None,s=None):
    i=Image.open(p).convert('RGBA'); 
    if w: i=i.resize((round(w*K),round(w*K*i.height/i.width)),1)
    if s: i=i.resize((round(i.width*s),round(i.height*s)),1)
    a=np.asarray(i).astype(np.float32)/255; a[...,:3]*=a[...,3:]; return a
def put(c,a,x,y,s=1,al=1,rot=0):   # premultiplied sprite, centred at game units x,y
    h,w=a.shape[:2]; M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); nw,nh=int(max(w,h)*s*1.45)+4,int(max(w,h)*s*1.45)+4
    if not rot: nw,nh=int(w*s)+4,int(h*s)+4
    M[0,2]+=nw/2-w/2+(x*K-np.floor(x*K)); M[1,2]+=nh/2-h/2+(y*K-np.floor(y*K)); b=cv2.warpAffine(a,M,(nw,nh),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR); X,Y=int(np.floor(x*K))-nw//2,int(np.floor(y*K))-nh//2
    x0,y0,x1,y1=max(0,X),max(0,Y),min(W,X+nw),min(H,Y+nh)
    if x1<=x0 or y1<=y0: return
    b=b[y0-Y:y1-Y,x0-X:x1-X]*al; r=c[y0:y1,x0:x1]; r[:]=r*(1-b[...,3:])+b[...,:3]
g=np.asarray(Image.open(R+'grounds/daggersS.webp').convert('RGB').resize((800,2240),1)).astype(np.float32)/255
ship=Image.open('/tmp/bs/flagC_0.png').convert('RGBA'); ship=ship.resize((round(ship.width*.76*K/3),round(ship.height*.76*K/3)),1); SA=np.asarray(ship).astype(np.float32)/255
al=np.pad(SA[...,3],60); d1=cv2.GaussianBlur(al,(0,0),9); d2=cv2.GaussianBlur(al,(0,0),18); S=SA.copy(); S[...,:3]*=S[...,3:]
nz=[cv2.resize(np.random.RandomState(k).rand(24,14).astype(np.float32),(al.shape[1],al.shape[0]),interpolation=cv2.INTER_CUBIC) for k in range(4)]
def foam(t):
    k=t*2.2; a,b=int(k)%4,(int(k)+1)%4; n=nz[a]*(1-k%1)+nz[b]*(k%1); m1=np.clip((d1+(n-.5)*.28-.34)*14,0,1)*.9; m2=np.clip((d2+(n-.5)*.24-.2)*9,0,1)*.4; m=np.maximum(m1,m2); m=cv2.GaussianBlur(m,(0,0),.7); return np.dstack([m*.93,m*.97,m*.97,m])
boomS=[L(R+f'fx2/boomS{i}.png',34) for i in range(1,8)]; boomB=[L(R+f'fx2/boomB{i}.png',92) for i in range(1,8)]; spl=[L(R+f'splash{i}.webp',78) for i in range(1,6)]; smk=[L(R+f'smokeL{i}.webp',34) for i in range(1,7)]
bu,bd=(lambda i:np.dstack([np.clip(i[...,:3]*1.25,0,i[...,3:]),i[...,3]]))(L('/tmp/bs/mbombU_0.png')),(lambda i:np.dstack([np.clip(i[...,:3]*1.25,0,i[...,3:]),i[...,3]]))(L('/tmp/bs/mbombD_0.png'))
fly=L(R+'fighter-clean.webp',62); prop=[L(R+f'prop-s{i}.webp',32) for i in (1,2,3)] if __import__('os').path.exists(R+'prop-s3.webp') else [L(R+'prop-s1.webp',32)]
sha=np.pad(fly,((20,20),(20,20),(0,0))); sha[...,:3]=0; sh2=cv2.GaussianBlur(sha,(0,0),3); shell=L(R+'eShell.webp',22); glow=np.zeros((80,80,4),np.float32); yy,xx=np.mgrid[0:80,0:80]; gg=np.clip(1-np.hypot(xx-40,yy-40)/38,0,1)**1.4*.7; glow[...]=np.dstack([gg*.92,gg*.12,gg*.08,gg])
blob=np.zeros((160,160,4),np.float32); y2,x2=np.mgrid[0:160,0:160]; blob[...,3]=np.clip((1-np.hypot((x2-80)/72,(y2-80)/60))*3.2,0,1)
SX,SY=180,206; tube=lambda i:(SX+(-1,1)[i%2]*12.3,SY+[69,82,95.5,109][i//2])
# salvos: (tube, launch time, landing time, x, y)
B=[]
for t0,lay in ((.9,[(70,470),(150,545),(300,500),(215,600),(110,585),(265,455),(330,590),(40,560)]),(5.2,[(40,560),(90,560),(140,560),(190,560),(330,560),(290,505),(60,480),(240,470)])):
    for i,(x,y) in enumerate(lay): B.append((i,t0+i*.14,t0+2.05+(i*.2 if t0<3 else i*.07),x,y))
# the fighter keeps out of the shadows
px,py=180.,560.; P=[]
for f in range(N):
    t=f/30; best=None
    for tx in np.linspace(30,330,41):
        for ty in (500,530,560,590,610):
            c=abs(tx-px)*.5+abs(ty-py)*.6+abs(tx-180)*.05
            for _,_,tl,x,y in B:
                if 0<=tl-t<1.0:
                    d=np.hypot(tx-x,ty-y); c+=max(0,62-d)*30*(1.2-(tl-t))
                    # would we get there in time
                if -.35<t-tl<0 or 0<=t-tl<.35: c+=max(0,55-np.hypot(tx-x,ty-y))*20
            if best is None or c<best[0]: best=(c,tx,ty)
    v=lambda a,b,m:max(-m,min(m,(b-a)*.2)); dx,dy=v(px,best[1],7),v(py,best[2],4); px+=dx; py+=dy; P.append((px,py,dx))
hits=[min(np.hypot(P[int(tl*30)][0]-x,P[int(tl*30)][1]-y) for _ in [0]) for _,_,tl,x,y in B]; print('closest',round(min(hits)))
SH=[]   # side guns keep firing
for k in range(26): t0=.3+k*.4; s=(-1,1)[k%2]; x0,y0=SX+s*85,SY+(8,64)[(k//2)%2]; vx=s*rng.uniform(-14,22); SH.append((t0,x0,y0,vx,rng.uniform(120,150)))
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','720x1280','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','/tmp/mort_v.mp4'],stdin=subprocess.PIPE)
pr=[]
for f in range(N):
    t=f/30; off=int((t*46*K)%2240); c=np.concatenate([g,g],0)[2240-off:2240-off+1280,40:760].copy(); shake=sum(max(0,.25-(t-tl))*9 for _,_,tl,_,_ in B if 0<=t-tl<.25); jx,jy=rng.uniform(-1,1)*shake*.35,rng.uniform(-1,1)*shake*.35
    sx,sy=SX+3*np.sin(t*.9),SY+2*np.sin(t*1.3); put(c,foam(t),sx,sy)
    put(c,S,sx,sy,1,1,.5*np.sin(t*.8))
    for i in range(5): u=(t*.7+i/5)%1; [put(c,smk[min(5,int(u*6))],sx+q+u*8,sy-108-u*70,.6+u*1.0,.85*(1-u)) for q in (-9,9)]
    # shadows growing on the water
    for i,ta,tl,x,y in B:
        u=(t-(tl-1.15))/1.15
        if 0<=u<1: put(c,blob,x,y,.10+.36*u**1.3,.25+.45*u)
    for i,ta,tl,x,y in B:   # landing
        u=(t-tl)
        if 0<=u<.62:
            k=u/.62; put(c,spl[min(4,int(k*5))],x,y,1.0+.75*k,1-max(0,k-.6)*2.2)
            if u<.34: put(c,boomB[min(6,int(u/.34*7))],x,y-6,.95)
    for t0,x0,y0,vx,vy in SH:
        u=t-t0; 
        if 0<=u<.16: put(c,boomS[min(6,int(u/.16*7))],x0,y0,.6)
        if u>=.05 and y0+vy*u<660: X,Y=x0+vx*u,y0+vy*u; put(c,glow,X,Y,.5); put(c,shell,X,Y,.8,1,np.degrees(np.arctan2(vx,vy)))
    x,y,dx=P[f]; put(c,sh2,x+18,y+24,.9,.4); put(c,fly,x,y,1,1,-dx*2.2); put(c,prop[f%len(prop)],x-dx*.35,y-26,1)
    if f%4==0 and 0: pr.append(t)
    for i,ta,tl,xx_,yy_ in B:   # leaving: straight up at the camera
        u=(t-ta)/.95; X0,Y0=tube(i); X0+=sx-SX; Y0+=sy-SY
        if 0<=t-ta<.3: put(c,boomS[min(6,int((t-ta)/.3*7))],X0,Y0-4,1.25)
        if 0<=t-ta<.75: q=(t-ta)/.75; put(c,smk[min(5,int(q*6))],X0+3*np.sin(i),Y0-6-q*16,.7+q*.9,.9*(1-q))
        if 0<u<1: z=1/(1-.80*u); X=180+(X0-180)*z; Y=230+(Y0-230)*z-300*u**1.25; put(c,bu,X,Y,.42*z,1,(-1,1)[i%2]*u*8)
        # and coming back down out of the sky onto its shadow
        v=(tl-t)/.5
        if 0<v<1: z=1+2.1*v; put(c,bd,x_:=xx_+(xx_-180)*.35*v,yy_-300*v**1.1,.42*z)
    if shake: c=np.roll(c,(int(jy*K),int(jx*K)),(0,1))
    ff.stdin.write((np.clip(c,0,1)*255).astype(np.uint8).tobytes())
    if f in (38,48,75,90,96,180,226): Image.fromarray((np.clip(c,0,1)*255).astype(np.uint8)).save(f'/tmp/m{f}.png')
ff.stdin.close(); ff.wait()
A='/home/claude/cockpit-commander/audio/'; ev=[(ta,A+'sfx/sfx_canL.mp3',.75) for _,ta,_,_,_ in B]+[(tl-.45,A+f'sfx/sfx_whiz{1+i%4}.mp3',.6) for i,_,tl,_,_ in B]+[(tl,A+('sfx/sfx_splashB.mp3'),.9) for _,_,tl,_,_ in B]+[(tl,A+'sfx/sfx_boom.mp3',.45) for i,_,tl,_,_ in B if i%2==0]+[(t0,A+f'sfx/sfx_eFire{1+k%4}.mp3',.35) for k,(t0,*_) in enumerate(SH)]
cmd=['ffmpeg','-v','error','-y','-i','/tmp/mort_v.mp4']; [cmd.extend(['-i',p]) for _,p,_ in ev]; fc=';'.join(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(max(0,t)*1000)}|{int(max(0,t)*1000)},volume={v}[a{i}]' for i,(t,_,v) in enumerate(ev))+';'+''.join(f'[a{i}]' for i in range(len(ev)))+f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=.9,atrim=0:11[o]'
subprocess.run(cmd+['-filter_complex',fc,'-map','0:v','-map','[o]','-c:v','copy','-c:a','aac','-b:a','160k','-movflags','+faststart','/home/claude/r8/send/DRAKKEN mortars.mp4'],check=True)
