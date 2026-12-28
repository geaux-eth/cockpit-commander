# the map without its drawn airfield, for the takeoff (a 3D Eastway stands there instead): one patch, x 680-955, y 470-670
import cv2,numpy as np
exec(open('move2.py').read().split('# 1. the old boot spot')[0]); M=cv2.imread(R+'mapClose_v9.png'); rng=np.random.default_rng(7)
bp=[np.array([(733,552),(752,518),(790,508),(830,510),(832,495),(886,498),(888,514),(846,522),(862,535),(880,540),(880,566),(860,572),(870,585),(928,634),(922,642),(882,644),(800,584),(772,586),(733,580)]),np.array([(692,584),(700,578),(738,578),(745,574),(754,578),(802,586),(806,604),(803,640),(694,636)])]; hole=np.zeros(M.shape[:2],np.uint8); cv2.fillPoly(hole,bp,255); hole=cv2.dilate(hole,np.ones((5,5),np.uint8))
keep=M.copy(); M=cv2.inpaint(M,hole,4,cv2.INPAINT_TELEA)
for y in range(492,652,7):
    for x in range(690,935,17):
        if hole[min(y,799),x]==0 and hole[max(0,y-8):y+8,max(0,x-14):x+14].max()==0: continue
        s=G[0] if rng.random()<.75 else G[1]; s=s[:,::-1] if rng.random()<.5 else s; lay(s,x+rng.integers(-5,6),y+rng.integers(-2,3))
m=soft((cv2.dilate(hole,np.ones((5,5),np.uint8))>0),2); M=np.clip(keep*(1-m)+M*m,0,255).astype(np.uint8); cv2.imwrite('/home/claude/up/field.png',M[470:670,680:955]); cv2.imwrite('/tmp/s.jpg',cv2.resize(M[470:670,680:955],(1375,1000)))
