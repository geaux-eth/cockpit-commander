# Draws the way GEAUX's own clan aircraft are drawn (art/clans/light_turn_raw.png): fat black outline, thin ink inside, flat paint, one soft shade along the low right side, panel lines and rivets. Straight from above. 10 units = 1 game pixel
import math,subprocess,base64,io,numpy as np,cv2; from PIL import Image
INK='#0a0706'; CRM='#f8e2c0'; CRMd='#e3c69c'; YEL='#fdd046'; YELd='#eca92e'; YELl='#ffe68c'; WH='#fdfdfa'; BL='#c1dee4'; BL2='#a9ccd6'; BL3='#dcecee'; GUN='#5b554d'; GUNd='#403b36'; GUNl='#8c857a'; NAVY='#2b4a86'; STO='#cdb793'; STOd='#b39a75'; DKF='#8a7357'
R='/home/claude/cockpit-commander/art/'
pol=lambda r,a,cx=0,cy=0:(cx+math.sin(a)*r,cy+math.cos(a)*r)
def P(pts,r=0,close=True):   # a path through points, corners rounded by r
    n=len(pts); 
    if not r: return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in pts)+('Z' if close else '')
    o=[]
    for i in range(n):
        p,c,q=pts[i-1],pts[i],pts[(i+1)%n]; 
        if not close and i in(0,n-1): o.append(('M' if i==0 else 'L')+f'{c[0]:.1f} {c[1]:.1f}'); continue
        def tw(a,b): d=math.dist(a,b) or 1; k=min(r,d/2)/d; return (a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k)
        a,b=tw(c,p),tw(c,q); o.append(('L' if o else 'M')+f'{a[0]:.1f} {a[1]:.1f} Q{c[0]:.1f} {c[1]:.1f} {b[0]:.1f} {b[1]:.1f}')
    return ' '.join(o)+('Z' if close else '')
def C(cx,cy,rx,ry=None): ry=ry or rx; return f'M{cx-rx:.1f} {cy:.1f}a{rx:.1f} {ry:.1f} 0 1 0 {2*rx:.1f} 0a{rx:.1f} {ry:.1f} 0 1 0 {-2*rx:.1f} 0Z'
def S(pts,close=True):   # a smooth curve through points
    n=len(pts); g=lambda i:pts[i%n] if close else pts[max(0,min(n-1,i))]; o=f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n if close else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); o+=f'C{b[0]+(c[0]-a[0])/6:.1f} {b[1]+(c[1]-a[1])/6:.1f} {c[0]-(d[0]-b[0])/6:.1f} {c[1]-(d[1]-b[1])/6:.1f} {c[0]:.1f} {c[1]:.1f}'
    return o+('Z' if close else '')
