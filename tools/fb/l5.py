# Each clan's own parked trucks (the Mushroom Clan's red spots don't belong at the others' bases), daylight at Gloomwater, and guns that shoot straighter by day.
import base64, io, numpy as np
from PIL import Image
im=Image.open('art/jobs/truck.webp').convert('RGBA'); A=np.asarray(im).astype(float); R,G,B,a=[A[...,i] for i in range(4)]; h=A.shape[0]
red=(R>1.45*G)&(R>90)&(a>40); ys=np.where(red.sum(1)>red.sum(1).max()*.5)[0]; y0,y1=ys[0],ys[-1]; yy=np.arange(h)[:,None]*np.ones((1,A.shape[1]))
spot=(R>150)&(G>120)&(yy>y0)&(yy<y1)&(a>40)&~red; base=np.median(R[red])
import cv2
k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17)); hole=(cv2.dilate(spot.astype(np.uint8),k)>0)&(yy>y0)&(yy<y1)   # the spots with the ring round each
C={1:(103,140,58),2:(108,124,140),3:(156,98,52),4:(176,210,222),5:(122,90,152)}; out=[]
for k,c in C.items():
    O=A.copy(); t=np.where(hole,1,np.clip(R/base,.35,1.15)); m=red|hole
    for i in range(3): O[...,i]=np.where(m,np.clip(c[i]*t,0,255),O[...,i])
    q=Image.fromarray(O.astype(np.uint8)); q.save(f'art/jobs/truck{k}.webp',quality=92); out.append(q)
s=Image.new('RGB',(im.width*6,h),(200,190,170))
for i,q in enumerate([im]+out): s.paste(q,(i*im.width,0),q)
s.save('/home/claude/r7/trucks.png')
p='master.html'; s=open(p,encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
i=s.index('UIK.j_truck = '); s=s[:i]+''.join("UIK.j_truck%d = 'data:image/webp;base64,%s';\n"%(k,base64.b64encode(open(f'art/jobs/truck{k}.webp','rb').read()).decode()) for k in C)+s[i:]
r("q.k === 'truck' ? 'j_truck' :","q.k === 'truck' ? 'j_truck' + (J.a || '') :")
r("const day = J.k === 'raid'; if (!day) {","const day = J.k === 'raid'; if (day && J.a === 5) { cx.save(); cx.globalCompositeOperation = 'screen'; cx.fillStyle = '#4a4560'; cx.fillRect(-20, -60, W + 40, H + 120); cx.restore() } if (!day) {")
r("J.k === 'raid' ? 40 - 16 * pass :","J.k === 'raid' ? 36 - 14 * pass :")
r("J.flT = lit ? .46 : .9 - .25 * pass","J.flT = lit ? .46 : (J.k === 'raid' ? .8 : .9) - .25 * pass")
r("if (J.trip <= 0) { J.trip = 2.9; for (let i = 0; i < 2; i++) later.push({ t: .01 + i * .45","if (J.trip <= 0) { J.trip = 2.7; for (let i = 0; i < 2; i++) later.push({ t: .01 + i * .45")
open(p,'w',encoding='utf-8').write(s)
