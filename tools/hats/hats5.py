# the other three clans' hats, hung the same way as Light and Dark Magic (hats4.py)
import numpy as np, hats4 as H
from hats4 import cr,taper,P,EDGE,OUT,BAND,BODY
from draw import svg,INK
MUSH=[(-120,150),(0,-40),(126,150),(158,232),(178,306),(180,376),(160,436),(124,482),(94,522),(74,568),(48,610),(6,628),(-32,612),(-48,572),(-74,530),(-116,492),(-150,440),(-166,376),(-164,306),(-148,238)]
PAL=dict(mushroom=dict(c='#d8432c',h='#e35d42',s='#b23320',ss='#8b2517',l='#4b140d',m='#c93a25',mh='#dc5438',ms='#952a1a',ml='#4b140d'),
 forest=dict(c='#4a7d47',h='#5f9156',s='#39683b',ss='#2a4f2e',l='#193220',m='#437541',mh='#578a50',ms='#2f5833',ml='#193220'),
 steam=dict(c='#b8552f',h='#c96c43',s='#954222',ss='#743119',l='#401b0d',m='#a84a26',mh='#bd6038',ms='#7b351a',ml='#401b0d'))
def spot(x,y,rx,ry,rot=0): return f'<g transform="translate({x},{y}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="#f1cf98"/><path d="M{-rx*.8},{ry*.45} A{rx},{ry} 0 0 0 {rx*.95},{ry*.2} A{rx*1.2},{ry*1.1} 0 0 1 {-rx*.8},{ry*.45}Z" fill="#d9ac70"/></g>'
def goggle(x,y,r,rot): return f'<g transform="translate({x},{y}) rotate({rot})"><ellipse cx="5" cy="9" rx="{r}" ry="{r*.92}" fill="#5b5148" stroke="{INK}" stroke-width="11"/><ellipse rx="{r}" ry="{r*.92}" fill="#bdb4a4" stroke="{INK}" stroke-width="11"/><ellipse rx="{r*.7}" ry="{r*.63}" fill="#8a4f92" stroke="{INK}" stroke-width="8"/><path d="M{-r*.42},{r*.18} L{r*.05},{-r*.46} L{r*.25},{-r*.42} L{-r*.26},{r*.34}Z M{-r*.02},{r*.44} L{r*.42},{-r*.16} L{r*.5},{0} L{r*.18},{r*.44}Z" fill="#c49acb"/></g>'
def hat5(k):
    q=PAL[k]; B=MUSH if k=='mushroom' else BODY; o=[P(cr(B),q['c']),f'<g clip-path="url(#b_{k})">']
    o.append(P(cr([(-24,60),(14,60),(46,130),(60,220),(54,320),(38,410),(26,470),(6,420),(-12,330),(-26,230),(-34,140)]),q['h']))
    lo=[(182,200),(200,320),(176,440),(120,510),(90,590),(40,650),(-50,690),(-50,650),(10,610),(44,560),(56,506),(88,456),(124,392),(138,320),(140,240),(140,180)]
    for d in (lo,[(-180,220),(-138,210),(-134,280),(-116,350),(-80,406),(-36,450),(-4,496),(4,570),(-24,620),(-60,560),(-100,480),(-176,400)],
              [(-84,150),(-66,140),(-70,220),(-58,310),(-30,390),(-52,390),(-86,300),(-94,220)],[(72,130),(90,150),(94,230),(82,320),(58,410),(64,320),(70,230)]): o.append(P(cr(d),q['s']))
    if k=='mushroom': o+=[spot(-34,150,34,40,16),spot(82,232,36,42,-14),spot(-112,304,34,42,14),spot(6,342,46,48),spot(138,394,40,40),spot(-70,452,34,32,30),spot(38,506,32,34)]
    o.append(P(cr([(-160,290),(-116,226),(-90,166),(-66,112),(-42,66),(-20,34),(2,24),(32,36),(58,68),(84,116),(110,170),(136,228),(164,290),(190,200),(0,-100),(-190,200)]),q['ss'],0,'opacity=".8"'))
    if k=='forest':   # the wide cream stripe follows the edge of the band
        from shapely.geometry import Polygon
        B0=Polygon(np.array(BAND)).buffer(0); ring=B0.buffer(92,quad_segs=16).difference(B0.buffer(30,quad_segs=16)); lo_=B0.buffer(92,quad_segs=16).difference(B0.buffer(74,quad_segs=16))
        dd=lambda g:' '.join('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in r.coords)+'Z' for p in (g.geoms if hasattr(g,'geoms') else [g]) for r in [p.exterior,*p.interiors])
        o+=[P(dd(ring),'#efd7a4',10,'fill-rule="evenodd"'),P(dd(lo_),'#d3b074',0,'fill-rule="evenodd" opacity=".8"')]
    F=[([(-26,50),(-50,130),(-58,220),(-46,310)],11),([(34,52),(58,130),(64,220),(52,310)],11),([(-92,186),(-112,256),(-104,330)],9),([(100,186),(120,256),(114,326)],9)]
    F+=[([(-60,440),(-28,480),(-12,530)],10),([(86,440),(62,484),(50,536)],10)] if k=='mushroom' else [([(-48,392),(-20,436),(0,486)],10),([(74,400),(48,456),(34,514)],10),([(40,592),(20,624),(-10,644)],8)]
    for pts,w in F: o.append(P(taper(pts,w),q['l'],0,'opacity=".9"'))
    if k=='steam':    # the seams of a leather cap
        for x0 in (-1,1):
            for t in range(9): o.append(f'<path d="M{x0*(96+t*2.2)+(4 if x0<0 else 10)},{330+t*15} l{-x0*5},9" stroke="#e0a070" stroke-width="5" stroke-linecap="round" fill="none"/>')
    o+=['</g>',P(cr(B),'none',13)]
    if k=='mushroom':
        L="M-172,392 C-150,330 -96,300 -34,312 C-26,366 -66,420 -124,418 C-142,418 -152,424 -164,440 C-172,452 -192,446 -190,430 C-188,416 -178,408 -172,392Z"
        o+=[P(L,'#7f8f35',12),P("M-150,398 C-110,398 -62,372 -40,320 C-32,368 -70,412 -124,410 C-138,410 -146,410 -150,398Z",'#64742a'),P(taper([(-160,404),(-120,372),(-62,328)],8),'#36401a'),P(taper([(-112,366),(-112,346),(-104,332)],6),'#36401a'),P(taper([(-96,354),(-80,364),(-66,364)],6),'#36401a')]
        o.append('<g stroke="#3f120b" stroke-width="7" stroke-linecap="round" fill="none"><path d="M92,300 L86,360"/><path d="M76,312 L104,318 M74,330 L102,336 M72,348 L100,352" stroke="#f1cf98"/></g>')
    if k=='forest':
        x,y=-60,668
        o+=[f'<g stroke="{INK}" stroke-width="11" stroke-linecap="round"><path d="M{x-8},{y+24} L{x-22},{y+66} M{x+2},{y+26} L{x+1},{y+72} M{x+12},{y+22} L{x+24},{y+62}" fill="none"/><circle cx="{x}" cy="{y}" r="29" fill="#f1dcae"/></g><path d="M{x-20},{y+10} A24,24 0 0 0 {x+22},{y+4} A30,30 0 0 1 {x-20},{y+10}Z" fill="#d3b074"/>']
    if k=='steam':
        o+=[P(cr([(40,20),(62,26),(92,96),(122,176),(132,226),(104,232),(92,184),(66,112)]),'#cc7f35',11),goggle(134,372,58,8),goggle(112,272,60,-6)]
    o+=[P(cr(BAND),q['m']),'<g clip-path="url(#b4)">',
        P(cr([(-172,230),(-146,156),(-118,98),(-92,44),(-68,-10),(-36,-58),(0,-82),(38,-60),(60,-26),(30,-34),(0,-46),(-30,-30),(-58,14),(-84,64),(-108,118),(-134,180),(-154,244),(-166,260)]),q['mh']),
        P(cr([(-156,290),(-134,216),(-110,154),(-86,100),(-60,50),(-34,10),(0,-18),(36,8),(64,48),(92,98),(118,152),(144,214),(170,290),(120,290),(0,60),(-120,290)]),q['ms'])]
    I=np.array(EDGE,float); O=np.array(OUT,float); f=lambda A,t:np.array([np.interp(t,np.linspace(0,1,len(A)),A[:,c]) for c in(0,1)])
    for t in (.07,.16,.25,.34,.43,.5,.57,.66,.75,.84,.93):
        a,b=f(I,t),f(O,t); a,b=a+(b-a)*.08,a+(b-a)*.74; m=(a+b)/2+np.array([0,5.]); o.append(P(taper([a,m,b],8),q['ml'],0,'opacity=".65"'))
    o+=['</g>',P(cr(BAND),'none',13)]
    return ''.join(o)
D5=H.D4+''.join(f'<clipPath id="b_{k}"><path d="{cr(MUSH if k=="mushroom" else BODY)}"/></clipPath>' for k in PAL)
if __name__=='__main__':
    import base64
    b=base64.b64encode(open('wide.png','rb').read()).decode(); o=f'<image xlink:href="data:image/png;base64,{b}" width="1500" height="1160"/>'
    for i,k in enumerate(('mushroom','forest','steam')):
        G=f'translate({(257+130.6*i)*2},{(751-414)*2+2}) scale(.5)'; Bk=MUSH if k=='mushroom' else BODY
        o+=f'<g transform="translate(9,12)" opacity=".28"><g transform="{G}"><path d="{cr(Bk)}"/><path d="{cr(BAND)}"/></g></g><g transform="{G}" filter="url(#hand)">{hat5(k)}</g>'
    svg('three',1500,1160,o,D5)
