# Aetheris drawn like the clan's own fighter (GEAUX, Dec 31: "strayed too far away from the Nibbles inspired art... Everything here looks like 3D models"). Straight from above; "down" is toward the player
from ink import *
G=gnome(); COLD=(WH,BL3,BL,BL2); HOT=[COLD,('#fff6e0','#f6dcc4','#eebf9c','#dca184'),('#fff0c4','#ffc987','#ff9a55','#ee7a3a'),('#ffe6a8','#ff9a52','#f8582c','#d83a1c'),('#ffffff','#fff6d2','#ffdc8c','#ffb45c')]
def seams(cx,cy,r0,r1,n,a0=0,w=4,riv=True):
    def f(s):
        for i in range(n):
            a=a0+i/n*6.2832; s.line(P([pol(r0,a,cx,cy),pol(r1,a,cx,cy)],0,False),w)
            if riv: s.rivets([pol(r0+(r1-r0)*q,a+16/(r0+(r1-r0)*q),cx,cy) for q in (.18,.82)])
    return f
# a crystal blade pointing along rot (0 = down), base at the origin: his wing, stood on end
def spike(s,x,y,rot,L,W,pal=COLD,gold=True,o=None):
    w,b,c,d=pal
    def f(s):
        poly=[(-W*.5,0),(-W*.62,L*.42),(-W*.34,L*.74),(0,L),(W*.4,L*.7),(W*.56,L*.36),(W*.5,0)]; m1,m2=(-W*.08,L*.36),(W*.04,L*.66)
        F=[([(-W*.5,0),(-W*.62,L*.42),m1,(-W*.12,0)],b),([(-W*.62,L*.42),(-W*.34,L*.74),(0,L),m2,m1],w),([(-W*.12,0),m1,m2,(W*.56,L*.36),(W*.5,0)],c),([m2,(0,L),(W*.4,L*.7),(W*.56,L*.36)],d)]; s.gem(poly,F,o)
        if gold: k=s.clip(P(poly,3)); s.raw(f'<g clip-path="url(#{k})">'); g=P([(W*.3,-9),(W*.36,L*.34),(W*.2,L*.8),(W*.9,L*.6),(W*.9,-9)]); s.flat(g,YEL); s.line(P([(W*.3,-9),(W*.36,L*.34),(W*.24,L*.86)],0,False),s.o*.42); s.raw('</g>')
    s.at(x,y,-math.degrees(rot),f)
def pair(s,f): f(s); s.raw('<g transform="scale(-1 1)">'); f(s); s.raw('</g>')
# weather: chips, scratches and little dents, the way his planes carry them
def wear(s,n,box,seed=1,keep=lambda x,y:True):
    r=np.random.RandomState(seed); k=0
    while k<n:
        x,y=r.uniform(box[0],box[2]),r.uniform(box[1],box[3]); k+=1
        if not keep(x,y): continue
        t=r.rand(); a=r.uniform(-.7,.7)
        if t<.5: L=r.uniform(12,34); s.line(P([(x,y),(x+L*math.cos(a),y+L*math.sin(a))],0,False),2.6,'#8d6d47',o=.75)
        else: q=r.uniform(6,13); s.flat(S([pol(q*r.uniform(.55,1.2),i/6*6.28,x,y) for i in range(6)]),'#c69d6c' if t<.85 else '#7d5c3b',.8)
# the storm crystal, standing up: a tall cut stone leaning up the screen like the guns on the Dreadnought
def crystal(s,x,y,W,H,pal=COLD,o=None,rot=0):
    w,b,c,d=pal
    def f(s):
        poly=[(0,-H),(W*.62,-H*.6),(W*.78,-H*.1),(W*.4,H*.16),(-W*.4,H*.16),(-W*.78,-H*.1),(-W*.62,-H*.6)]; a,e,g,h=(-W*.2,-H*.62),(W*.26,-H*.56),(W*.3,-H*.04),(-W*.26,-H*.02)
        s.gem(poly,[([(0,-H),(-W*.62,-H*.6),a],b),([(0,-H),a,e],w),([(0,-H),e,(W*.62,-H*.6)],c),([(-W*.62,-H*.6),(-W*.78,-H*.1),h,a],w),([a,h,g,e],b),([e,g,(W*.78,-H*.1),(W*.62,-H*.6)],d),([(-W*.78,-H*.1),(-W*.4,H*.16),h],b),([h,(-W*.4,H*.16),(W*.4,H*.16),g],c),([g,(W*.4,H*.16),(W*.78,-H*.1)],d)],o)
        s.line(P([(-W*.44,-H*.5),(-W*.52,-H*.2)],0,False),W*.075,WH)
    s.at(x,y,rot,f)
