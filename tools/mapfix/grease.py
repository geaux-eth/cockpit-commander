# marks made on the campaign map by hand in red grease pencil, the way an operations room marked its maps (GEAUX, Dec 28: the circle and pin were "too geometric and like modern computer stuff") -> art/map/gp_*.webp, drawn at 3x the map's own 1200 x 800
import numpy as np,cv2; from PIL import Image
O='/home/claude/cockpit-commander/art/map/'; r=np.random.RandomState(4)
def nz(h,w,c,s): q=np.random.RandomState(s).rand(max(2,int(h/c)+2),max(2,int(w/c)+2)).astype(np.float32); return cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC)
def draw(name,w,h,strokes,col=(172,22,22)):
    A=np.zeros((h,w),np.float32)
    for k,(P,wd) in enumerate(strokes):
        P=np.array(P,np.float32); n=len(P); D=np.full((h,w),1e9,np.float32); pr=1+.16*np.interp(np.arange(n),np.arange(0,n+20,20),np.random.RandomState(k+7).uniform(-1,1,len(np.arange(0,n+20,20)))); pr*=np.clip(np.minimum(np.arange(n)/14+.45,(n-1-np.arange(n))/22+.25),0,1)
        for i in range(n-1):
            a,b=P[i],P[i+1]; R=int(wd*1.6)+4; x0,x1=int(max(0,min(a[0],b[0])-R)),int(min(w,max(a[0],b[0])+R)); y0,y1=int(max(0,min(a[1],b[1])-R)),int(min(h,max(a[1],b[1])+R))
            if x1<=x0 or y1<=y0: continue
            Y,X=np.mgrid[y0:y1,x0:x1].astype(np.float32); d=b-a; L=float(d@d)+1e-6; u=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/L,0,1); q=np.hypot(X-a[0]-u*d[0],Y-a[1]-u*d[1])/(wd/2*pr[i]); D[y0:y1,x0:x1]=np.minimum(D[y0:y1,x0:x1],q)
        # wax skips over the paper: solid in the middle of the stroke, broken toward its edges
        g=nz(h,w,2.2,k+20)*.55+nz(h,w,5,k+30)*.45; a=np.clip((1.06-D+(g-.5)*.62)*5,0,1)*np.clip(.72+(g-.36)*2.4,.30,1); A=1-(1-A)*(1-a*.93)
    t=nz(h,w,3,50)[...,None]; C=np.array(col,np.float32)*(.86+.28*t); Image.fromarray(np.dstack([np.clip(C,0,255),A*255]).astype(np.uint8),'RGBA').save(O+name+'.webp',quality=92); print(name,w,h)
# the ring: one quick loop and a bit, never closing on itself exactly
def loop(w,h,rx,ry,t0,turn,dr,s): t=np.linspace(0,1,260); a=t0+t*turn; q=np.random.RandomState(s); f=1+.035*np.sin(a*2+q.rand()*6)+.02*np.sin(a*3+q.rand()*6)+dr*(t-.5); return [(w/2+rx*f[i]*np.cos(a[i])+ry*.10*np.sin(a[i]),h/2+ry*f[i]*np.sin(a[i])-rx*.05*np.cos(a[i])) for i in range(260)]
def line(a,b,bow,s): t=np.linspace(0,1,70); a,b=np.array(a,float),np.array(b,float); d=b-a; n=np.array([-d[1],d[0]])/np.hypot(*d); return [tuple(a+d*u+n*(bow*np.sin(u*3.14)+1.6*np.sin(u*9+s))) for u in t]
draw('gp_ring',600,470,[(loop(600,470,236,176,-2.2,7.35,.13,3),29)])
draw('gp_arrow',260,260,[(line((34,30),(206,214),-16,1),27),(line((128,208),(214,222),6,2)+line((214,222),(208,128),5,4),25)])   # points at the next place
draw('gp_check',260,240,[(line((40,122),(100,196),5,1)+line((100,196),(226,36),12,3),28)])
