# Shield art (GEAUX's sheet, Dec 25). The game keeps the sheet's glass shards; the bubble frames go only into the comparison film.
import sys, io, base64, json, cv2, numpy as np
sys.path.insert(0,'tools'); from cut_sheet3 import pieces
from PIL import Image
ps=[p for _,p in pieces('art/fx3/shield_sheet.png',60,0)]
def b64(a,h=None,w=None):
    im=Image.fromarray(cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA))
    if h: im=im.resize((round(im.width*h/im.height),h),Image.LANCZOS)
    o=io.BytesIO(); im.save(o,'WEBP',quality=88,method=6); return 'data:image/webp;base64,'+base64.b64encode(o.getvalue()).decode()
def glass(a):   # let the plane show through: only the flat teal turns see-through, the outline and the cream shine stay solid
    c=a.astype(np.float32); hsv=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2HSV); teal=(hsv[...,0]>65)&(hsv[...,0]<105)&(hsv[...,2]>90)&(hsv[...,1]>35)
    t=cv2.GaussianBlur(teal.astype(np.float32),(0,0),1.1); c[...,3]*=1-.62*t; return c.astype(np.uint8)
shards={f'shard{i+1}':b64(ps[k],64) for i,k in enumerate([6,12,17,22,25,30])}
bubble={}
for i,k in enumerate([3,2,0,1,5,4]): bubble[f'bub{i+1}']=(glass(ps[k]))
for i,k in enumerate([8,9]): bubble[f'bubx{i+1}']=glass(ps[k])
sheet=dict((n,(b64(a),a.shape[1],a.shape[0])) for n,a in bubble.items())
json.dump({'shards':shards,'bubble':{k:v[0] for k,v in sheet.items()}},open('/home/claude/work/shield_art.json','w'))
print({k:len(v)//1024 for k,v in shards.items()},{k:(v[1],v[2]) for k,v in sheet.items()})