# his barrels: dark, round, a pale stripe, a collar, a black mouth
def barrel(s,x,y0,y1,w,o=None):
    o=s.o if o is None else o; d=P([(x-w/2,y0),(x+w/2,y0),(x+w/2,y1),(x-w/2,y1)],w*.48); hl=lambda s:(s.flat(P([(x-w*.32,y0),(x-w*.12,y0),(x-w*.12,y1),(x-w*.32,y1)]),GUNl),s.line(f'M{x-w} {y1-w*.75}L{x+w} {y1-w*.75}',s.o*.55))
    s.form(d,GUN,GUNd,(-w*.24,0),o,3,hl); s.flat(C(x,y1-w*.34,w*.2,w*.15),INK); m=y0+(y1-y0)*.42; s.form(P([(x-w*.66,y0),(x+w*.66,y0),(x+w*.66,m),(x-w*.66,m)],w*.2),GUN,GUNd,(-w*.3,0),o,3,lambda s:(s.flat(P([(x-w*.42,y0),(x-w*.18,y0),(x-w*.18,m),(x-w*.42,m)]),GUNl)))
def blades(s,x,y,R,w,rot,n=4,o=None):
    for i in range(n):
        def f(s):
            poly=[(-w*.22,0),(-w*.5,R*.5),(-w*.3,R*.84),(0,R),(w*.3,R*.84),(w*.5,R*.5),(w*.22,0)]; s.gem(poly,[([(-w*.22,0),(-w*.5,R*.5),(-w*.38,R*.72),(0,R*.66),(0,0)],WH),([(0,0),(0,R*.66),(w*.38,R*.72),(w*.5,R*.5),(w*.22,0)],BL),([(-w*.38,R*.72),(0,R*.66),(0,R),(-w*.3,R*.84)],YELl),([(0,R*.66),(w*.38,R*.72),(w*.3,R*.84),(0,R)],YEL)],o)
        s.at(x,y,rot+i*360/n,f)
    q=w*.62; s.form(C(x,y,q),YEL,YELd,(-q*.16,-q*.2),o); s.flat(C(x-q*.25,y-q*.3,q*.24,q*.17),YELl)
def drum(s,x,y,r,col=CRM,dk=CRMd,n=8,a0=.39):
    s.form(C(x,y,r),col,dk,(-r*.13,-r*.16),None,5,seams(x,y,r*.72,r,n,a0)); s.tube(C(x,y,r*.7),r*.2)
def turret(s,x,y,r,rot,n=2,L=1.75):
    def f(s):
        g=r*.46 if n>1 else 0; [barrel(s,(i-(n-1)/2)*g,r*.2,r*L,r*(.3 if n>1 else .62)) for i in range(n)]
        s.form(S([(0,-r*.62),(r*.5,-r*.42),(r*.6,r*.1),(r*.42,r*.62),(-r*.42,r*.62),(-r*.6,r*.1),(-r*.5,-r*.42)]),'#8f8a80','#6b665e',(-r*.12,-r*.14),None,5,lambda s:(s.line(S([(-r*.66,r*.24),(0,r*.34),(r*.66,r*.24)],False),4),s.rivets([(-r*.4,-r*.24),(r*.4,-r*.24),(0,-r*.46)],3.6),s.flat(C(-r*.26,-r*.34,r*.2,r*.1),'#b5b0a6')))
    drum(s,x,y,r); s.at(x,y,-math.degrees(rot),f)
def crenel(s,cx,cy,r,n,w,h,a0=0,skip=lambda a:False):
    for i in sorted(range(n),key=lambda i:pol(r,a0+i/n*6.2832)[1]):
        a=a0+i/n*6.2832
        if skip(a): continue
        x,y=pol(r,a,cx,cy); s.at(x,y,-math.degrees(a),lambda s:s.form(P([(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)],7),CRM,CRMd,(-6,-7),s.o*.8,3))
