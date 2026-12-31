# The floating islands, painted like the ground of the other missions (grounds.py: soft flat tones, no outlines, no 3D): meadow, round trees, star-roofed houses, rock hanging underneath, falling water. 2 px a game pixel
import sys,numpy as np,cv2; sys.path.insert(0,'/home/claude/cockpit-commander/tools/aether/drawn'); import pieces; from PIL import Image
src=open('/home/claude/cockpit-commander/tools/grounds/grounds.py').read(); src=src[:src.rindex('\nfor k in (sys.argv')]; exec(src); OUT='/home/claude/cockpit-commander/art/aether/'
H=1200; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
_h=pieces.house().out(2); HOUSE=cv2.cvtColor(np.asarray(_h),cv2.COLOR_RGBA2BGRA).astype(np.float32)
def lay(img,cx,cy,k,dim=.2,sh=(9,13)):
    q=HOUSE.copy(); q[...,:3]*=q[...,3:]/255; q=cv2.resize(q,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); a=q[...,3]/255; h,w=a.shape; x0,y0=int(cx-w/2),int(cy-h/2); A=np.zeros((H,W),np.float32); C=np.zeros((H,W,3),np.float32); A[y0:y0+h,x0:x0+w]=a; C[y0:y0+h,x0:x0+w]=q[...,:3]; S=np.zeros_like(A)
    for i in range(1,9): S=np.maximum(S,np.roll(np.roll(A,int(sh[1]*i/4),0),int(sh[0]*i/4),1))
    img=img*(1-.42*blur(S,2)*(1-A))[...,None]; return mix(img,(C/np.maximum(A,.02)[...,None])*(1-dim)+bgr('#7a8a68')*dim,A)
