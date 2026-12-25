import cv2,numpy as np
im=cv2.imread('/home/claude/cockpit-commander/art/pilots/kit/cock1358_kit_v3.png'); H,W=im.shape[:2]; f=im.astype(int); b,g,r=f[...,0],f[...,1],f[...,2]
cy=(b>170)&(g>170)&(r<120)
z=[(40,60),(140,52),(172,70),(205,58),(214,92),(214,110),(196,120),(172,146),(148,184),(136,212),(110,222),(98,246),(92,276),(100,292),(116,300),(104,340),(92,388),(80,440),(74,478),(60,492),(20,500),(20,60)]
m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.array([(200+x/1.6,320+y/1.6) for x,y in z],np.float32).round().astype(np.int32)],1)
z2=[(262,340),(250,372),(240,400),(252,410),(256,424),(250,440),(250,482),(238,506),(226,500),(222,488),(232,452),(244,400)]
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); ol=(hsv[...,0]>=18)&(hsv[...,0]<=33)&(hsv[...,1]>95)&(hsv[...,2]>50)&(hsv[...,2]<190); bx=np.zeros((H,W),bool); bx[560:650,335:368]=1; ol&=bx
fig=(~cy)&(m==0)&~ol; fig[:,850:]=0
n,l,st,_=cv2.connectedComponentsWithStats(fig.astype(np.uint8)); fig=l==1+np.argmax(st[1:,4])
A=cv2.GaussianBlur(fig.astype(np.float32),(0,0),.7)[...,None]
def place(n,s,dx,dy,only=None):
    o=cv2.imread(n+'.png',-1); 
    if only is not None:
        i=np.load(n+'.npy'); m=np.isin(i,only).astype(np.uint8); m=cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13))); o[...,3]=np.where(m>0,o[...,3],0)
    M=np.float32([[s,0,dx],[0,s,dy]]); pre=o.astype(np.float32); pre[...,:3]*=pre[...,3:]/255; w=cv2.warpAffine(cv2.GaussianBlur(pre,(0,0),.9),M,(W,H),flags=cv2.INTER_AREA); return w[...,:3],w[...,3:]/255
import sys
out=np.zeros((H,W,3),np.float32); out[:]=(255,255,0)
S=.43; c,a=place('pack',S,565-885*S+float(sys.argv[1]),530-587*S+float(sys.argv[2]))
out=out*(1-a)+c
im2=im.copy(); near=cv2.dilate((m>0).astype(np.uint8),np.ones((5,5)))>0; edge=near&(fig)&(m==0); im2[edge]=np.minimum(im2[edge],40) if False else im2[edge]
out=out*(1-A)+im*A
right=np.zeros((H,W),bool); right[:, 850:]=~cy[:,850:]; right[352:768,1012:1260]=0; right[382:768,994:1260]=0; right[396:768,960:1260]=0
R=right.astype(np.float32)[...,None]; out=out*(1-R)+im*R
# helmet strap tail sits left of the box
c,a=place('loose',.4,1128-760*.4+float(sys.argv[3]),572-650*.4+float(sys.argv[4])); out=out*(1-a)+c
cv2.imwrite('sheet.png',np.clip(out,0,255).astype(np.uint8))