def slabs(s,cx,cy,r0,r1,rings,n):
    for j in range(rings+1): s.line(C(cx,cy,r0+(r1-r0)*j/rings),3.4,'#6d573b',o=.8)
    for j in range(rings):
        a,b=r0+(r1-r0)*j/rings,r0+(r1-r0)*(j+1)/rings
        for i in range(n): t=(i+.5*(j%2))/n*6.2832; s.line(P([pol(a,t,cx,cy),pol(b,t,cx,cy)],0,False),3.4,'#6d573b',o=.8)
def platform(blade=True,body=True,gun=0):
    s=Pic(104,104,8.5); RT=[(320,285),(320,-300),(-320,-300),(-320,285)]
    for x,y in RT: a=math.atan2(x,y); s.at(0,0,-math.degrees(a),lambda s:s.form(P([(-42,190),(42,190),(30,430),(-30,430)],8),CRM,CRMd,(-12,-4),None,4,lambda s:(s.line('M-42 300L42 300',4),s.rivets([(-18,320),(18,320),(-20,280),(20,280)]))))
    for a in (0,1.5708,3.1416,4.7124): spike(s,*pol(205,a),a,250 if a in(1.5708,4.7124) else 200,150,COLD,False)
    s.form(C(0,0,262),CRM,CRMd,(-22,-26),None,8,seams(0,0,196,262,12,.26)); s.tube(C(0,0,190),42); s.form(C(0,0,160),STO,STOd,(14,16),0,8,lambda s:slabs(s,0,0,40,170,2,9))
    for x,y in RT: s.form(C(x,y,64),CRM,CRMd,(-8,-10),None,4,seams(x,y,44,64,6))
    s.at(0,0,-gun,lambda s:(pair(s,lambda s:barrel(s,92,40,424,36)),s.form(P([(-172,-6),(-120,-40),(120,-40),(172,-6),(156,112),(60,150),(-60,150),(-156,112)],20),'#8f8a80','#6b665e',(-12,-14),None,5,lambda s:(s.line('M-160 60L160 60',4),s.line('M0 60L0 150',4),s.rivets([(q*x,y) for q in(-1,1) for x,y in((130,20),(136,86),(64,122),(26,90))],4.4))),s.img(G,0,-60,196,180)))
    if blade: [blades(s,x,y,168,58,20+i*37,3) for i,(x,y) in enumerate(RT)]
    return s
def mirror(s,x,y,R,rot,pal=0):
    def f(s):
        oc=lambda r:[pol(r,.3927+i*.7854) for i in range(8)]; s.tube(P(oc(R),10),34); d=P(oc(R-12),8); k=s.clip(d); s.raw(f'<g clip-path="url(#{k})">'); s.flat(d,BL2 if not pal else '#ff9a52'); a,b=(WH,BL3) if not pal else ('#fff6d2','#ffc98a')
        s.flat(P([(-R,R*.35),(R*.35,-R),(R*.78,-R),(-R,R*.8)]),a); s.flat(P([(-R*.45,R),(R,-R*.45),(R,-R*.22),(-R*.2,R)]),b); s.line(P([(-R,R*.35),(R*.35,-R)],0,False),4); s.line(P([(-R,R*.8),(R*.78,-R)],0,False),4); s.line(P([(-R*.45,R),(R,-R*.45)],0,False),4); s.line(P([(-R*.2,R),(R,-R*.22)],0,False),4); s.raw('</g>'); s.line(d,s.o); s.rivets([pol(R,i*.7854) for i in range(8)],5)
    s.at(x,y,-math.degrees(rot),f)
