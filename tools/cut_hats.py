# GEAUX's sheet of clan trophies (Dec 28, 8:25 pm) cut off its cyan -> art/office/trophies/hat_<clan>.webp. The leftmost (red, spotted) is not used
import cv2,numpy as np; from PIL import Image
O='/home/claude/cockpit-commander/art/office/trophies/'
def noloops(a,al,T=10.5,top=250):
    # the pale half circles that stick out behind each top (GEAUX, Dec 28: "a weird wooden peg circle... crop that part"): gone, and the hat keeps its own dark outline there
    lum=a.mean(2); op=al>.5; pale=(op&(a[...,2]>112)&(a[...,0]>175)&(a[...,1]>140)); pale[top:]=0; n,lab,st,_=cv2.connectedComponentsWithStats(pale.astype(np.uint8)); L=[i for i in range(1,n) if st[i,4]>60 and st[i,1]>100]; print('loops',[tuple(int(v) for v in st[i]) for i in L]); P=np.isin(lab,L).astype(np.uint8); P=cv2.morphologyEx(P,cv2.MORPH_CLOSE,np.ones((5,5)))
    P=cv2.dilate(P,np.ones((7,7))); cloth=(op&(lum>62)&(P==0)).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(cloth); cloth=np.isin(lab,[i for i in range(1,n) if st[i,4]>1500]).astype(np.uint8); d=cv2.distanceTransform(1-cloth,cv2.DIST_L2,5); d=cv2.GaussianBlur(d,(0,0),1.2)
    near=cv2.dilate(P,np.ones((81,81)))>0; return np.where(near,np.minimum(al,np.clip(T-d+.5,0,1)),al)
def cut(src,names):
    a=np.array(Image.open(src).convert('RGB')).astype(np.float32); R,G,B=a[...,0],a[...,1],a[...,2]
    cy=np.clip((np.minimum(G,B)-R)/250,0,1)          # how much cyan is in a pixel: 1 = background, 0 = art
    n,lab=cv2.connectedComponents((cy>.5).astype(np.uint8)); big=[i for i in range(1,n) if (lab==i).sum()>60]; near=cv2.dilate(np.isin(lab,big).astype(np.uint8),np.ones((9,9)))
    al=np.where(near>0,1-cy,1.); al=np.clip((al-.04)/.92,0,1); c=(a-np.array([0,255,255])*(1-al[...,None]))/np.maximum(al[...,None],.02); c=np.clip(c,0,255)
    e=(al<.999)&(al>0); c[e]=np.minimum(c[e],a[e].min(axis=1,keepdims=True)*.0+np.array([46,26,16]))   # the rim is his dark outline, never a cyan tint
    al=noloops(a,al)
    m=(al>.5).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(m); L=sorted([i for i in range(1,n) if 20000<st[i,4]<400000 and st[i,0]>4],key=lambda i:st[i,0]); print([tuple(st[i]) for i in L]); 
    for i,nm in zip(L,names):
        if not nm: continue
        x,y,w,h=st[i,:4]; g=cv2.dilate((lab==i).astype(np.uint8),np.ones((5,5))); im=np.dstack([c,al*255*g]).astype(np.uint8)[max(0,y-3):y+h+3,max(0,x-3):x+w+3]; im=Image.fromarray(im,'RGBA').convert('RGBa'); im=im.resize((round(im.width*480/im.height),480),Image.LANCZOS).convert('RGBA'); im.save(O+f'hat_{nm}.webp',quality=92); print(nm,im.size)
if __name__=='__main__': cut(O+'src/clan_hats_sheet.png',[None,'viking','steam','light','dark'])
