import cairocffi as C, numpy as np, cv2
S='/mnt/user-data/uploads/8bc1b1e9-image.png'; im=cv2.imread(S)[:,:,:3]; H,W=im.shape[:2]
def layer(f):
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H); c=C.Context(s); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); f(c); a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4).astype(np.float32); return a[:,:,:3],a[:,:,3:]/255
rgb=lambda c,q:c.set_source_rgb(*[v/255 for v in q])
def sp(c,P,close=False,t=.17):   # smooth through points; a third number makes a corner
    n=len(P); g=lambda i:P[i%n] if close else P[max(0,min(n-1,i))]
    c.move_to(*P[0][:2])
    for i in range(n if close else n-1):
        a,b,p,q=g(i),g(i+1),g(i-1),g(i+2); k=lambda u:0 if len(u)>2 else t
        c.curve_to(a[0]+(b[0]-p[0])*k(a),a[1]+(b[1]-p[1])*k(a),b[0]-(q[0]-a[0])*k(b),b[1]-(q[1]-a[1])*k(b),b[0],b[1])
    if close: c.close_path()
BL=(4,3,3); O=(139,134,82); OD=(118,113,66); OL=(152,147,93); SH=(51,50,51)
# where the new vest may go: his torso, behind the tools, belt, sleeves, strap and chin
T=np.zeros((H,W),np.uint8); P=lambda p,v:cv2.fillPoly(T,[np.array(p,np.int32)],v)
P([(395,644),(388,662),(368,688),(358,718),(374,738),(392,770),(401,800),(400,812),(382,858),(372,868),(380,880),(376,898),(362,920),(346,932),(322,932),(311,964),(300,1000),(300,1033),(392,1043),(492,1041),(500,1047),(568,1048),(578,1030),(590,1022),(690,1019),(704,1036),(778,1025),(790,1019),(794,1002),(790,975),(806,958),(812,925),(816,905),(826,885),(826,840),(806,834),(800,820),(794,794),(791,740),(770,690),(738,658),(706,642),(660,655),(560,664),(470,658)],1)
P([(346,938),(330,948),(313,964),(309,985),(314,1006),(329,1026),(337,1040),(337,1080),(389,1080),(391,1046),(400,1031),(416,1010),(422,985),(418,961),(406,945),(388,937),(379,941),(375,952),(373,974),(359,974),(358,946)],0)
P([(418,1085),(429,1000),(432,985),(444,971),(462,966),(479,973),(487,990),(488,1010),(478,1090)],0)
def draw(c):
    # shirt under it, cuff of the far sleeve where the old tie sat
    rgb(c,SH); c.rectangle(590,846,66,220); c.rectangle(798,838,32,70); c.fill()
    
    rgb(c,BL); c.set_line_width(6); sp(c,[(628,842),(628,880),(624,950),(623,1048)]); c.stroke()
    for y in (868,960): c.arc(622,y,13,0,7); rgb(c,BL); c.fill(); c.arc(622,y,8.5,0,7); rgb(c,(240,124,66)); c.fill()
    # side of the vest behind his arm
    rgb(c,OD); sp(c,[(402,800,1),(376,868),(372,905),(340,930),(306,960),(296,1050,1),(440,1050,1),(430,900)],True); c.fill()
    # panels
    L=[(388,640,1),(356,716,1),(392,768),(408,815),(412,880),(414,960),(414,1060,1),(599,1060,1),(599,960),(594,880),(580,815),(552,750),(512,694),(462,650,1)]
    R=[(662,650,1),(664,690),(658,750),(648,815),(643,890),(644,960),(646,1050,1),(792,1040,1),(797,970),(804,915),(800,860),(793,790),(787,735),(766,690),(736,656),(708,636,1)]
    for Q in (L,R):
        sp(c,Q,True); rgb(c,O); c.fill_preserve(); rgb(c,BL); c.set_line_width(12); c.stroke()
    # one darker step down the outer side
    c.save(); sp(c,L,True); c.clip(); rgb(c,OD); sp(c,[(340,640,1),(340,1060,1),(432,1060,1),(430,960),(428,880),(422,815),(406,764),(376,716),(392,650)],True); c.fill(); c.restore()
    c.save(); sp(c,R,True); c.clip(); rgb(c,OD); sp(c,[(830,640,1),(830,1060,1),(780,1050,1),(783,960),(788,890),(782,800),(774,740),(752,690),(720,650)],True); c.fill(); c.restore()
    for Q in (L,R): sp(c,Q,True); rgb(c,BL); c.set_line_width(12); c.stroke()
    # stitching along the front edges
    c.set_dash([15,9]); c.set_line_width(3.6); rgb(c,(62,58,30)); sp(c,[(446,664),(494,706),(534,760),(562,820),(576,884),(581,960),(581,1040)]); c.stroke(); sp(c,[(680,662),(682,694),(676,752),(666,818),(661,888),(662,960),(664,1030)]); c.stroke(); c.set_dash([])
    # pockets: box, flap, steel snap
    def pocket(a,b,d,e,fl,snaps=1):
        m=lambda p,q,t:(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t); r=.13
        def quad(a,b,d,e,rr,top=True):
            c.new_path(); c.move_to(*m(a,b,rr if top else 0)); c.line_to(*m(a,b,1-(rr if top else 0)))
            if top: c.curve_to(*b,*b,*m(b,d,rr))
            c.line_to(*m(b,d,1-rr)); c.curve_to(*d,*d,*m(d,e,rr)); c.line_to(*m(d,e,1-rr)); c.curve_to(*e,*e,*m(e,a,rr))
            if top: c.line_to(*m(e,a,1-rr)); c.curve_to(*a,*a,*m(a,b,rr))
            c.close_path()
        quad(a,b,d,e,r); rgb(c,OL); c.fill_preserve(); rgb(c,BL); c.set_line_width(7); c.stroke()
        a2,b2=m(a,e,-.03),m(b,d,-.03); a2=(a2[0]-4,a2[1]); b2=(b2[0]+4,b2[1]); d2,e2=m(b,d,fl),m(a,e,fl); d2=(d2[0]+4,d2[1]); e2=(e2[0]-4,e2[1]); quad(a2,b2,d2,e2,.16); rgb(c,O); c.fill_preserve(); rgb(c,BL); c.set_line_width(7); c.stroke()
        x,y=m(m(e2,d2,.5),m(a2,b2,.5),.3); c.arc(x,y,8.5,0,7); rgb(c,BL); c.fill(); c.arc(x,y,5,0,7); rgb(c,(214,208,200)); c.fill()
        c.set_dash([11,8]); c.set_line_width(3); rgb(c,(62,58,30)); q0,q1=m(e,a,.12),m(d,b,.12); c.move_to(*m(q0,q1,.14)); c.line_to(*m(q0,q1,.86)); c.stroke(); c.set_dash([])
    pocket((440,790),(543,786),(560,872),(444,878),.44); pocket((444,905),(566,900),(570,1012),(446,1018),.36)
    pocket((690,788),(766,792),(776,872),(684,874),.44); pocket((680,900),(782,902),(778,1000),(682,1006),.36)
hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV); box=np.zeros((H,W),bool); box[640:1012,290:812]=True
box[640:700,740:]=False
y=box&(hsv[...,0]>15)&(hsv[...,0]<29)&(hsv[...,1]>95)&(hsv[...,2]>14)
base=im.copy().astype(np.float32); k=(hsv[...,2].astype(np.float32)/238).clip(0,1)[...,None]; base=np.where(y[...,None],np.array(OD[::-1],np.float32)*k,base); im=base
F,A=layer(draw); m=cv2.GaussianBlur(T.astype(np.float32),(0,0),.6)[:,:,None]; A=A*m; out=im*(1-A)+F*m   # F is premultiplied
out=out.clip(0,255).astype(np.uint8); cv2.imwrite('rac.png',out)
b=cv2.imread('/mnt/user-data/uploads/e42c0b86-image.png')[:,:,:3]
cv2.imwrite('v.png',np.hstack([cv2.resize(out[590:1190,270:890],(1240,1200),interpolation=3),cv2.resize(out,(800,1200),interpolation=cv2.INTER_AREA),cv2.resize(b,(800,1200),interpolation=cv2.INTER_AREA)]))

def z(a,x0,y0,x1,y1,q): return cv2.resize(a[y0:y1,x0:x1],None,fx=q,fy=q,interpolation=cv2.INTER_CUBIC)
cv2.imwrite('z.png',np.hstack([z(out,285,880,535,1080,4.4),z(out,560,880,840,1080,4.4)])); cv2.imwrite('z2.png',np.hstack([z(out,330,630,600,880,4),z(out,580,630,850,880,4)]))