def mship(rot=0,hot=0):
    s=Pic(92,98,8.5)
    for q in (-1,1):   # his wing, swept back
        w,b,c,d=COLD; F=lambda L:[(q*x,y) for x,y in L]; poly=F([(60,-60),(300,-165),(430,-120),(330,30),(60,130)]); m1,m2=(q*190,-30),(q*330,-85); s.gem(poly,[(F([(60,-60),(300,-165)])+[m2,m1,(q*60,10)],w),([(q*60,10),m1,(q*200,70),(q*60,130)],c),([m1,m2,(q*330,30),(q*200,70)],c),([m2,(q*300,-165),(q*430,-120)],w),([m2,(q*430,-120),(q*330,30)],BL2)])
        k=s.clip(P(poly,3)); s.raw(f'<g clip-path="url(#{k})">'); s.flat(P(F([(60,95),(330,-6),(330,60),(60,160)])),YEL); s.line(P(F([(60,95),(330,-6)]),0,False),4); s.raw('</g>')
        T=F([(20,-300),(120,-395),(190,-370),(150,-270),(30,-215)]); s.gem(T,[(F([(20,-300),(120,-395),(190,-370),(70,-275)]),WH),(F([(20,-300),(70,-275),(190,-370),(150,-270),(30,-215)]),BL)])
        blades(s,q*250,95,92,40,q*24+12,2); s.form(P([(q*215,-50),(q*285,-50),(q*280,80),(q*220,80)],20),CRM,CRMd,(-9,-6),None,4,lambda s:s.line(f'M{q*210} 30L{q*290} 30',4)); s.form(P([(q*222,60),(q*278,60),(q*262,122),(q*238,122)],14),YEL,YELd,(-7,-6),None,3)
    H=S([(0,430),(78,350),(112,200),(118,20),(96,-150),(58,-300),(0,-400),(-58,-300),(-96,-150),(-118,20),(-112,200),(-78,350)])
    s.form(H,CRM,CRMd,(-18,-10),None,6,lambda s:(s.flat(P([(-130,290),(130,290),(130,450),(-130,450)]),YEL),s.flat(P([(20,290),(130,290),(130,450),(30,450)]),YELd,.55),s.line(S([(-130,285),(0,306),(130,285)],False),s.o),s.line(S([(-120,-190),(0,-172),(120,-190)],False),4),s.line(S([(-100,-290),(0,-276),(100,-290)],False),4),s.line('M0 -276L0 -172',4),s.rivets([(-60,-205),(0,-196),(60,-205),(-44,-262),(44,-262),(-52,318),(52,318),(-88,150),(88,150)])))
    s.form(P([(-14,-440),(14,-440),(20,-330),(0,-255),(-20,-330)],12),YEL,YELd,(-6,-4),None,3); s.img(G,0,205,158,180); mirror(s,0,-20,150,rot,hot); return s
def tower(hot=0):
    s=Pic(92,112,8.5); y=110; pal=HOT[min(hot,4)]; s.form(C(0,y,322),CRM,CRMd,(-20,-24),None,8,seams(0,y,262,322,20)); s.form(C(0,y,262),STO,STOd,(16,18),None,8,lambda s:slabs(s,0,y,150,268,2,16)); crenel(s,0,y,306,18,62,50)
    if hot==5: s.form(C(0,y,196),CRM,CRMd,(-14,-16),None,6,seams(0,y,150,196,10)); s.form(S([pol(138+(20 if i%2 else -24),i/14*6.2832+.1*math.sin(i*2.3),0,y) for i in range(14)]),'#2a1d15','#17100c',(12,14)); [crystal(s,X,Y,z,z*1.6,COLD,None,q) for X,Y,z,q in ((-140,y+110,60,-50),(110,y+150,52,70),(165,y-60,56,30),(-40,y-150,38,110))]; [s.line(P(q,0,False),5) for q in ([(150,y+20),(205,y+40),(236,y+20)],[(-120,y-90),(-180,y-110),(-200,y-160)],[(30,y+140),(44,y+200),(20,y+236)])]; return s
    s.form(C(0,y,206),CRM,CRMd,(-18,-22),None,6,seams(0,y,160,206,14)); s.tube(C(0,y,152),36); s.form(C(0,y,128),'#6f6256','#54483e',(12,14),None,6)
    for a in (2.2,4.08): X,Y=pol(92,a,0,y); crystal(s,X,Y,62,170,pal,None,-22 if a<3 else 22)
    crystal(s,0,y+40,136,440,pal); [crystal(s,X,y+84,62,140,pal,None,q) for X,q in ((-94,-24),(94,24))]; s.form(S([(-126,y+76),(0,y+118),(126,y+76),(118,y+134),(0,y+180),(-118,y+134)]),YEL,YELd,(-6,-10),None,4,lambda s:s.rivets([(-78,y+114),(78,y+114)],4.4)); s.star(0,y+148,22); return s