class Pic:
    def __init__(s,w,h,o=11): s.w,s.h,s.b,s.d,s.n,s.o=w,h,[],[],0,o
    def raw(s,t): s.b.append(t); return s
    def line(s,d,w=4,c=INK,cap='round',o=1): return s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="{cap}" stroke-linejoin="round" opacity="{o}"/>')
    def flat(s,d,c,o=1): return s.raw(f'<path d="{d}" fill="{c}" opacity="{o}"/>')
    def clip(s,d): s.n+=1; s.d.append(f'<clipPath id="c{s.n}"><path d="{d}"/></clipPath>'); return f'c{s.n}'
    def form(s,d,c,shade=None,off=(-14,-16),o=None,soft=5,inside=None):   # one painted piece: outline, paint, the soft shade on its low right side, then whatever is drawn on it
        o=s.o if o is None else o; k=s.clip(d); s.line(d,o*2); s.raw(f'<g clip-path="url(#{k})">'); s.flat(d,shade or c)
        if shade: s.raw(f'<path d="{d}" fill="{c}" transform="translate({off[0]} {off[1]})" filter="url(#b{soft})"/>')
        if inside: inside(s)
        s.raw('</g>'); return s
    def tube(s,d,w,c=YEL,dk=YELd,lt=YELl,o=None):   # his yellow rims: a fat rounded tube
        o=s.o if o is None else o; s.line(d,w+2*o); s.line(d,w,dk); s.raw(f'<g transform="translate({-w*.1:.1f} {-w*.13:.1f})">'); s.line(d,w*.72,c); s.raw('</g>'); return s
    def rivets(s,pts,r=3.2): [s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#5e4a33"/>') for x,y in pts]; return s
    def star(s,cx,cy,r,c=WH,rot=0): return s.flat(P([pol(r if i%2==0 else r*.45,math.pi+i*math.pi/5+rot,cx,cy) for i in range(10)],r*.05),c)
    def gem(s,poly,facets,o=None):   # a cut crystal: facets = [(points, color)], thin ink between them
        o=s.o if o is None else o; d=P(poly,3); s.line(d,o*2); k=s.clip(d); s.raw(f'<g clip-path="url(#{k})">'); s.flat(d,BL); [s.flat(P(f),c) for f,c in facets]; [s.line(P(f),s.o*.42) for f,_ in facets]; s.raw('</g>'); return s
    def img(s,im,cx,cy,w,rot=0): f=io.BytesIO(); im.save(f,'PNG'); h=w*im.height/im.width; return s.raw(f'<image x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w:.1f}" height="{h:.1f}" transform="rotate({rot} {cx:.1f} {cy:.1f})" href="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}"/>')
    def at(s,x,y,rot,f,z=1): s.raw(f'<g transform="translate({x:.1f} {y:.1f}) rotate({rot:.2f}) scale({z})">'); f(s); return s.raw('</g>')
    def out(s,px=3,name=None,seed=3):   # px = pixels a game pixel. drawn twice as big, given a hand's wobble and a little paper, then brought down
        W,H=round(s.w*px*2),round(s.h*px*2); t=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="{-s.w*5} {-s.h*5} {s.w*10} {s.h*10}"><defs>'+''.join(f'<filter id="b{q}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{q}"/></filter>' for q in (2,3,5,8,12))+''.join(s.d)+'</defs>'+''.join(s.b)+'</svg>'
        p=subprocess.run(['rsvg-convert','--unlimited','-f','png'],input=t.encode(),capture_output=True); assert p.returncode==0,p.stderr[:600]
        a=np.asarray(Image.open(io.BytesIO(p.stdout)).convert('RGBA')).astype(np.float32); a=a.copy(); a[...,:3]*=a[...,3:]/255; r=np.random.RandomState(seed); q=px*2
        def ns(c,k): g=r.rand(int(H/c)+4,int(W/c)+4).astype(np.float32); return (cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)-.5)*k
        Y,X=np.mgrid[0:H,0:W].astype(np.float32); a=cv2.remap(a,X+ns(9*q,.55*q)+ns(3*q,.16*q),Y+ns(9*q,.55*q)+ns(3*q,.16*q),cv2.INTER_LINEAR); a[...,:3]*=(1+ns(14*q,.05)+ns(1.1*q,.045)+ns(4*q,.03))[...,None]; a[...,:3]=np.minimum(a[...,:3],a[...,3:])
        a=cv2.resize(a,(W//2,H//2),interpolation=cv2.INTER_AREA); a[...,:3]=np.where(a[...,3:]>1,a[...,:3]*255/np.maximum(a[...,3:],1),0); im=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
        if name: im.save(name)
        return im
# the clan's Gnome in the cockpit, cut whole out of GEAUX's own top view: the yellow rim, the collar and the star hat
def gnome():
    m=Image.open(R+'clans/light_turn_raw.png').convert('RGBA'); s=1536/1500; cx,cy,rx,ry=(780+660*.4925)*s,(470+530*.436)*s,61*s,72.5*s; b=m.crop((round(cx-rx),round(cy-ry),round(cx+rx),round(cy+ry))); a=np.asarray(b).copy(); h,w=a.shape[:2]; Y,X=np.mgrid[0:h,0:w]; d=np.hypot((X-w/2+.5)/(w/2),(Y-h/2+.5)/(h/2)); a[...,3]=np.clip((1-d)*40,0,1)*255; return Image.fromarray(a)