def isle(name,w,h,oy,R0,sx,dp,seed,trees=.5,houses=(),clear=None,fall=None,path=None,dens=26,big=(15,27)):
    """w,h = the picture in game px; oy = where the middle of its top is from the picture's middle (as AEI in game.js); R0 = its half height on top, game px"""
    r=np.random.RandomState(seed); cx,cy=W/2,H/2+oy*2; R=R0*2; p=r.rand(4)*6.28; dx,dy=X-cx,(Y-cy)
    def rad(ang): return 1+.10*np.sin(2*ang+p[0])+.08*np.sin(3*ang+p[1])+.05*np.sin(5*ang+p[2])+.03*np.sin(9*ang+p[3])
    rough=(noise(34,seed+400,3)-.5)*16+(noise(13,seed+401,2)-.5)*6
    def d_(k,sy):   # distance inside the outline, shrunk by k and slid down by sy
        yy=dy-sy; a=np.arctan2(yy/.93,dx/sx); return (R*rad(a)*k-np.hypot(dx/sx,yy/.93))
    top=d_(1,0)+rough*.7; D=R*dp; n=70; t=np.full((H,W),2,np.float32); streak=(noise(120,seed+402,3,sx=.16)-.5); jag=(noise(150,seed+403,3,sx=.2)-.5)
    for i in range(n,-1,-1): q=i/n; k=max(0,(1-q**1.25))**.62; m=d_(k,q*D)+rough*.5+jag*R*.55*q>0; t[m]=np.minimum(t[m],q)
    rock=t<=1; u=np.where(rock,t,1); side=np.clip(-dx/(R*sx),-1,1)
    v=.60+side*.26-u*.42+streak*1.05+(noise(26,seed+404,3)-.5)*.42; led=np.abs(((u*4.2+(noise(90,seed+405,3)-.5)*1.5)%1)-.5); rk=tones(v,['#3f4057','#53536a','#6b687c','#86808c','#a39a9c','#bdb1aa'],seed+6,.05); rk=mix(rk,bgr('#3a3b52'),(1-sm(.03,.09,led))*.38*sm(.06,.16,u)); rk=mix(rk,bgr('#6f8398'),sm(.45,1.05,u)*.38)
    # the meadow hangs over the edge in a ragged lip
    lip=d_(1,9)+rough*.7+(noise(15,seed+407,2,sx=.5)-.5)*20>0; img=rk; img=mix(img,bgr('#2f3a3a'),blur(((d_(1,22)+rough>0)&~(top>0)).astype(np.float32),4)*.55); img=mix(img,tones(noise(20,seed+408),['#4a6034','#56703a'],3),blur((lip&~(top>0)).astype(np.float32),.8))
    g=mix(tones(noise(120,seed+409,4),['#66803e','#718c44','#7e994f'],4),tones(noise(80,seed+410),['#93a65a','#a0b166'],4),sm(.54,.58,noise(150,seed+411,3))); g=mix(g,bgr('#b3ba74'),(1-sm(3,11,top))*sm(-.2,.5,(-dx-dy)/R)*.55); g=mix(g,bgr('#4f6838'),(1-sm(4,20,top))*sm(0,.7,(dx+dy)/R)*.45); H0=[(cx+x*2,cy+y*2,k) for x,y,k in houses]
    if path:
        pd=np.full((H,W),1e3,np.float32); Q=[(cx+x*2,cy+y*2) for x,y in path]
        for a,b in zip(Q[:-1],Q[1:]): L=(b[0]-a[0],b[1]-a[1]); q=np.clip(((X-a[0])*L[0]+(Y-a[1])*L[1])/(L[0]**2+L[1]**2),0,1); pd=np.minimum(pd,np.hypot(X-a[0]-q*L[0],Y-a[1]-q*L[1]))
        g=mix(g,tones(noise(40,seed+412),['#c3a977','#d0b884','#dbc692'],5),1-sm(9,12,pd+(noise(24,seed+413)-.5)*9)); 
    else: pd=np.full((H,W),1e3,np.float32)
    ok=top>16
    for x,y,k in H0: ok&=np.hypot(X-x,Y-y)>k*66
    if clear: c=np.hypot(X-cx,Y-cy); g=mix(g,tones(noise(30,seed+414),['#bfa878','#cdb788','#d8c498'],5),1-sm(clear*2,clear*2+5,c+(noise(26,seed+415)-.5)*16)); ok&=c>clear*2+14
    if fall: k=int(cx+fall[0]*2); ye0=np.where(top[:,k]>0)[0].max(); up=np.clip((ye0-Y)/120,0,1); sc=k+np.sin(Y/70+seed)*5+up*up*46*(1 if fall[0]<0 else -1); ok&=~((np.abs(X-sc)<30)&(Y>ye0-128))
    ok&=pd>24; P=[(x,y,r.uniform(*big),0) for x,y in scatter(260,0,seed+416,ok&(noise(110,seed+417,3)>1-trees),mind=dens)]
    def leaf(xx,yy,Q,z,k): a=np.arctan2(yy,xx)+k; e=.86+.16*np.abs(np.sin(a*4)); q=np.hypot(xx,yy)/Q/e; return np.where(q<1,np.sqrt(np.clip(1-q*q,0,1))*Q*.9+14+np.sin(a*3+k*2+q*5)*np.sin(q*9+k)*.11*Q,-1e3)
    ht,ID=bumps(P,leaf); on=ht>-900; hh=np.where(on,ht,0); s=shade_(hh,.9,36,1.3); tr=tones(light(hh,.8)*.75+ID*.2,['#3b5633','#48663c','#577846','#698a52'],7,.05); g=g*(1-.42*s[...,None]); g=mix(g,tr*(1-.14*s[...,None]),blur(on.astype(np.float32),.6))
    for x,y,k in H0: g=lay(g,x,y,k)
    T=blur((top>0).astype(np.float32),.7); al=np.maximum(blur((rock|lip|on).astype(np.float32),.7),T); on2=blur(on.astype(np.float32),.6); img=mix(img,g,np.maximum(T,on2))
    if fall:
        fx,L,wd=fall; x0=cx+fx*2; k=int(np.clip(x0,0,W-1)); col=np.where(top[:,k]>0)[0]; ye=col.max(); q=(Y-ye)/(L*2); c=x0+np.sin(Y/70+seed)*5+np.clip(-(Y-ye)/120,0,1)**2*46*(1 if fx<0 else -1); hw=wd*(1+.35*np.clip(q,0,1))*(1-.8*np.clip((ye-Y)/110,0,1))+(noise(26,seed+420,2)-.5)*5; m=(1-sm(hw-1.5,hw+1.5,np.abs(X-c)))*(Y>ye-108)*(Y<ye+L*2); fade=1-sm(.45,1,q+(noise(24,seed+421,3)-.5)*.6); wt=tones(noise(70,seed+422,3,sx=.07),['#8fbcc6','#acd0d5','#cfe5e3','#eef5ee'],4,.04); img=mix(img,wt,m); al=np.where(m>al*0+.02,np.maximum(al*(1-m),m*fade)+(al*(1-0))*0+np.where(q<0,m,0),al); al=np.clip(np.maximum(al,np.maximum(blur((rock|lip).astype(np.float32),.7),T)*(1)),0,1)
        ed=np.abs(np.abs(X-c)-hw); img=mix(img,bgr('#6b97a8'),(1-sm(.6,2.2,ed))*(Y>ye)*(m>0)*.6)
    img=finish(img).astype(np.float32); q=np.dstack([img,np.clip(al,0,1)*255]); x0,y0=W//2-w,H//2-h; q=q[y0:y0+2*h,x0:x0+2*w].astype(np.uint8); cv2.imwrite(OUT+name+'.webp',q,[cv2.IMWRITE_WEBP_QUALITY,84]); cv2.imwrite('/tmp/isl_'+name+'.png',q); print(name,q.shape)
ALL=dict(i0=dict(w=200,h=360,oy=-50,R0=66,sx=1.12,dp=1.55,seed=3,clear=44,trees=.62),i1=dict(w=180,h=380,oy=-64,R0=60,sx=1.05,dp=1.7,seed=12,clear=44,trees=.55,fall=(26,150,9)),
 i2=dict(w=280,h=420,oy=-64,R0=76,sx=1.42,dp=1.4,seed=21,trees=.5,houses=((-52,-16,.86),(14,26,.62),(58,-12,.7)),path=((-52,-16),(-12,14),(14,26),(40,8),(58,-12)),fall=(-30,170,10)),
 i3=dict(w=280,h=520,oy=-73,R0=104,sx=1.08,dp=1.35,seed=33,trees=.56,houses=((10,-6,1.25),(-58,34,.7),(-52,-48,.72),(62,46,.7)),path=((-58,34),(-26,44),(8,34),(10,-6),(-30,-26),(-52,-48)),fall=(-44,220,12)),
 i4=dict(w=120,h=220,oy=-37,R0=30,sx=1.28,dp=1.7,seed=41,trees=.7),i5=dict(w=80,h=200,oy=-41,R0=22,sx=.98,dp=2.2,seed=47,trees=.7,big=(14,21)),i6=dict(w=220,h=300,oy=-46,R0=54,sx=1.6,dp=1.35,seed=53,trees=.55,houses=((-36,8,.72),),path=((-36,8),(0,18),(44,6))))
if __name__=='__main__':
    for k in (sys.argv[1:] or ALL): isle(k,**ALL[k])