def flag(s,x,y,q):   # the clan's flag on its pole, like the pair on the Dreadnought
    d=S([(0,-250),(q*70,-268),(q*150,-236),(q*236,-262)],False)+' '+f'L{q*190} -196 L{q*250} -120 '+S([(q*250,-120),(q*150,-100),(q*70,-128),(0,-110)],False).replace('M','L',1)+'Z'
    s.at(x,y,q*10,lambda s:(s.form(d,YEL,YELd,(-q*12,-14),None,5,lambda s:(s.flat(C(q*100,-184,50),CRM),s.line(C(q*100,-184,50),4),s.star(q*100,-184,38,YELd))),s.form(P([(-13,-300),(13,-300),(13,20),(-13,20)],10),'#b88a4a','#8d6530',(-7,0),None,3),s.form(C(0,-306,22),YEL,YELd,(-5,-6),None,3)))
RTR=[(866,975),(866,-606),(-866,-606),(-866,975)]; BAS=[(279+i*0,0) for i in range(0)]
def tonitrus(rot=(12,40,70,25),gone=(),guns=(40,60,120,150),hot=0,gate=0,bl=True):
    s=Pic(330,330,14)
    for i,(x,y) in enumerate(RTR):   # the booms
        cy=190; a=math.atan2(x,y-cy); L=math.hypot(x,y-cy); s.at(0,cy,-math.degrees(a),lambda s:(s.form(P([(-104,300),(104,300),(74,L),(-74,L)],10),CRM,CRMd,(-24,-6),None,6,lambda s:([s.line(f'M-120 {q}L120 {q}',6) for q in (L-330,L-190)],s.rivets([(k*q,L-e) for k in(-1,1) for q,e in((66,350),(64,310),(58,210),(56,170))],5.5))),s.tube(f'M-86 {L-108}L86 {L-108}',34)))
    # crystal wings between the booms, and two at the back
    pair(s,lambda s:(spike(s,500,330,1.22,560,230,COLD,False),spike(s,540,60,1.66,700,300,COLD),spike(s,430,-250,2.2,380,190,COLD,False),spike(s,210,-470,math.pi-.3,470,230,COLD,False)))
    flag(s,-420,-430,-1); flag(s,420,-430,1)
    H=S([(0,980),(230,930),(430,770),(610,520),(672,220),(620,-120),(460,-400),(230,-560),(0,-600),(-230,-560),(-460,-400),(-620,-120),(-672,220),(-610,520),(-430,770),(-230,930)])
    pan=[pol(1,i/20*6.2832) for i in range(20)]
    s.form(H,CRM,CRMd,(-44,-40),None,12,lambda s:([s.line(P([(x*380,190+y*470),(x*760,190+y*840)],0,False),6) for x,y in pan],s.line(C(0,190,560,676),6),s.rivets([(x*590+k*22*y,190+y*706-k*22*x) for x,y in pan for k in(-1,1)],6),s.rivets([(x*500+k*20*y,190+y*606-k*20*x) for x,y in pan for k in(-1,1)],6)))
    s.tube(C(0,170,470,560),62); s.form(C(0,170,438,526),STO,STOd,(30,34),None,12,lambda s:slabs(s,0,170,250,540,3,18))
    for i in range(20):
        a=i/20*6.2832+.157; x,y=math.sin(a)*628,190+math.cos(a)*752
        if y<860: s.at(x*.985,y,-math.degrees(math.atan2(x*1.4,(y-190))),lambda s:s.form(P([(-58,-40),(58,-40),(58,40),(-58,40)],10),CRM,CRMd,(-11,-12),s.o*.8,4))
    wear(s,70,(-640,-560,640,930),4,lambda x,y:(x/650)**2+((y-190)/760)**2<.95 and (x/520)**2+((y-170)/600)**2>1)
    # on the deck: hatches, a ladder, and three small guns out through the wall on each side, like the Dreadnought's
    def deck(s):
        s.form(P([(330,120),(420,120),(420,210),(330,210)],8),'#8f8a80','#6b665e',(-9,-10),s.o*.7,4,lambda s:(s.line('M330 120L420 210M420 120L330 210',4),s.rivets([(342,132),(408,132),(342,198),(408,198)],3.6)))
        [s.line(f'M352 {q}L398 {q}',5) for q in range(262,350,17)]; s.line('M352 250L352 352M398 250L398 352',6)
        for y in (150,215,280): s.at(655,y,-90,lambda s:(barrel(s,0,-20,92,34,s.o*.7),s.form(P([(-30,-40),(30,-40),(30,14),(-30,14)],8),'#b88a4a','#8d6530',(-6,-6),s.o*.7,3)))
    pair(s,deck); s.form(P([(-70,-300),(70,-300),(70,-200),(-70,-200)],10),'#8f8a80','#6b665e',(-10,-10),s.o*.7,4)
    # the drums and their guns: short fat ones at the back, long twins at the sides
    turret(s,-350,-310,124,math.radians(-guns[2]+90),1,1.9); turret(s,350,-310,124,math.radians(guns[2]-90),1,1.9)
    for q in (-1,1): turret(s,q*575,-40,118,q*math.radians(guns[1]),2,2.5); turret(s,q*535,455,118,q*math.radians(guns[0]),2,2.5)
    # the keep: a Light Magic hat for a roof, crystals standing round it
    s.form(C(0,170,318),CRM,CRMd,(-26,-30),None,8,seams(0,170,258,318,16)); crenel(s,0,170,312,16,64,48,.2)
    for x,y,w,h,q in ((-190,30,78,260,-24),(190,30,78,260,24),(-110,-30,92,340,-10),(110,-30,92,340,10)): crystal(s,x,y,w,h,HOT[hot],None,q)
    crystal(s,0,40,150,620,HOT[hot]); s.tube(C(0,196,236),78,'#fbeed6','#dcbf96','#ffffff'); s.form(C(0,178,204),YEL,YELd,(-22,-46),None,10,lambda s:(s.line(S([(-150,60),(-60,120),(-20,200)],False),5),s.line(S([(160,90),(90,140),(60,190)],False),5))); s.flat(C(-70,110,56,34),YELl); s.star(0,196,112)
    # two beam crystals at the front corners
    for q in (-1,1): s.form(C(q*300,690,118),CRM,CRMd,(-14,-18),None,6,seams(q*300,690,84,118,8)); s.tube(C(q*300,690,80),26); s.form(C(q*300,690,62),'#6f6256','#54483e',(8,10),None,5); crystal(s,q*300,706,72,240,HOT[hot]); 
    # the gate: yellow cowl, three great barrels, the captain above them
    def g(s): [barrel(s,x,60,b,w) for x,b,w in ((-124,470,70),(124,470,70),(0,560,86))]; s.form(P([(-230,-40),(230,-40),(196,170),(-196,170)],40),YEL,YELd,(-20,-22),None,8,lambda s:(s.line(S([(-240,96),(0,120),(240,96)],False),6),s.rivets([(x,142) for x in(-150,-90,90,150)],7),s.rivets([(-180,0),(180,0)],7)))
    s.at(0,850,-gate,g); s.form(S([(0,470),(150,520),(196,650),(160,800),(0,850),(-160,800),(-196,650),(-150,520)]),CRM,CRMd,(-18,-20),None,8,lambda s:(s.line(S([(-200,740),(0,776),(200,740)],False),6),s.rivets([(-128,560),(128,560),(-120,770),(120,770),(0,800)],6))); s.img(G,0,640,262,180)
    for i,(x,y) in enumerate(RTR):
        s.form(C(x,y,176),CRM,CRMd,(-22,-26),None,8,seams(x,y,124,176,10)); s.tube(C(x,y,118),34)
        if bl and i not in gone: blades(s,x,y,576,172,rot[i],4)
    return s
def house():   # a round house under a cut-crystal roof (a gold roof with a star read as one of the game's coins)
    s=Pic(40,40,5); s.form(C(0,0,150),CRM,CRMd,(-14,-16),None,5,seams(0,0,122,150,9)); n=8; pt=[pol(126,i/n*6.2832+.39) for i in range(n)]; T=[BL2,BL,BL3,WH,WH,BL3,BL,BL2]; s.gem(pt,[([(-14,-18),pt[i],pt[(i+1)%n]],T[(i+1)%n]) for i in range(n)]); s.form(C(-14,-18,24),YEL,YELd,(-4,-5),None,3); return s
if __name__=='__main__':
    from look import sheet; sheet([tonitrus().out(3.6),platform().out(3.4),mship(.5).out(3.4),tower(0).out(3.4),tower(3).out(3.4),house().out(3)],'/tmp/d1.jpg')
