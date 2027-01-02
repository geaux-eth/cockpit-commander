# lightning inside GEAUX's painted clouds: each picture lights whole painted shapes near one spot, never the open sky, never a circle -> art/aether/gl0..7.webp; prints [tile, x, y, half size] in game px on the 400 x 1120 tile
import cv2,numpy as np,json,os; R='/home/claude/cockpit-commander/'; rg=np.random.RandomState(5); O=[]
def sm(shape,s,seed): n=cv2.GaussianBlur(np.random.RandomState(seed).randn(*shape).astype(np.float32),(0,0),s); return n/n.std()
for g in (0,1):
    im=cv2.imread(f'{R}art/grounds/ae{g}.webp'); f=cv2.bilateralFilter(im,9,26,7); lab=cv2.cvtColor(f,cv2.COLOR_BGR2HSV); sat=lab[...,1].astype(int); val=lab[...,2].astype(int)
    lev=np.select([sat<34,sat<62,sat<88],[3,2,1],0); lev[(val<150)]=0; lev=cv2.medianBlur(lev.astype(np.uint8),7); cl=lev>0     # 3 cream, 2 pale, 1 soft blue, 0 sky
    dens=cv2.GaussianBlur((lev>1).astype(np.float32),(0,0),90); n=sm(cl.shape,26,g); yy,xx=np.mgrid[0:2240,0:800]; ids=np.zeros(cl.shape,np.int32); k=1; cen=[(0,0,0)]
    for L in (1,2,3):
        c,l,st,ct=cv2.connectedComponentsWithStats((lev==L).astype(np.uint8)); ids[l>0]=l[l>0]+k-1; cen+=[(ct[i][0],ct[i][1],st[i][4]) for i in range(1,c)]; k+=c-1
    cen=np.array(cen,np.float32); pk=[]; d2=dens.copy(); d2[:350]=0; d2[-350:]=0; d2[:,:170]=0; d2[:,-170:]=0
    while len(pk)<4: y,x=np.unravel_index(d2.argmax(),d2.shape); pk.append((x,y)); d2[np.hypot(xx-x,(yy-y))<300]=0
    for X,Y in sorted(pk,key=lambda p:p[1]):
        r=230+rg.randint(0,50); big=cen[:,2]>9000; dr=np.hypot(cen[:,0]-X,cen[:,1]-Y)/r+rg.uniform(-.16,.16,len(cen)); dp=np.hypot(xx-X,yy-Y)/r+n*.13; d=np.where(big[ids],dp,dr[ids]*.6+dp*.4)
        a=np.where(d<.5,1.,np.where(d<.98,.5,0))*cl
        for t in (.9,.4):   # no loose specks
            m=(a>t).astype(np.uint8); c,l,st,_=cv2.connectedComponentsWithStats(m); s=(st[:,4]<260)[l]&(m>0); a[s]=.5 if t>.5 else 0
        a=cv2.medianBlur((a*255).astype(np.uint8),9); H=int(r*1.6); c=im.astype(np.float32)*np.where(lev==3,1.,1.04)[...,None]; c=(c*.78+np.array([255,246,240])*.22).clip(0,255); q=np.dstack([c,a]).astype(np.uint8); q=cv2.copyMakeBorder(q,H,H,H,H,cv2.BORDER_CONSTANT)[Y:Y+2*H,X:X+2*H]; q=cv2.resize(q,None,fx=.75,fy=.75,interpolation=cv2.INTER_AREA); cv2.imwrite(f'{R}art/aether/gl{len(O)}.webp',q,[cv2.IMWRITE_WEBP_QUALITY,80]); O.append([g,int(X/2),int(Y/2),round(H/2)])
print(json.dumps(O)); print(sum(os.path.getsize(f'{R}art/aether/gl{i}.webp') for i in range(len(O)))//1024,'KB')
