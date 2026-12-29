# the little hats that fall in flight: traced off the collection's real Gnome hats, opening closed, faded 1940s colours, line bold enough for 16 px
import sys,json,hats4 as H
from hats4 import cr,taper,P
from hats5 import PAL,goggle
from draw import svg,INK,star,patch,skull
PL=dict(forest=dict(c='#4a7d47',h='#66975b',s='#37643a',l='#193220',cu='#f0d9a8',cs='#d3b074'),
 steam=dict(c='#b8552f',h='#cd7147',s='#8f3f20',l='#401b0d',cu='#a84a26',cs='#7b351a'),
 light=dict(c='#efc266',h='#f7dc98',s='#d79c40',l='#6d4218',cu='#d08a2c',cs='#a8691f'),
 dark=dict(c='#a3648b',h='#b67b9f',s='#7c4566',l='#3a1b30',cu='#83476c',cs='#5f2f4d'),
 mushroom=dict(c='#d8432c',h='#e8684c',s='#a92f1e',l='#4b140d'))
CROWN=[(212,292),(216,232),(240,176),(292,138),(370,126),(456,132),(538,158),(606,200),(660,250),(705,310),(600,350),(480,360),(390,400),(320,440),(286,392),(292,330),(284,256),(250,258)]
CUFF=[(274,392),(318,346),(400,300),(505,274),(612,268),(712,284),(748,336),(742,398),(640,376),(520,388),(418,424),(346,478),(292,532),(262,470)]
HOLE=[(292,528),(346,474),(418,420),(520,384),(640,372),(742,396),(716,446),(618,476),(500,506),(392,540)]
W=24
def base(q):
    o=[P(cr(HOLE),'#3b2419',W),P(cr(CROWN),q['c']),'<g clip-path="url(#k1)">',P(cr([(240,170),(300,130),(420,120),(560,160),(660,240),(700,300),(640,290),(560,220),(440,176),(320,178)]),q['h']),
       P(cr([(200,300),(230,240),(262,240),(300,260),(312,340),(300,440),(380,400),(500,352),(620,340),(600,300),(470,310),(360,350),(330,300),(310,220),(250,200)]),q['s'],0,'opacity=".85"'),'</g>',P(cr(CROWN),'none',W),P(taper([(284,250),(300,300),(290,380)],20),q['l']),
       P(cr(CUFF),q['cu']),'<g clip-path="url(#k2)">',P(cr([(250,500),(330,430),(420,384),(520,352),(640,344),(760,370),(760,430),(500,430),(280,560)]),q['cs']),'</g>',P(cr(CUFF),'none',W)]
    return ''.join(o)
def little(k):
    if k=='mushroom':
        q=PL[k]; M=[(334,70),(372,94),(420,136),(505,172),(605,192),(705,222),(788,272),(836,336),(838,396),(796,436),(742,440),(716,392),(640,356),(540,360),(440,402),(360,466),(300,540),(268,596),(200,600),(152,552),(150,460),(182,352),(240,262),(288,196),(304,132)]
        U=[(268,592),(300,536),(360,462),(440,398),(540,356),(640,352),(716,388),(748,436),(700,476),(600,500),(480,528),(370,580)]
        o=[P(cr(U),'#7d4335',W)]+[P(taper(p,12),'#5c2d23') for p in ([(420,420),(440,480),(430,545)],[(530,372),(545,430),(535,505)],[(630,364),(640,410),(640,480)])]
        o+=[P(cr(M),q['c']),f'<clipPath id="km"><path d="{cr(M)}"/></clipPath><g clip-path="url(#km)">',P(cr([(330,60),(400,110),(520,165),(700,205),(850,320),(850,400),(800,330),(690,262),(520,220),(400,190),(340,130)]),q['h']),P(cr([(140,560),(160,440),(210,440),(300,440),(420,360),(560,320),(700,330),(800,400),(790,450),(560,420),(300,620),(180,640)]),q['s'],0,'opacity=".8"')]
        o+=[f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" transform="rotate({r} {x} {y})" fill="#f1cf98"/>' for x,y,a,b,r in ((420,140,70,48,30),(690,250,92,52,18),(480,300,88,62,-24),(210,540,62,56,0))]
        o+=['</g>',P(cr(M),'none',W),P(cr([(376,176),(300,196),(230,206),(178,252),(180,330),(150,340),(128,372),(160,388),(196,372),(250,388),(330,352),(384,280)]),'#6f8f3a',W),P(taper([(170,360),(240,300),(330,240)],20),'#2c3d18')]
        return ''.join(o)
    q=PL[k]; o=[base(q)]
    if k=='forest': o+=[P(cr([(262,470),(318,414),(410,366),(515,338),(625,330),(748,344),(742,398),(640,376),(520,388),(418,424),(346,478),(292,532)]),q['c'],W),f'<g stroke="{INK}" stroke-width="{W}" stroke-linecap="round"><path d="M196,360 L176,430 M214,364 L212,440 M232,358 L250,424" fill="none"/><circle cx="214" cy="326" r="44" fill="#f0d9a8"/></g>']
    if k=='steam': o+=[P(cr([(270,360),(330,310),(420,268),(560,240),(680,250),(724,300),(690,310),(560,290),(430,318),(340,364),(284,410)]),'#cc7f35',W),goggle2(430,250,104,-14),goggle2(628,244,92,12)]
    if k=='light': o+=[patch(330,216,46,'#b0731f',10),patch(470,206,46,'#b0731f',-8),P(star(560,290,112,8),'#fbe9c4',W)]
    if k=='dark': o+=[skull(372,226,1.45,'#4f2340',q['c'],-14),skull(548,256,1.3,'#4f2340',q['c'],12)]
    return ''.join(o)
def goggle2(x,y,r,rot): return f'<g transform="translate({x},{y}) rotate({rot})"><ellipse rx="{r}" ry="{r*.8}" fill="#cfc6b4" stroke="{INK}" stroke-width="{W}"/><ellipse rx="{r*.68}" ry="{r*.5}" fill="#8a4f92" stroke="{INK}" stroke-width="{W*.7}"/><path d="M{-r*.4},{r*.16} L{r*.05},{-r*.4} L{r*.3},{-r*.34} L{-r*.2},{r*.3}Z" fill="#c9a2d0"/></g>'
D=f'<clipPath id="k1"><path d="{cr(CROWN)}"/></clipPath><clipPath id="k2"><path d="{cr(CUFF)}"/></clipPath>'
NAMES=['mushroom','forest','viking','steam','light','dark']
if __name__=='__main__':
    from PIL import Image
    ims={}
    for k in NAMES:
        if k=='viking': im=Image.open('/home/claude/cockpit-commander/art/office/trophies/hat_viking.webp').convert('RGBA')
        else:
            svg('l_'+k,1024,760,little(k),D); im=Image.open('l_'+k+'.png').convert('RGBA')
        im=im.crop(im.getbbox()); im.save('little_'+k+'.png'); ims[k]=im
    H0=220; sh=Image.new('RGBA',(1500,420),(120,168,186,255)); 
    for i,k in enumerate(NAMES):
        im=ims[k]; s=min(210/im.width,H0/im.height); a=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); sh.alpha_composite(a,(20+i*246+(226-a.width)//2,30+(H0-a.height)//2))
        for j,h in enumerate((30,36,44)):
            a=im.resize((max(1,round(im.width*h/im.height)),h),Image.LANCZOS); sh.alpha_composite(a,(40+i*246+j*66,320))
    sh.convert('RGB').save('little.png')
