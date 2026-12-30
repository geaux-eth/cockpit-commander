# dg5's last stretch takes its top edge from dg6, so the fjord opens onto the sea without a seam; then the land maps go to tools/daggers/land.json
import cv2,numpy as np,json
O='/home/claude/cockpit-commander/art/grounds/'; a,b=[cv2.imread(O+f'dg{k}.webp').astype(np.float32) for k in (5,6)]
m=np.clip((np.arange(2240)-130)/110,0,1)[:,None,None]; a=b*(1-m)+a*m; cv2.imwrite(O+'dg5.webp',np.clip(a,0,255).astype(np.uint8),[cv2.IMWRITE_WEBP_QUALITY,84])
json.dump({k:open(f'/tmp/ground_dg{k}.txt').read().split(',') for k in (0,1,2,3,5,6)},open('/home/claude/cockpit-commander/tools/daggers/land.json','w'))
