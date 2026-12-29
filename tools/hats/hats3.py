import cv2,numpy as np
from draw import svg,P,INK,bg,K1,K2,star,patch,skull
SX,SY,CX,CY=1.24,1.10,166,214
def T(p): return ((p[0]-CX)*SX,(p[1]-CY)*SY)
def cr(pts,closed=True,t=.5):   # smooth curve through the points
    p=[T(q) for q in pts]; n=len(p); s=f'M{p[0][0]:.1f},{p[0][1]:.1f} '
    for i in range(n if closed else n-1):
        a,b,c,d=[p[(i+k)%n] if closed else p[min(max(i+k,0),n-1)] for k in(-1,0,1,2)]
        s+=f'C{b[0]+(c[0]-a[0])*t/3:.1f},{b[1]+(c[1]-a[1])*t/3:.1f} {c[0]-(d[0]-b[0])*t/3:.1f},{c[1]-(d[1]-b[1])*t/3:.1f} {c[0]:.1f},{c[1]:.1f} '
    return s+('Z' if closed else '')
def C(pts,t=1.): return cr(pts,True,t*.5*1.0+.0) if 0 else cr(pts,True,.5)
RIGHT=[(224,176),(212,216),(199,256),(184,298),(167,342),(149,386),(131,428),(114,464)]
LEFT=[(28,420),(40,384),(53,346),(65,308),(76,272),(86,236),(94,206),(100,184)]
BAND=[*RIGHT,(98,480),(76,478),(50,464),(30,444),*LEFT,(109,167),(126,149),(152,141),(181,142),(207,154)]
BODY=[(196,164),(232,178),(270,206),(304,246),(330,298),(345,358),(349,424),(344,494),(335,564),(327,632),(323,696),(319,758),(304,812),(272,838),(246,828),(250,806),(272,780),(282,736),(279,682),(266,626),(240,580),(204,546),(164,518),(130,492),(100,456),(130,360)]
def tones():
    M=np.load('mask.npy'); im=cv2.imread('ref_beanie.jpg')[:,:,2].astype('float32')
    B=np.zeros_like(M); cv2.fillPoly(B,[np.array(BAND,int)],1); B=cv2.dilate(B,np.ones((5,5))); W=(M*(1-B)).astype('float32')
    L=cv2.GaussianBlur(im*W,(0,0),10)/np.maximum(cv2.GaussianBlur(W,(0,0),10),1e-3); return L,W
def shape(mask,eps=2.2,mn=500):
    m=cv2.resize(mask.astype('uint8')*255,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC); m=(cv2.GaussianBlur(m,(0,0),14)>127).astype('uint8'); o=[]
    for c in cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:
        if cv2.contourArea(c)<mn*16: continue
        q=cv2.approxPolyDP(c,eps*4,True)[:,0]/4.; 
        if len(q)>3: o.append(cr([tuple(v) for v in q]))
    return o
