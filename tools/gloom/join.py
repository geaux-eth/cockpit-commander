# gwJ = where the drowned wood opens onto the black lake: gw0 at the bottom, gw1 at the top, cut along the line where the two differ least. Also what stands above the water (gwT*: DOOMTOOTH swims behind it) and land.json: 25 x 70 squares a stretch, 0 open water, 1 land, 2 a tree or a walkway
import json,numpy as np,cv2
R='/home/claude/cockpit-commander/'; g=[cv2.imread(R+f'art/grounds/gw{k}.webp') for k in(0,1)]; t=[cv2.imread(R+f'tools/gloom/src/gw{k}_top.png',0) for k in(0,1)]
d=cv2.GaussianBlur(np.abs(g[0].astype(np.float32)-g[1]).max(-1),(0,0),2)+np.maximum(t[0],t[1])*3.; a,b=700,1540; C=d[a:b].T; W,H=C.shape; Q=C.copy(); B=np.zeros((W,H),int)
for x in range(1,W):
    P=np.stack([np.roll(Q[x-1],k)+abs(k)*1.2 for k in range(-3,4)]); P[:,:3]=1e9; P[:,-3:]=1e9; B[x]=P.argmin(0)-3; Q[x]+=P.min(0)
y=[int(Q[-1].argmin())]
for x in range(W-1,0,-1): y.append(y[-1]-B[x][y[-1]])
y=np.array(y[::-1])+a; print('seam cost per px',Q[-1].min()/W,y.min(),y.max()); m=(np.arange(2240)[:,None]>=y[None]); m3=m[...,None]
j=np.where(m3,g[0],g[1]); tj=np.where(m,t[0],t[1]); cv2.imwrite(R+'art/grounds/gwJ.webp',j,[cv2.IMWRITE_WEBP_QUALITY,84])
L={}
for k,(im,tp) in {'0':(g[0],t[0]),'J':(j,tj),'1':(g[1],t[1])}.items():
    al=cv2.GaussianBlur(tp,(0,0),.6); o=np.dstack([im,al]); o[al<4]=0; cv2.imwrite(R+f'art/gloom/gwT{k}.webp',o,[cv2.IMWRITE_WEBP_QUALITY,80])
    big=cv2.erode((tp>128).astype(np.uint8),np.ones((13,13),np.uint8)); big=cv2.dilate(big,np.ones((29,29),np.uint8)); G=[]
    for r in range(70): G.append(''.join('1' if big[r*32:r*32+32,c*32:c*32+32].mean()>.4 else '2' if (tp[r*32:r*32+32,c*32:c*32+32]>128).mean()>.12 else '0' for c in range(25)))
    L[k]=G
json.dump(L,open(R+'tools/gloom/land.json','w')); print('\n'.join(L['0'][:36])); cv2.imwrite('/tmp/gwJ.jpg',cv2.resize(j,None,fx=.55,fy=.55))
