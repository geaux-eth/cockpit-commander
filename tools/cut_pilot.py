# Cuts a full-body pilot off his flat cyan background: cut_pilot.py <kit picture> <cut-out png> <webp name>
import cv2,numpy as np,base64,re,json,asyncio,sys
R='/home/claude/cockpit-commander/'
# bear cut-out
a=cv2.imread(R+'art/pilots/kit/'+sys.argv[1]+'')[:,:,:3].astype(np.float32); b,g,r=cv2.split(a); cy=np.clip((np.minimum(b,g)-r)/235,0,1); cy[cy<.10]=0
hard=(cy>.5).astype(np.uint8); near=cv2.dilate(hard,np.ones((7,7)))>0; al=np.where(near,1-cy,1.); f=a.copy(); m=near&(al<.995); f[m]=np.maximum(0,(a[m]-np.array([255,255,0])*cy[m][:,None])/np.maximum(al[m][:,None],.05)); f=np.clip(f,0,255)
n,l,st,_=cv2.connectedComponentsWithStats((al>.4).astype(np.uint8)); k=1+np.argmax(st[1:,4]); print('pieces',[int(v) for v in st[1:,4]][:8]); al[cv2.dilate((l==k).astype(np.uint8),np.ones((7,7)))==0]=0;   # keep only the pilot, not loose gear beside him
al[al<.03]=0
y,x=np.where(al>.05); o=np.dstack([f*al[...,None],al*255])[y.min():y.max()+1,x.min():x.max()+1]; h=557; w=round(o.shape[1]*h/o.shape[0]); o=cv2.resize(o,(w,h),interpolation=cv2.INTER_AREA); o[...,:3]/=np.maximum(o[...,3:]/255,1e-3); o=np.clip(o,0,255).astype(np.uint8); print(o.shape); cv2.imwrite('/home/claude/vest/'+sys.argv[3]+'',o,[cv2.IMWRITE_WEBP_QUALITY,90]); cv2.imwrite(R+'art/pilots/kit/'+sys.argv[2]+'',o)