def taper(pts,w):   # an ink crease that swells and thins
    p=np.array([T(q) for q in pts],float); t=np.linspace(0,1,40); k=np.linspace(0,1,len(p)); from scipy.interpolate import CubicSpline
    s=CubicSpline(k,p)(t); d=np.gradient(s,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; n=np.stack([-d[:,1],d[:,0]],1); h=(w/2*np.sin(np.pi*t**.7))[:,None]
    q=np.vstack([s+n*h,(s-n*h)[::-1]]); return 'M'+' L'.join(f'{a:.1f},{b:.1f}' for a,b in q)+'Z'
PAL=dict(light=dict(c='#efc266',h='#f6d58a',s='#d79c40',ss='#b97c2c',l='#6d4218',m='#c98429',mh='#db9b3e',ms='#a2641f',ml='#653a14'),
          dark=dict(c='#9d6086',h='#ad7196',s='#804a6b',ss='#673756',l='#3a1b30',m='#83476c',mh='#955a7e',ms='#673454',ml='#3a1b30'))
def ribs(q):
    o=''; import bisect
    R=np.array(RIGHT,float); Lf=np.array(LEFT[::-1],float); f=lambda A,t:np.array([np.interp(t,np.linspace(0,1,len(A)),A[:,k]) for k in(0,1)])
    for t in np.linspace(.09,.93,8):
        a,b=f(R,t),f(Lf,t); m=(a+b)/2+np.array([4,9.]); a=a*.93+b*.07; b=b*.9+a*.1
        o+=P(taper([a,(a+m)/2+[0,2],m,(b+m)/2+[0,2],b],6.5),q['ml'],0,'opacity=".5"')
    return o
def hat3(k):
    q=PAL[k]; o=[P(cr(BODY),q['c']),'<g clip-path="url(#c3)">']
    o.append(P(cr([(232,176),(268,212),(296,262),(312,322),(316,388),(308,450),(298,510),(290,450),(284,380),(270,314),(250,256),(234,212)]),q['h']))
    o.append(P(cr([(104,462),(150,494),(200,524),(242,560),(272,604),(292,660),(300,720),(296,780),(276,822),(230,850),(230,700),(200,600),(110,510)]),q['s']))
    o.append(P(cr([(338,440),(322,490),(296,528),(262,548),(222,554),(256,582),(280,622),(298,664),(318,610),(334,548),(346,490)]),q['s']))
    o.append(P(cr([(240,184),(234,226),(220,272),(202,318),(184,362),(168,406),(156,446),(152,496),(100,490),(100,440),(160,320),(212,180)]),q['s']))
    o.append(P(cr([(232,186),(219,228),(205,270),(189,312),(172,354),(155,396),(140,436),(128,480),(100,480),(110,420),(160,310),(210,186)]),q['ss']))
    if k=='light': o+=[patch(*T((274,262)),25,'#b0731f',20),patch(*T((214,440)),30,'#b0731f',26),patch(*T((312,414)),25,'#b0731f',6,.75),patch(*T((304,640)),21,'#b0731f',6,.7)]
    else: o+=[skull(*T((280,280)),.84,'#5c2c4a',q['c'],24),skull(*T((214,440)),.96,'#5c2c4a',q['c'],24),skull(*T((308,436)),.76,'#5c2c4a',q['c'],8,.85),skull(*T((304,640)),.56,'#5c2c4a',q['c'],6,.8)]
    for pts,w in (([(232,540),(266,528),(294,502),(314,464),(324,420)],13),([(240,204),(252,244),(256,288),(250,336)],8),([(140,474),(170,494),(202,510),(230,530)],9),([(288,560),(300,590),(306,616)],7),([(306,690),(306,730),(300,766),(284,796)],8)): o.append(P(taper(pts,w),q['l']))
    o+=['</g>',P(cr(BODY),'none',14)]
    if k=='light': o+=[P(star(*T((222,350)),50,24),'#a87630',0,'transform="translate(6,9)" opacity=".7"'),P(star(*T((222,350)),50,24),'#fbe9c4',12)]
    if k=='smoke':
        A=[(232,186),(236,206),(226,250),(208,298),(188,346),(168,394),(150,440),(136,482),(136,502),(150,506),(166,494),(172,480),(188,496),(184,520),(162,534),(132,534),(108,518),(98,496),(106,458),(140,370),(178,280),(208,200)]
        o+=[P(cr(A),'#bf9ac8',12),P(cr([(222,220),(196,284),(158,372),(120,462),(116,494),(132,516),(158,518),(142,526),(116,514),(104,494),(112,456),(146,370),(186,280),(212,212)]),'#9c76ab')]
    o+=[P(cr(BAND),q['m']),'<g clip-path="url(#b3)">',
        P(cr([(104,176),(130,158),(146,186),(136,232),(118,284),(98,340),(78,392),(62,440),(36,432),(44,376),(68,300),(90,226)]),q['mh']),
        P(cr([(228,172),(204,212),(190,252),(175,292),(158,336),(140,380),(122,420),(104,452),(84,476),(110,500),(136,440),(190,310),(232,200)]),q['ms']),ribs(q),'</g>',P(cr(BAND),'none',14)]
    return ''.join(o)
D3=f'<clipPath id="c3"><path d="{cr(BODY)}"/></clipPath><clipPath id="b3"><path d="{cr(BAND)}"/></clipPath>'
if __name__=='__main__':
    IM=f'<image xlink:href="data:image/png;base64,{bg}" width="1320" height="1320"/>'; b=IM
    for K,k in ((K1,'light'),(K2,'dark')):
        G=f'translate({K[0]-4},{K[1]+2}) scale(1.06)'
        b+=f'<g transform="translate(18,22)" opacity=".3"><g transform="{G}"><path d="{cr(BODY)}"/><path d="{cr(BAND)}"/></g></g><g transform="{G}" filter="url(#hand)">{hat3(k)}</g>'
    svg('rack3',1320,1320,b,D3)
