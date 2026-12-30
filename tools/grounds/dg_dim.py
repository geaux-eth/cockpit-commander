# the snow is turned down in the middle of dg2 and dg3, so the planes over it are what you see. Run once, straight after grounds.py dg2 dg3
import cv2,numpy as np
O='/home/claude/cockpit-commander/art/grounds/'
for k in (2,3):
    a=cv2.imread(O+f'dg{k}.webp').astype(np.float32); y=np.arange(2240); r=lambda u:np.clip(u,0,1)**2*(3-2*np.clip(u,0,1)); m=(r((y-230)/420)*r((2010-y)/420))[:,None,None]
    lum=a.mean(2,keepdims=True); t=np.array([168,138,112],np.float32); hi=np.clip((lum-120)/110,0,1); b=a*.92; b=b*(1-.22*hi)+t*(.22*hi); cv2.imwrite(O+f'dg{k}.webp',np.clip(a*(1-m)+b*m,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
